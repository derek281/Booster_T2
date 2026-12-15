# Source atlas · Part 83

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_082.md) · [Next part](part_084.md)

<a id="f-4dd744340f17d0"></a>

#### 10.1140 Booster_T2/tests/test_end_effector_capability.cpp

- Package and format — · cpp · test/development. 161 lines.
- Role test end effector capability — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/end_effector_formatter.hpp](part_075.md#f-cbbc6b172109ba), [Booster_T2/include/booster_t2/end_effector_guard.hpp](part_075.md#f-f414bd5ea3e375), [Booster_T2/include/booster_t2/end_effector_service.hpp](part_075.md#f-9ec96c3fe28d96).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/end_effector_formatter.hpp"
    5  #include "booster_t2/end_effector_guard.hpp"
    6  #include "booster_t2/end_effector_service.hpp"
    7  
    8  int main()
    9  {
   10      booster_t2::EndEffectorService service;
   11      booster_t2::EndEffectorGuard guard;
   12      booster_t2::EndEffectorFormatter formatter;
   13  
   14      const auto single =
   15          service.queryT2(
   16              booster_t2::EndEffectorOperation::
   17                  SINGLE_HAND_CARTESIAN_MOVE);
   18  
   19      if (
   20          single.support !=
   21              booster_t2::EndEffectorSupport::
   22                  UNSUPPORTED_T2 ||
   23          single.command_allowed)
   24      {
   25          std::cerr
   26              << "[FAIL] single-hand Cartesian guard"
   27              << std::endl;
   28  
   29          return 1;
   30      }
   31  
   32      const auto dual =
   33          service.queryT2(
   34              booster_t2::EndEffectorOperation::
   35                  DUAL_HAND_CARTESIAN_MOVE);
   36  
   37      if (
   38          dual.support !=
   39              booster_t2::EndEffectorSupport::
   40                  UNSUPPORTED_T2 ||
   41          dual.command_allowed)
   42      {
   43          std::cerr
   44              << "[FAIL] dual-hand Cartesian guard"
   45              << std::endl;
   46  
   47          return 1;
   48      }
   49  
   50      const auto stop =
   51          service.queryT2(
   52              booster_t2::EndEffectorOperation::
   53                  STOP_CARTESIAN_MOVE);
   54  
   55      if (
   56          stop.support !=
   57              booster_t2::EndEffectorSupport::
   58                  UNSUPPORTED_T2 ||
   59          stop.command_allowed)
   60      {
   61          std::cerr
   62              << "[FAIL] stop Cartesian guard"
   63              << std::endl;
   64  
   65          return 1;
   66      }
   67  
   68      const auto gripper =
   69          service.queryT2(
   70              booster_t2::EndEffectorOperation::
   71                  GRIPPER_CONTROL);
   72  
   73      if (
   74          gripper.support !=
   75          booster_t2::EndEffectorSupport::
   76              DEFERRED_TO_SECTION_22)
   77      {
   78          std::cerr
   79              << "[FAIL] gripper separation"
   80              << std::endl;
   81  
   82          return 1;
   83      }
   84  
   85      const auto dexterous =
   86          service.queryT2(
   87              booster_t2::EndEffectorOperation::
   88                  DEXTEROUS_HAND_CONTROL);
   89  
   90      if (
   91          dexterous.support !=
   92          booster_t2::EndEffectorSupport::
   93              DEFERRED_TO_SECTION_23)
   94      {
   95          std::cerr
   96              << "[FAIL] dexterous-hand separation"
   97              << std::endl;
   98  
   99          return 1;
  100      }
  101  
  102      if (
  103          guard.allowForT2(
  104              booster_t2::EndEffectorOperation::
  105                  SINGLE_HAND_CARTESIAN_MOVE))
  106      {
  107          std::cerr
  108              << "[FAIL] unsupported command allowed"
  109              << std::endl;
  110  
  111          return 1;
  112      }
  113  
  114      const auto json =
  115          formatter.toJson(single);
  116  
  117      if (
  118          json.find("UNSUPPORTED_T2") ==
  119          std::string::npos)
  120      {
  121          std::cerr
  122              << "[FAIL] JSON output"
  123              << std::endl;
  124  
  125          return 1;
  126      }
  127  
  128      std::cout
  129          << json
  130          << std::endl;
  131  
  132      std::cout
  133          << "[PASS] single-hand Cartesian blocked on T2"
  134          << std::endl;
  135  
  136      std::cout
  137          << "[PASS] dual-hand Cartesian blocked on T2"
  138          << std::endl;
  139  
  140      std::cout
  141          << "[PASS] Cartesian stop blocked on T2"
  142          << std::endl;
  143  
  144      std::cout
  145          << "[PASS] gripper deferred to Section 22"
  146          << std::endl;
  147  
  148      std::cout
  149          << "[PASS] dexterous hand deferred to Section 23"
  150          << std::endl;
  151  
  152      std::cout
  153          << "[PASS] no low-level fallback"
  154          << std::endl;
  155  
  156      std::cout
  157          << "[PASS] Section 21"
  158          << std::endl;
  159  
  160      return 0;
  161  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/end_effector_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/end_effector_guard.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_guard.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/end_effector_service.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | booster_t2::EndEffectorService service; | Statement / continuation | Contributes booster_t2::EndEffectorService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | booster_t2::EndEffectorGuard guard; | Statement / continuation | Contributes booster_t2::EndEffectorGuard guard; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | booster_t2::EndEffectorFormatter formatter; | Statement / continuation | Contributes booster_t2::EndEffectorFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | const auto single = | Statement / continuation | Contributes const auto single = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | service.queryT2( | Call, signature or argument list | Uses service.queryT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.queryT2 |
| 16 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | SINGLE_HAND_CARTESIAN_MOVE); | Statement / continuation | Contributes SINGLE_HAND_CARTESIAN_MOVE); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | single.support != | Statement / continuation | Contributes single.support != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | booster_t2::EndEffectorSupport:: | Statement / continuation | Contributes booster_t2::EndEffectorSupport:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | UNSUPPORTED_T2 \|\| | Statement / continuation | Contributes UNSUPPORTED_T2 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | single.command_allowed) | Statement / continuation | Contributes single.command_allowed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | &lt;&lt; "[FAIL] single-hand Cartesian guard" | JSX or markup | Contributes &lt;&lt; "[FAIL] single-hand Cartesian guard" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | const auto dual = | Statement / continuation | Contributes const auto dual = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | service.queryT2( | Call, signature or argument list | Uses service.queryT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.queryT2 |
| 34 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | DUAL_HAND_CARTESIAN_MOVE); | Statement / continuation | Contributes DUAL_HAND_CARTESIAN_MOVE); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | dual.support != | Statement / continuation | Contributes dual.support != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | booster_t2::EndEffectorSupport:: | Statement / continuation | Contributes booster_t2::EndEffectorSupport:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | UNSUPPORTED_T2 \|\| | Statement / continuation | Contributes UNSUPPORTED_T2 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | dual.command_allowed) | Statement / continuation | Contributes dual.command_allowed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;&lt; "[FAIL] dual-hand Cartesian guard" | JSX or markup | Contributes &lt;&lt; "[FAIL] dual-hand Cartesian guard" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | const auto stop = | Statement / continuation | Contributes const auto stop = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | service.queryT2( | Call, signature or argument list | Uses service.queryT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.queryT2 |
| 52 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | STOP_CARTESIAN_MOVE); | Statement / continuation | Contributes STOP_CARTESIAN_MOVE); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | stop.support != | Statement / continuation | Contributes stop.support != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | booster_t2::EndEffectorSupport:: | Statement / continuation | Contributes booster_t2::EndEffectorSupport:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | UNSUPPORTED_T2 \|\| | Statement / continuation | Contributes UNSUPPORTED_T2 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | stop.command_allowed) | Statement / continuation | Contributes stop.command_allowed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;&lt; "[FAIL] stop Cartesian guard" | JSX or markup | Contributes &lt;&lt; "[FAIL] stop Cartesian guard" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | const auto gripper = | Statement / continuation | Contributes const auto gripper = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | service.queryT2( | Call, signature or argument list | Uses service.queryT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.queryT2 |
| 70 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | GRIPPER_CONTROL); | Statement / continuation | Contributes GRIPPER_CONTROL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | gripper.support != | Statement / continuation | Contributes gripper.support != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | booster_t2::EndEffectorSupport:: | Statement / continuation | Contributes booster_t2::EndEffectorSupport:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | DEFERRED_TO_SECTION_22) | Statement / continuation | Contributes DEFERRED_TO_SECTION_22) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | &lt;&lt; "[FAIL] gripper separation" | JSX or markup | Contributes &lt;&lt; "[FAIL] gripper separation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | const auto dexterous = | Statement / continuation | Contributes const auto dexterous = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | service.queryT2( | Call, signature or argument list | Uses service.queryT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.queryT2 |
| 87 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | DEXTEROUS_HAND_CONTROL); | Statement / continuation | Contributes DEXTEROUS_HAND_CONTROL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | dexterous.support != | Statement / continuation | Contributes dexterous.support != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | booster_t2::EndEffectorSupport:: | Statement / continuation | Contributes booster_t2::EndEffectorSupport:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | DEFERRED_TO_SECTION_23) | Statement / continuation | Contributes DEFERRED_TO_SECTION_23) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | &lt;&lt; "[FAIL] dexterous-hand separation" | JSX or markup | Contributes &lt;&lt; "[FAIL] dexterous-hand separation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | guard.allowForT2( | Call, signature or argument list | Uses guard.allowForT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | guard.allowForT2 |
| 104 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | SINGLE_HAND_CARTESIAN_MOVE)) | Statement / continuation | Contributes SINGLE_HAND_CARTESIAN_MOVE)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | &lt;&lt; "[FAIL] unsupported command allowed" | JSX or markup | Contributes &lt;&lt; "[FAIL] unsupported command allowed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | formatter.toJson(single); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | json.find("UNSUPPORTED_T2") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 119 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | &lt;&lt; "[FAIL] JSON output" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON output" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 126 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | &lt;&lt; "[PASS] single-hand Cartesian blocked on T2" | JSX or markup | Contributes &lt;&lt; "[PASS] single-hand Cartesian blocked on T2" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | &lt;&lt; "[PASS] dual-hand Cartesian blocked on T2" | JSX or markup | Contributes &lt;&lt; "[PASS] dual-hand Cartesian blocked on T2" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;&lt; "[PASS] Cartesian stop blocked on T2" | JSX or markup | Contributes &lt;&lt; "[PASS] Cartesian stop blocked on T2" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | &lt;&lt; "[PASS] gripper deferred to Section 22" | JSX or markup | Contributes &lt;&lt; "[PASS] gripper deferred to Section 22" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | &lt;&lt; "[PASS] dexterous hand deferred to Section 23" | JSX or markup | Contributes &lt;&lt; "[PASS] dexterous hand deferred to Section 23" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | &lt;&lt; "[PASS] no low-level fallback" | JSX or markup | Contributes &lt;&lt; "[PASS] no low-level fallback" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | &lt;&lt; "[PASS] Section 21" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 21" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-140478c2dcc047"></a>

#### 10.1141 Booster_T2/tests/test_extended_action_capability.cpp

- Package and format — · cpp · test/development. 290 lines.
- Role test extended action capability — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/extended_action_capability.hpp](part_075.md#f-f21c40e66d9bef), [Booster_T2/include/booster_t2/extended_action_formatter.hpp](part_075.md#f-9cfba88704e5ff).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  #include "booster_t2/extended_action_capability.hpp"
    4  #include "booster_t2/extended_action_formatter.hpp"
    5  
    6  int main()
    7  {
    8      using namespace booster_t2;
    9  
   10      const auto catalog =
   11          makeT2ExtendedActionCatalog();
   12  
   13      if (catalog.empty())
   14      {
   15          std::cerr
   16              << "[FAIL] empty catalog"
   17              << std::endl;
   18  
   19          return 1;
   20      }
   21  
   22      const auto expect =
   23          [&catalog](
   24              ExtendedAction action,
   25              ActionCapabilityState state)
   26          {
   27              const auto* item =
   28                  findExtendedActionCapability(
   29                      catalog,
   30                      action);
   31  
   32              return
   33                  item != nullptr &&
   34                  item->state == state &&
   35                  !item->executable_in_section24;
   36          };
   37  
   38      if (!expect(
   39              ExtendedAction::WAVE_HAND,
   40              ActionCapabilityState::
   41                  ALREADY_IMPLEMENTED))
   42      {
   43          std::cerr
   44              << "[FAIL] WaveHand classification"
   45              << std::endl;
   46  
   47          return 1;
   48      }
   49  
   50      if (!expect(
   51              ExtendedAction::LIE_DOWN,
   52              ActionCapabilityState::
   53                  T2_SUPPORTED))
   54      {
   55          std::cerr
   56              << "[FAIL] LieDown classification"
   57              << std::endl;
   58  
   59          return 1;
   60      }
   61  
   62      if (!expect(
   63              ExtendedAction::GET_UP_V1,
   64              ActionCapabilityState::
   65                  T2_SUPPORTED))
   66      {
   67          std::cerr
   68              << "[FAIL] GetUp V1 classification"
   69              << std::endl;
   70  
   71          return 1;
   72      }
   73  
   74      if (!expect(
   75              ExtendedAction::GET_UP_V2,
   76              ActionCapabilityState::
   77                  NOT_T2_SUPPORTED))
   78      {
   79          std::cerr
   80              << "[FAIL] GetUp V2 classification"
   81              << std::endl;
   82  
   83          return 1;
   84      }
   85  
   86      if (!expect(
   87              ExtendedAction::
   88                  GET_UP_WITH_MODE_WALKING_V1,
   89              ActionCapabilityState::
   90                  T2_SUPPORTED))
   91      {
   92          std::cerr
   93              << "[FAIL] walking GetUpWithMode"
   94              << std::endl;
   95  
   96          return 1;
   97      }
   98  
   99      if (!expect(
  100              ExtendedAction::
  101                  GET_UP_WITH_MODE_SOCCER,
  102              ActionCapabilityState::
  103                  NOT_T2_SUPPORTED))
  104      {
  105          std::cerr
  106              << "[FAIL] soccer mode classification"
  107              << std::endl;
  108  
  109          return 1;
  110      }
  111  
  112      if (!expect(
  113              ExtendedAction::
  114                  LOAD_CUSTOM_TRAINED_TRAJ,
  115              ActionCapabilityState::
  116                  T2_SUPPORTED_REQUIRES_ARTIFACT))
  117      {
  118          std::cerr
  119              << "[FAIL] trained load classification"
  120              << std::endl;
  121  
  122          return 1;
  123      }
  124  
  125      if (!expect(
  126              ExtendedAction::
  127                  ACTIVATE_CUSTOM_TRAINED_TRAJ,
  128              ActionCapabilityState::
  129                  T2_SUPPORTED_REQUIRES_ARTIFACT))
  130      {
  131          std::cerr
  132              << "[FAIL] trained activate classification"
  133              << std::endl;
  134  
  135          return 1;
  136      }
  137  
  138      if (!expect(
  139              ExtendedAction::
  140                  UNLOAD_CUSTOM_TRAINED_TRAJ,
  141              ActionCapabilityState::
  142                  T2_SUPPORTED_REQUIRES_ARTIFACT))
  143      {
  144          std::cerr
  145              << "[FAIL] trained unload classification"
  146              << std::endl;
  147  
  148          return 1;
  149      }
  150  
  151      if (!expect(
  152              ExtendedAction::
  153                  GET_TRAINED_TRAJ_STATUS,
  154              ActionCapabilityState::
  155                  T2_SUPPORTED))
  156      {
  157          std::cerr
  158              << "[FAIL] trained status classification"
  159              << std::endl;
  160  
  161          return 1;
  162      }
  163  
  164      if (!expect(
  165              ExtendedAction::RECORD_TRAJECTORY,
  166              ActionCapabilityState::
  167                  NOT_T2_SUPPORTED))
  168      {
  169          std::cerr
  170              << "[FAIL] RecordTrajectory classification"
  171              << std::endl;
  172  
  173          return 1;
  174      }
  175  
  176      if (!expect(
  177              ExtendedAction::REPLAY_TRAJECTORY,
  178              ActionCapabilityState::
  179                  NOT_T2_SUPPORTED))
  180      {
  181          std::cerr
  182              << "[FAIL] ReplayTrajectory classification"
  183              << std::endl;
  184  
  185          return 1;
  186      }
  187  
  188      if (!expect(
  189              ExtendedAction::
  190                  UPPER_BODY_CUSTOM_CONTROL,
  191              ActionCapabilityState::
  192                  EXCLUDED_BY_POLICY))
  193      {
  194          std::cerr
  195              << "[FAIL] UpperBodyCustomControl policy"
  196              << std::endl;
  197  
  198          return 1;
  199      }
  200  
  201      if (!expect(
  202              ExtendedAction::SHOOT,
  203              ActionCapabilityState::
  204                  CONFIGURATION_DEPENDENT))
  205      {
  206          std::cerr
  207              << "[FAIL] Shoot classification"
  208              << std::endl;
  209  
  210          return 1;
  211      }
  212  
  213      for (const auto& item : catalog)
  214      {
  215          if (item.executable_in_section24)
  216          {
  217              std::cerr
  218                  << "[FAIL] Section 24 must be read-only"
  219                  << std::endl;
  220  
  221              return 1;
  222          }
  223      }
  224  
  225      ExtendedActionFormatter formatter;
  226  
  227      const auto json =
  228          formatter.toJson(catalog);
  229  
  230      if (
  231          json.find(
  232              "\"LOAD_CUSTOM_TRAINED_TRAJ\"") ==
  233              std::string::npos ||
  234          json.find(
  235              "\"EXCLUDED_BY_POLICY\"") ==
  236              std::string::npos)
  237      {
  238          std::cerr
  239              << "[FAIL] JSON catalog"
  240              << std::endl;
  241  
  242          return 1;
  243      }
  244  
  245      std::cout
  246          << "[PASS] Section 20 actions classified"
  247          << std::endl;
  248  
  249      std::cout
  250          << "[PASS] T2 LieDown capability"
  251          << std::endl;
  252  
  253      std::cout
  254          << "[PASS] GetUp V1/V2 distinction"
  255          << std::endl;
  256  
  257      std::cout
  258          << "[PASS] GetUpWithMode T2 walking-only distinction"
  259          << std::endl;
  260  
  261      std::cout
  262          << "[PASS] custom trained trajectory T2 capability"
  263          << std::endl;
  264  
  265      std::cout
  266          << "[PASS] RecordTrajectory blocked for T2"
  267          << std::endl;
  268  
  269      std::cout
  270          << "[PASS] ReplayTrajectory blocked for T2"
  271          << std::endl;
  272  
  273      std::cout
  274          << "[PASS] configuration-dependent actions classified"
  275          << std::endl;
  276  
  277      std::cout
  278          << "[PASS] UpperBodyCustomControl excluded"
  279          << std::endl;
  280  
  281      std::cout
  282          << "[PASS] Section 24 executes zero actions"
  283          << std::endl;
  284  
  285      std::cout
  286          << "[PASS] Section 24"
  287          << std::endl;
  288  
  289      return 0;
  290  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/extended_action_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/extended_action_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | const auto catalog = | Statement / continuation | Contributes const auto catalog = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | makeT2ExtendedActionCatalog(); | Call, signature or argument list | Uses makeT2ExtendedActionCatalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeT2ExtendedActionCatalog |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | if (catalog.empty()) | Branch, loop or handler | Controls the following block with if (catalog.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | &lt;&lt; "[FAIL] empty catalog" | JSX or markup | Contributes &lt;&lt; "[FAIL] empty catalog" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | const auto expect = | Statement / continuation | Contributes const auto expect = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | [&catalog]( | Statement / continuation | Contributes [&catalog]( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ExtendedAction action, | Statement / continuation | Contributes ExtendedAction action, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ActionCapabilityState state) | Statement / continuation | Contributes ActionCapabilityState state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | const auto* item = | Statement / continuation | Contributes const auto* item = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | findExtendedActionCapability( | Call, signature or argument list | Uses findExtendedActionCapability in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | findExtendedActionCapability |
| 29 | catalog, | Statement / continuation | Contributes catalog, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | action); | Statement / continuation | Contributes action); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | item != nullptr && | Statement / continuation | Contributes item != nullptr && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | item-&gt;state == state && | Statement / continuation | Contributes item-&gt;state == state && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | !item-&gt;executable_in_section24; | Statement / continuation | Contributes !item-&gt;executable_in_section24; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | ExtendedAction::WAVE_HAND, | Statement / continuation | Contributes ExtendedAction::WAVE_HAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ALREADY_IMPLEMENTED)) | Statement / continuation | Contributes ALREADY_IMPLEMENTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;&lt; "[FAIL] WaveHand classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] WaveHand classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | ExtendedAction::LIE_DOWN, | Statement / continuation | Contributes ExtendedAction::LIE_DOWN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | T2_SUPPORTED)) | Statement / continuation | Contributes T2_SUPPORTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | &lt;&lt; "[FAIL] LieDown classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] LieDown classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | ExtendedAction::GET_UP_V1, | Statement / continuation | Contributes ExtendedAction::GET_UP_V1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | T2_SUPPORTED)) | Statement / continuation | Contributes T2_SUPPORTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; "[FAIL] GetUp V1 classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] GetUp V1 classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 75 | ExtendedAction::GET_UP_V2, | Statement / continuation | Contributes ExtendedAction::GET_UP_V2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | NOT_T2_SUPPORTED)) | Statement / continuation | Contributes NOT_T2_SUPPORTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; "[FAIL] GetUp V2 classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] GetUp V2 classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 87 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | GET_UP_WITH_MODE_WALKING_V1, | Statement / continuation | Contributes GET_UP_WITH_MODE_WALKING_V1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | T2_SUPPORTED)) | Statement / continuation | Contributes T2_SUPPORTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | &lt;&lt; "[FAIL] walking GetUpWithMode" | JSX or markup | Contributes &lt;&lt; "[FAIL] walking GetUpWithMode" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 100 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | GET_UP_WITH_MODE_SOCCER, | Statement / continuation | Contributes GET_UP_WITH_MODE_SOCCER, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | NOT_T2_SUPPORTED)) | Statement / continuation | Contributes NOT_T2_SUPPORTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | &lt;&lt; "[FAIL] soccer mode classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] soccer mode classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | LOAD_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes LOAD_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | T2_SUPPORTED_REQUIRES_ARTIFACT)) | Statement / continuation | Contributes T2_SUPPORTED_REQUIRES_ARTIFACT)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | &lt;&lt; "[FAIL] trained load classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] trained load classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 126 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | ACTIVATE_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes ACTIVATE_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | T2_SUPPORTED_REQUIRES_ARTIFACT)) | Statement / continuation | Contributes T2_SUPPORTED_REQUIRES_ARTIFACT)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | &lt;&lt; "[FAIL] trained activate classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] trained activate classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 139 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | UNLOAD_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes UNLOAD_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | T2_SUPPORTED_REQUIRES_ARTIFACT)) | Statement / continuation | Contributes T2_SUPPORTED_REQUIRES_ARTIFACT)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | &lt;&lt; "[FAIL] trained unload classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] trained unload classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 152 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | GET_TRAINED_TRAJ_STATUS, | Statement / continuation | Contributes GET_TRAINED_TRAJ_STATUS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | T2_SUPPORTED)) | Statement / continuation | Contributes T2_SUPPORTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | &lt;&lt; "[FAIL] trained status classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] trained status classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 162 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 165 | ExtendedAction::RECORD_TRAJECTORY, | Statement / continuation | Contributes ExtendedAction::RECORD_TRAJECTORY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | NOT_T2_SUPPORTED)) | Statement / continuation | Contributes NOT_T2_SUPPORTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | &lt;&lt; "[FAIL] RecordTrajectory classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] RecordTrajectory classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 177 | ExtendedAction::REPLAY_TRAJECTORY, | Statement / continuation | Contributes ExtendedAction::REPLAY_TRAJECTORY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | NOT_T2_SUPPORTED)) | Statement / continuation | Contributes NOT_T2_SUPPORTED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | &lt;&lt; "[FAIL] ReplayTrajectory classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] ReplayTrajectory classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 183 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 186 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 189 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | UPPER_BODY_CUSTOM_CONTROL, | Statement / continuation | Contributes UPPER_BODY_CUSTOM_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | EXCLUDED_BY_POLICY)) | Statement / continuation | Contributes EXCLUDED_BY_POLICY)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | &lt;&lt; "[FAIL] UpperBodyCustomControl policy" | JSX or markup | Contributes &lt;&lt; "[FAIL] UpperBodyCustomControl policy" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 199 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | if (!expect( | Branch, loop or handler | Controls the following block with if (!expect(. | Can change which calls and state updates execute. | Enclosing implementation |
| 202 | ExtendedAction::SHOOT, | Statement / continuation | Contributes ExtendedAction::SHOOT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | ActionCapabilityState:: | Statement / continuation | Contributes ActionCapabilityState:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | CONFIGURATION_DEPENDENT)) | Statement / continuation | Contributes CONFIGURATION_DEPENDENT)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | &lt;&lt; "[FAIL] Shoot classification" | JSX or markup | Contributes &lt;&lt; "[FAIL] Shoot classification" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | for (const auto& item : catalog) | Branch, loop or handler | Controls the following block with for (const auto& item : catalog). | Can change which calls and state updates execute. | Enclosing implementation |
| 214 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 | if (item.executable_in_section24) | Branch, loop or handler | Controls the following block with if (item.executable_in_section24). | Can change which calls and state updates execute. | Enclosing implementation |
| 216 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | &lt;&lt; "[FAIL] Section 24 must be read-only" | JSX or markup | Contributes &lt;&lt; "[FAIL] Section 24 must be read-only" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 219 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 222 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | ExtendedActionFormatter formatter; | Statement / continuation | Contributes ExtendedActionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | formatter.toJson(catalog); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 231 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 232 | "\\"LOAD_CUSTOM_TRAINED_TRAJ\\"") == | Statement / continuation | Contributes "\\"LOAD_CUSTOM_TRAINED_TRAJ\\"") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | std::string::npos \|\| | Statement / continuation | Contributes std::string::npos \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 235 | "\\"EXCLUDED_BY_POLICY\\"") == | Statement / continuation | Contributes "\\"EXCLUDED_BY_POLICY\\"") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | &lt;&lt; "[FAIL] JSON catalog" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON catalog" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 240 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 243 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | &lt;&lt; "[PASS] Section 20 actions classified" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 20 actions classified" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 247 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | &lt;&lt; "[PASS] T2 LieDown capability" | JSX or markup | Contributes &lt;&lt; "[PASS] T2 LieDown capability" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 251 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | &lt;&lt; "[PASS] GetUp V1/V2 distinction" | JSX or markup | Contributes &lt;&lt; "[PASS] GetUp V1/V2 distinction" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 255 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | &lt;&lt; "[PASS] GetUpWithMode T2 walking-only distinction" | JSX or markup | Contributes &lt;&lt; "[PASS] GetUpWithMode T2 walking-only distinction" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 259 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | &lt;&lt; "[PASS] custom trained trajectory T2 capability" | JSX or markup | Contributes &lt;&lt; "[PASS] custom trained trajectory T2 capability" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 263 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | &lt;&lt; "[PASS] RecordTrajectory blocked for T2" | JSX or markup | Contributes &lt;&lt; "[PASS] RecordTrajectory blocked for T2" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 267 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | &lt;&lt; "[PASS] ReplayTrajectory blocked for T2" | JSX or markup | Contributes &lt;&lt; "[PASS] ReplayTrajectory blocked for T2" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 271 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | &lt;&lt; "[PASS] configuration-dependent actions classified" | JSX or markup | Contributes &lt;&lt; "[PASS] configuration-dependent actions classified" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 275 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | &lt;&lt; "[PASS] UpperBodyCustomControl excluded" | JSX or markup | Contributes &lt;&lt; "[PASS] UpperBodyCustomControl excluded" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 279 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | &lt;&lt; "[PASS] Section 24 executes zero actions" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 24 executes zero actions" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 283 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | &lt;&lt; "[PASS] Section 24" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 24" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 287 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 290 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3c26f1e2109323"></a>

#### 10.1142 Booster_T2/tests/test_gamepad_teleop.cpp

- Package and format — · cpp · test/development. 495 lines.
- Role test gamepad teleop — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gamepad_axis.hpp](part_075.md#f-57e3be14e102aa), [Booster_T2/include/booster_t2/gamepad_teleop_evaluator.hpp](part_075.md#f-4a962894e88b87), [Booster_T2/include/booster_t2/gamepad_teleop_formatter.hpp](part_075.md#f-59f02e489b0ab2), [Booster_T2/include/booster_t2/gamepad_teleop_mapper.hpp](part_075.md#f-1b4be73280c790), [Booster_T2/include/booster_t2/linux_gamepad.hpp](part_075.md#f-a8d39da4b5e727).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cmath>
    2  #include <cstdint>
    3  #include <iostream>
    4  #include <string>
    5  
    6  #include <booster/robot/common/robot_shared.hpp>
    7  
    8  #include "booster_t2/gamepad_axis.hpp"
    9  #include "booster_t2/gamepad_teleop_evaluator.hpp"
   10  #include "booster_t2/gamepad_teleop_formatter.hpp"
   11  #include "booster_t2/gamepad_teleop_mapper.hpp"
   12  #include "booster_t2/linux_gamepad.hpp"
   13  
   14  namespace {
   15  
   16  bool Near(
   17      float a,
   18      float b,
   19      float eps = 0.001F)
   20  {
   21      return std::fabs(a - b) <= eps;
   22  }
   23  
   24  }  // namespace
   25  
   26  int main()
   27  {
   28      using namespace booster_t2;
   29  
   30      /*
   31       * Signed int16 normalization.
   32       */
   33      if (
   34          !Near(
   35              GamepadAxis::normalize(32767),
   36              1.0F) ||
   37          !Near(
   38              GamepadAxis::normalize(-32768),
   39              -1.0F) ||
   40          !Near(
   41              GamepadAxis::normalize(0),
   42              0.0F))
   43      {
   44          std::cerr
   45              << "[FAIL] axis normalization"
   46              << std::endl;
   47  
   48          return 1;
   49      }
   50  
   51      /*
   52       * Deadzone.
   53       */
   54      if (
   55          GamepadAxis::applyDeadzone(
   56              0.10F,
   57              0.15F) != 0.0F)
   58      {
   59          std::cerr
   60              << "[FAIL] center deadzone"
   61              << std::endl;
   62  
   63          return 1;
   64      }
   65  
   66      GamepadTeleopMapper mapper;
   67  
   68      GamepadState state;
   69  
   70      state.connected = true;
   71      state.read_ok = true;
   72      state.deadman_pressed = true;
   73  
   74      /*
   75       * Forward: typical stick-up is negative Y.
   76       */
   77      state.axis_vx = -1.0F;
   78  
   79      auto mapped =
   80          mapper.map(state);
   81  
   82      if (
   83          mapped.status !=
   84              GamepadTeleopStatus::
   85                  MOTION_REQUEST ||
   86          !Near(
   87              mapped.command.vx_mps,
   88              0.08F))
   89      {
   90          std::cerr
   91              << "[FAIL] forward mapping"
   92              << std::endl;
   93  
   94          return 1;
   95      }
   96  
   97      /*
   98       * Backward.
   99       */
  100      state.axis_vx = 1.0F;
  101  
  102      mapped =
  103          mapper.map(state);
  104  
  105      if (
  106          !Near(
  107              mapped.command.vx_mps,
  108              -0.08F))
  109      {
  110          std::cerr
  111              << "[FAIL] backward mapping"
  112              << std::endl;
  113  
  114          return 1;
  115      }
  116  
  117      /*
  118       * Lateral.
  119       */
  120      state.axis_vx = 0.0F;
  121      state.axis_vy = 1.0F;
  122  
  123      mapped =
  124          mapper.map(state);
  125  
  126      if (
  127          !Near(
  128              mapped.command.vy_mps,
  129              0.06F))
  130      {
  131          std::cerr
  132              << "[FAIL] lateral mapping"
  133              << std::endl;
  134  
  135          return 1;
  136      }
  137  
  138      /*
  139       * Yaw.
  140       */
  141      state.axis_vy = 0.0F;
  142      state.axis_vyaw = 1.0F;
  143  
  144      mapped =
  145          mapper.map(state);
  146  
  147      if (
  148          !Near(
  149              mapped.command.vyaw_rad_s,
  150              0.15F))
  151      {
  152          std::cerr
  153              << "[FAIL] yaw mapping"
  154              << std::endl;
  155  
  156          return 1;
  157      }
  158  
  159      /*
  160       * Combined.
  161       */
  162      state.axis_vx = -1.0F;
  163      state.axis_vy = 1.0F;
  164      state.axis_vyaw = -1.0F;
  165  
  166      mapped =
  167          mapper.map(state);
  168  
  169      if (
  170          !Near(mapped.command.vx_mps, 0.08F) ||
  171          !Near(mapped.command.vy_mps, 0.06F) ||
  172          !Near(mapped.command.vyaw_rad_s, -0.15F))
  173      {
  174          std::cerr
  175              << "[FAIL] combined mapping"
  176              << std::endl;
  177  
  178          return 1;
  179      }
  180  
  181      /*
  182       * Deadman released -> STOP.
  183       */
  184      state.deadman_pressed = false;
  185  
  186      mapped =
  187          mapper.map(state);
  188  
  189      if (
  190          mapped.status !=
  191              GamepadTeleopStatus::
  192                  STOP_REQUEST ||
  193          !mapped.stop_required)
  194      {
  195          std::cerr
  196              << "[FAIL] deadman release"
  197              << std::endl;
  198  
  199          return 1;
  200      }
  201  
  202      /*
  203       * Disconnect -> STOP.
  204       */
  205      state.connected = false;
  206      state.deadman_pressed = true;
  207  
  208      mapped =
  209          mapper.map(state);
  210  
  211      if (
  212          mapped.status !=
  213              GamepadTeleopStatus::
  214                  DISCONNECTED ||
  215          !mapped.stop_required)
  216      {
  217          std::cerr
  218              << "[FAIL] disconnect stop"
  219              << std::endl;
  220  
  221          return 1;
  222      }
  223  
  224      /*
  225       * Read error -> STOP.
  226       */
  227      state.connected = true;
  228      state.read_ok = false;
  229  
  230      mapped =
  231          mapper.map(state);
  232  
  233      if (
  234          mapped.status !=
  235              GamepadTeleopStatus::
  236                  READ_ERROR ||
  237          !mapped.stop_required)
  238      {
  239          std::cerr
  240              << "[FAIL] read error stop"
  241              << std::endl;
  242  
  243          return 1;
  244      }
  245  
  246      /*
  247       * Neutral -> STOP.
  248       */
  249      state.read_ok = true;
  250      state.axis_vx = 0.0F;
  251      state.axis_vy = 0.0F;
  252      state.axis_vyaw = 0.0F;
  253  
  254      mapped =
  255          mapper.map(state);
  256  
  257      if (
  258          mapped.status !=
  259              GamepadTeleopStatus::
  260                  STOP_REQUEST ||
  261          !mapped.stop_required)
  262      {
  263          std::cerr
  264              << "[FAIL] neutral stop"
  265              << std::endl;
  266  
  267          return 1;
  268      }
  269  
  270      /*
  271       * Linux device state decoder.
  272       */
  273      LinuxGamepadState linux_state(
  274          4,
  275          8);
  276  
  277      linux_state.applyAxis(
  278          1,
  279          -32768);
  280  
  281      linux_state.applyAxis(
  282          0,
  283          32767);
  284  
  285      linux_state.applyAxis(
  286          3,
  287          16384);
  288  
  289      linux_state.applyButton(
  290          4,
  291          1);
  292  
  293      const auto decoded =
  294          linux_state.toTeleopState(
  295              mapper.config().mapping);
  296  
  297      if (
  298          !decoded.deadman_pressed ||
  299          !Near(decoded.axis_vx, -1.0F) ||
  300          !Near(decoded.axis_vy, 1.0F) ||
  301          decoded.axis_vyaw <= 0.49F)
  302      {
  303          std::cerr
  304              << "[FAIL] Linux js_event state decoding"
  305              << std::endl;
  306  
  307          return 1;
  308      }
  309  
  310      /*
  311       * Section 17 authorization.
  312       */
  313      LocomotionSupervisorContext context;
  314  
  315      context.enable_hardware = true;
  316      context.enable_commands = true;
  317      context.explicit_execute = true;
  318      context.operator_deadman = true;
  319      context.service_available = true;
  320      context.state_fresh = true;
  321      context.mode_query_valid = true;
  322  
  323      context.current_mode =
  324          static_cast<int>(
  325              booster::robot::RobotMode::kWalking);
  326  
  327      GamepadState authorized_state;
  328  
  329      authorized_state.connected = true;
  330      authorized_state.read_ok = true;
  331      authorized_state.deadman_pressed = true;
  332      authorized_state.axis_vx = -1.0F;
  333  
  334      mapped =
  335          mapper.map(
  336              authorized_state);
  337  
  338      GamepadTeleopEvaluator evaluator;
  339  
  340      auto decision =
  341          evaluator.evaluate(
  342              mapped,
  343              context);
  344  
  345      if (
  346          !decision.supervisor_evaluated ||
  347          !decision.motion_authorized ||
  348          decision.stop_required)
  349      {
  350          std::cerr
  351              << "[FAIL] supervisor authorization"
  352              << std::endl;
  353  
  354          return 1;
  355      }
  356  
  357      /*
  358       * Supervisor block must resolve to stop.
  359       */
  360      context.operator_deadman =
  361          false;
  362  
  363      decision =
  364          evaluator.evaluate(
  365              mapped,
  366              context);
  367  
  368      if (
  369          decision.motion_authorized ||
  370          !decision.stop_required ||
  371          decision.status !=
  372              GamepadTeleopStatus::
  373                  BLOCKED_SUPERVISOR)
  374      {
  375          std::cerr
  376              << "[FAIL] supervisor rejection stop"
  377              << std::endl;
  378  
  379          return 1;
  380      }
  381  
  382      /*
  383       * Output must remain beneath Section 17 limits.
  384       */
  385      const auto& config =
  386          mapper.config();
  387  
  388      if (
  389          config.forward_speed_mps > 0.25F ||
  390          config.lateral_speed_mps > 0.25F ||
  391          config.yaw_rate_rad_s > 0.50F)
  392      {
  393          std::cerr
  394              << "[FAIL] gamepad speed exceeds Section 17 limits"
  395              << std::endl;
  396  
  397          return 1;
  398      }
  399  
  400      GamepadTeleopFormatter formatter;
  401  
  402      context.operator_deadman = true;
  403  
  404      decision =
  405          evaluator.evaluate(
  406              mapper.map(
  407                  authorized_state),
  408              context);
  409  
  410      const auto json =
  411          formatter.toJson(
  412              decision);
  413  
  414      if (
  415          json.find(
  416              "\"motion_authorized\":true") ==
  417              std::string::npos)
  418      {
  419          std::cerr
  420              << "[FAIL] gamepad JSON"
  421              << std::endl;
  422  
  423          return 1;
  424      }
  425  
  426      std::cout
  427          << json
  428          << std::endl;
  429  
  430      std::cout
  431          << "[PASS] signed int16 axis normalization"
  432          << std::endl;
  433  
  434      std::cout
  435          << "[PASS] center deadzone"
  436          << std::endl;
  437  
  438      std::cout
  439          << "[PASS] forward/back mapping"
  440          << std::endl;
  441  
  442      std::cout
  443          << "[PASS] lateral mapping"
  444          << std::endl;
  445  
  446      std::cout
  447          << "[PASS] yaw mapping"
  448          << std::endl;
  449  
  450      std::cout
  451          << "[PASS] combined-axis mapping"
  452          << std::endl;
  453  
  454      std::cout
  455          << "[PASS] deadman release -> stop"
  456          << std::endl;
  457  
  458      std::cout
  459          << "[PASS] disconnect -> stop"
  460          << std::endl;
  461  
  462      std::cout
  463          << "[PASS] read error -> stop"
  464          << std::endl;
  465  
  466      std::cout
  467          << "[PASS] neutral sticks -> stop"
  468          << std::endl;
  469  
  470      std::cout
  471          << "[PASS] Linux joystick state decoder"
  472          << std::endl;
  473  
  474      std::cout
  475          << "[PASS] Section 17 integration"
  476          << std::endl;
  477  
  478      std::cout
  479          << "[PASS] supervisor rejection -> stop"
  480          << std::endl;
  481  
  482      std::cout
  483          << "[PASS] Section 17 speed envelope"
  484          << std::endl;
  485  
  486      std::cout
  487          << "[PASS] gamepad JSON"
  488          << std::endl;
  489  
  490      std::cout
  491          << "[PASS] Section 29"
  492          << std::endl;
  493  
  494      return 0;
  495  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include &lt;booster/robot/common/robot_shared.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/robot_shared.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | #include "booster_t2/gamepad_axis.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_axis.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/gamepad_teleop_evaluator.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_evaluator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "booster_t2/gamepad_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 | #include "booster_t2/gamepad_teleop_mapper.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_mapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 | #include "booster_t2/linux_gamepad.hpp" | Preprocessor directive | Applies #include "booster_t2/linux_gamepad.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | bool Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 17 | float a, | Statement / continuation | Contributes float a, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | float b, | Statement / continuation | Contributes float b, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | float eps = 0.001F) | Assignment / declaration | Sets or initializes state with float eps = 0.001F). | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | return std::fabs(a - b) &lt;= eps; | Control transfer | Executes return std::fabs(a - b) &lt;= eps; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * Signed int16 normalization. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 35 | GamepadAxis::normalize(32767), | Call, signature or argument list | Uses GamepadAxis::normalize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::normalize |
| 36 | 1.0F) \|\| | Statement / continuation | Contributes 1.0F) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 38 | GamepadAxis::normalize(-32768), | Call, signature or argument list | Uses GamepadAxis::normalize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::normalize |
| 39 | -1.0F) \|\| | Statement / continuation | Contributes -1.0F) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 41 | GamepadAxis::normalize(0), | Call, signature or argument list | Uses GamepadAxis::normalize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::normalize |
| 42 | 0.0F)) | Statement / continuation | Contributes 0.0F)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; "[FAIL] axis normalization" | JSX or markup | Contributes &lt;&lt; "[FAIL] axis normalization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | * Deadzone. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | GamepadAxis::applyDeadzone( | Call, signature or argument list | Uses GamepadAxis::applyDeadzone in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::applyDeadzone |
| 56 | 0.10F, | Statement / continuation | Contributes 0.10F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | 0.15F) != 0.0F) | Statement / continuation | Contributes 0.15F) != 0.0F) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | &lt;&lt; "[FAIL] center deadzone" | JSX or markup | Contributes &lt;&lt; "[FAIL] center deadzone" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | GamepadTeleopMapper mapper; | Statement / continuation | Contributes GamepadTeleopMapper mapper; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | GamepadState state; | Statement / continuation | Contributes GamepadState state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | state.connected = true; | Assignment / declaration | Sets or initializes state with state.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | state.read_ok = true; | Assignment / declaration | Sets or initializes state with state.read_ok = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | state.deadman_pressed = true; | Assignment / declaration | Sets or initializes state with state.deadman_pressed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | * Forward: typical stick-up is negative Y. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | state.axis_vx = -1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vx = -1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | auto mapped = | Statement / continuation | Contributes auto mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | mapped.status != | Statement / continuation | Contributes mapped.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | GamepadTeleopStatus:: | Statement / continuation | Contributes GamepadTeleopStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | MOTION_REQUEST \|\| | Statement / continuation | Contributes MOTION_REQUEST \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 87 | mapped.command.vx_mps, | Statement / continuation | Contributes mapped.command.vx_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | 0.08F)) | Statement / continuation | Contributes 0.08F)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | &lt;&lt; "[FAIL] forward mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] forward mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | * Backward. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | state.axis_vx = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vx = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 106 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 107 | mapped.command.vx_mps, | Statement / continuation | Contributes mapped.command.vx_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | -0.08F)) | Statement / continuation | Contributes -0.08F)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "[FAIL] backward mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] backward mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | * Lateral. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | state.axis_vx = 0.0F; | Assignment / declaration | Sets or initializes state with state.axis_vx = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | state.axis_vy = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vy = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 127 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 128 | mapped.command.vy_mps, | Statement / continuation | Contributes mapped.command.vy_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | 0.06F)) | Statement / continuation | Contributes 0.06F)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | &lt;&lt; "[FAIL] lateral mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] lateral mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | * Yaw. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | state.axis_vy = 0.0F; | Assignment / declaration | Sets or initializes state with state.axis_vy = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 142 | state.axis_vyaw = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vyaw = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 148 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 149 | mapped.command.vyaw_rad_s, | Statement / continuation | Contributes mapped.command.vyaw_rad_s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | 0.15F)) | Statement / continuation | Contributes 0.15F)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | &lt;&lt; "[FAIL] yaw mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] yaw mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 157 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 160 | * Combined. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | state.axis_vx = -1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vx = -1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 163 | state.axis_vy = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vy = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | state.axis_vyaw = -1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vyaw = -1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 170 | !Near(mapped.command.vx_mps, 0.08F) \|\| | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 171 | !Near(mapped.command.vy_mps, 0.06F) \|\| | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 172 | !Near(mapped.command.vyaw_rad_s, -0.15F)) | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | &lt;&lt; "[FAIL] combined mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] combined mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | * Deadman released -&gt; STOP. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | state.deadman_pressed = false; | Assignment / declaration | Sets or initializes state with state.deadman_pressed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 190 | mapped.status != | Statement / continuation | Contributes mapped.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | GamepadTeleopStatus:: | Statement / continuation | Contributes GamepadTeleopStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | STOP_REQUEST \|\| | Statement / continuation | Contributes STOP_REQUEST \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | !mapped.stop_required) | Statement / continuation | Contributes !mapped.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | &lt;&lt; "[FAIL] deadman release" | JSX or markup | Contributes &lt;&lt; "[FAIL] deadman release" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 203 | * Disconnect -&gt; STOP. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 205 | state.connected = false; | Assignment / declaration | Sets or initializes state with state.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 206 | state.deadman_pressed = true; | Assignment / declaration | Sets or initializes state with state.deadman_pressed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 212 | mapped.status != | Statement / continuation | Contributes mapped.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | GamepadTeleopStatus:: | Statement / continuation | Contributes GamepadTeleopStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | DISCONNECTED \|\| | Statement / continuation | Contributes DISCONNECTED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | !mapped.stop_required) | Statement / continuation | Contributes !mapped.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | &lt;&lt; "[FAIL] disconnect stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] disconnect stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 219 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 222 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 225 | * Read error -&gt; STOP. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 226 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | state.connected = true; | Assignment / declaration | Sets or initializes state with state.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 228 | state.read_ok = false; | Assignment / declaration | Sets or initializes state with state.read_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 234 | mapped.status != | Statement / continuation | Contributes mapped.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | GamepadTeleopStatus:: | Statement / continuation | Contributes GamepadTeleopStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | READ_ERROR \|\| | Statement / continuation | Contributes READ_ERROR \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | !mapped.stop_required) | Statement / continuation | Contributes !mapped.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | &lt;&lt; "[FAIL] read error stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] read error stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 244 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 247 | * Neutral -&gt; STOP. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | state.read_ok = true; | Assignment / declaration | Sets or initializes state with state.read_ok = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 250 | state.axis_vx = 0.0F; | Assignment / declaration | Sets or initializes state with state.axis_vx = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 251 | state.axis_vy = 0.0F; | Assignment / declaration | Sets or initializes state with state.axis_vy = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 252 | state.axis_vyaw = 0.0F; | Assignment / declaration | Sets or initializes state with state.axis_vyaw = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 258 | mapped.status != | Statement / continuation | Contributes mapped.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | GamepadTeleopStatus:: | Statement / continuation | Contributes GamepadTeleopStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | STOP_REQUEST \|\| | Statement / continuation | Contributes STOP_REQUEST \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | !mapped.stop_required) | Statement / continuation | Contributes !mapped.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | &lt;&lt; "[FAIL] neutral stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] neutral stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 265 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 268 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 271 | * Linux device state decoder. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 273 | LinuxGamepadState linux_state( | Call, signature or argument list | Uses linux_state in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linux_state |
| 274 | 4, | Statement / continuation | Contributes 4, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | 8); | Statement / continuation | Contributes 8); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | linux_state.applyAxis( | Call, signature or argument list | Uses linux_state.applyAxis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linux_state.applyAxis |
| 278 | 1, | Statement / continuation | Contributes 1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | -32768); | Statement / continuation | Contributes -32768); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | linux_state.applyAxis( | Call, signature or argument list | Uses linux_state.applyAxis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linux_state.applyAxis |
| 282 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | 32767); | Statement / continuation | Contributes 32767); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | linux_state.applyAxis( | Call, signature or argument list | Uses linux_state.applyAxis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linux_state.applyAxis |
| 286 | 3, | Statement / continuation | Contributes 3, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | 16384); | Statement / continuation | Contributes 16384); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | linux_state.applyButton( | Call, signature or argument list | Uses linux_state.applyButton in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linux_state.applyButton |
| 290 | 4, | Statement / continuation | Contributes 4, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | 1); | Statement / continuation | Contributes 1); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | const auto decoded = | Statement / continuation | Contributes const auto decoded = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | linux_state.toTeleopState( | Call, signature or argument list | Uses linux_state.toTeleopState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linux_state.toTeleopState |
| 295 | mapper.config().mapping); | Call, signature or argument list | Uses mapper.config in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.config |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 298 | !decoded.deadman_pressed \|\| | Statement / continuation | Contributes !decoded.deadman_pressed \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | !Near(decoded.axis_vx, -1.0F) \|\| | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 300 | !Near(decoded.axis_vy, 1.0F) \|\| | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 301 | decoded.axis_vyaw &lt;= 0.49F) | Statement / continuation | Contributes decoded.axis_vyaw &lt;= 0.49F) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | &lt;&lt; "[FAIL] Linux js_event state decoding" | JSX or markup | Contributes &lt;&lt; "[FAIL] Linux js_event state decoding" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 305 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 308 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 311 | * Section 17 authorization. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 312 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 313 | LocomotionSupervisorContext context; | Statement / continuation | Contributes LocomotionSupervisorContext context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | context.enable_hardware = true; | Assignment / declaration | Sets or initializes state with context.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 316 | context.enable_commands = true; | Assignment / declaration | Sets or initializes state with context.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 317 | context.explicit_execute = true; | Assignment / declaration | Sets or initializes state with context.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 318 | context.operator_deadman = true; | Assignment / declaration | Sets or initializes state with context.operator_deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 319 | context.service_available = true; | Assignment / declaration | Sets or initializes state with context.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 320 | context.state_fresh = true; | Assignment / declaration | Sets or initializes state with context.state_fresh = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 321 | context.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with context.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | context.current_mode = | Statement / continuation | Contributes context.current_mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 325 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | GamepadState authorized_state; | Statement / continuation | Contributes GamepadState authorized_state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | authorized_state.connected = true; | Assignment / declaration | Sets or initializes state with authorized_state.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 330 | authorized_state.read_ok = true; | Assignment / declaration | Sets or initializes state with authorized_state.read_ok = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 331 | authorized_state.deadman_pressed = true; | Assignment / declaration | Sets or initializes state with authorized_state.deadman_pressed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 332 | authorized_state.axis_vx = -1.0F; | Assignment / declaration | Sets or initializes state with authorized_state.axis_vx = -1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | mapped = | Statement / continuation | Contributes mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | mapper.map( | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 336 | authorized_state); | Statement / continuation | Contributes authorized_state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | GamepadTeleopEvaluator evaluator; | Statement / continuation | Contributes GamepadTeleopEvaluator evaluator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | auto decision = | Statement / continuation | Contributes auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 342 | mapped, | Statement / continuation | Contributes mapped, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 346 | !decision.supervisor_evaluated \|\| | Statement / continuation | Contributes !decision.supervisor_evaluated \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | !decision.motion_authorized \|\| | Statement / continuation | Contributes !decision.motion_authorized \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | decision.stop_required) | Statement / continuation | Contributes decision.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | &lt;&lt; "[FAIL] supervisor authorization" | JSX or markup | Contributes &lt;&lt; "[FAIL] supervisor authorization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 352 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 355 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 358 | * Supervisor block must resolve to stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 359 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 360 | context.operator_deadman = | Statement / continuation | Contributes context.operator_deadman = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 363 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 365 | mapped, | Statement / continuation | Contributes mapped, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 369 | decision.motion_authorized \|\| | Statement / continuation | Contributes decision.motion_authorized \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | !decision.stop_required \|\| | Statement / continuation | Contributes !decision.stop_required \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | decision.status != | Statement / continuation | Contributes decision.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | GamepadTeleopStatus:: | Statement / continuation | Contributes GamepadTeleopStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | BLOCKED_SUPERVISOR) | Statement / continuation | Contributes BLOCKED_SUPERVISOR) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 375 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | &lt;&lt; "[FAIL] supervisor rejection stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] supervisor rejection stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 377 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 380 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 383 | * Output must remain beneath Section 17 limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 384 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 385 | const auto& config = | Statement / continuation | Contributes const auto& config = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | mapper.config(); | Call, signature or argument list | Uses mapper.config in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.config |
| 387 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 388 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 389 | config.forward_speed_mps &gt; 0.25F \|\| | Statement / continuation | Contributes config.forward_speed_mps &gt; 0.25F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | config.lateral_speed_mps &gt; 0.25F \|\| | Statement / continuation | Contributes config.lateral_speed_mps &gt; 0.25F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | config.yaw_rate_rad_s &gt; 0.50F) | Statement / continuation | Contributes config.yaw_rate_rad_s &gt; 0.50F) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | &lt;&lt; "[FAIL] gamepad speed exceeds Section 17 limits" | JSX or markup | Contributes &lt;&lt; "[FAIL] gamepad speed exceeds Section 17 limits" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 395 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 398 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | GamepadTeleopFormatter formatter; | Statement / continuation | Contributes GamepadTeleopFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 402 | context.operator_deadman = true; | Assignment / declaration | Sets or initializes state with context.operator_deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 406 | mapper.map( | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 407 | authorized_state), | Statement / continuation | Contributes authorized_state), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 408 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 412 | decision); | Statement / continuation | Contributes decision); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 415 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 416 | "\\"motion_authorized\\":true") == | Statement / continuation | Contributes "\\"motion_authorized\\":true") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 417 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 418 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 419 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | &lt;&lt; "[FAIL] gamepad JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] gamepad JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 421 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 424 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 425 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 426 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 428 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | &lt;&lt; "[PASS] signed int16 axis normalization" | JSX or markup | Contributes &lt;&lt; "[PASS] signed int16 axis normalization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 432 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 433 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 434 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 435 | &lt;&lt; "[PASS] center deadzone" | JSX or markup | Contributes &lt;&lt; "[PASS] center deadzone" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 436 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | &lt;&lt; "[PASS] forward/back mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] forward/back mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 440 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 441 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 442 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | &lt;&lt; "[PASS] lateral mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] lateral mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 444 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 445 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 446 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | &lt;&lt; "[PASS] yaw mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] yaw mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 448 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 450 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 451 | &lt;&lt; "[PASS] combined-axis mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] combined-axis mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 452 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 453 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 454 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | &lt;&lt; "[PASS] deadman release -&gt; stop" | JSX or markup | Contributes &lt;&lt; "[PASS] deadman release -&gt; stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 456 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 457 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 458 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | &lt;&lt; "[PASS] disconnect -&gt; stop" | JSX or markup | Contributes &lt;&lt; "[PASS] disconnect -&gt; stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 460 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 461 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 462 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 | &lt;&lt; "[PASS] read error -&gt; stop" | JSX or markup | Contributes &lt;&lt; "[PASS] read error -&gt; stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 464 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 465 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 466 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 467 | &lt;&lt; "[PASS] neutral sticks -&gt; stop" | JSX or markup | Contributes &lt;&lt; "[PASS] neutral sticks -&gt; stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 468 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 469 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 470 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 471 | &lt;&lt; "[PASS] Linux joystick state decoder" | JSX or markup | Contributes &lt;&lt; "[PASS] Linux joystick state decoder" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 472 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 473 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 474 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 475 | &lt;&lt; "[PASS] Section 17 integration" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 17 integration" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 476 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 477 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 478 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | &lt;&lt; "[PASS] supervisor rejection -&gt; stop" | JSX or markup | Contributes &lt;&lt; "[PASS] supervisor rejection -&gt; stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 480 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 481 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 482 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 483 | &lt;&lt; "[PASS] Section 17 speed envelope" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 17 speed envelope" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 484 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 485 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 486 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 487 | &lt;&lt; "[PASS] gamepad JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] gamepad JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 488 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 489 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 490 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 491 | &lt;&lt; "[PASS] Section 29" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 29" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 492 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 493 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 494 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 495 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b744f83560e4db"></a>

#### 10.1143 Booster_T2/tests/test_gripper_control.cpp

- Package and format — · cpp · test/development. 211 lines.
- Role test gripper control — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_formatter.hpp](part_075.md#f-42dd1f31ef342b), [Booster_T2/include/booster_t2/gripper_service.hpp](part_075.md#f-f4aaecd7508214), [Booster_T2/include/booster_t2/gripper_store.hpp](part_075.md#f-01a215a2c5857c), [Booster_T2/include/booster_t2/gripper_validator.hpp](part_075.md#f-76c4362d985bf3), [Booster_T2/include/booster_t2/mock_gripper_controller.hpp](part_075.md#f-5041279cf4097c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/gripper_formatter.hpp"
    5  #include "booster_t2/gripper_service.hpp"
    6  #include "booster_t2/gripper_store.hpp"
    7  #include "booster_t2/gripper_validator.hpp"
    8  #include "booster_t2/mock_gripper_controller.hpp"
    9  
   10  int main()
   11  {
   12      booster_t2::GripperValidator validator;
   13  
   14      booster_t2::GripperCommand valid;
   15  
   16      valid.side =
   17          booster_t2::GripperSide::RIGHT;
   18  
   19      valid.mode =
   20          booster_t2::GripperMode::POSITION;
   21  
   22      valid.position = 500;
   23      valid.force = 200;
   24      valid.speed = 200;
   25  
   26      if (!validator.valid(valid))
   27      {
   28          std::cerr
   29              << "[FAIL] valid parameter set"
   30              << std::endl;
   31  
   32          return 1;
   33      }
   34  
   35      auto bad_position = valid;
   36      bad_position.position = 1001;
   37  
   38      if (validator.valid(bad_position))
   39      {
   40          std::cerr
   41              << "[FAIL] position limit"
   42              << std::endl;
   43  
   44          return 1;
   45      }
   46  
   47      auto bad_force = valid;
   48      bad_force.force = 49;
   49  
   50      if (validator.valid(bad_force))
   51      {
   52          std::cerr
   53              << "[FAIL] force limit"
   54              << std::endl;
   55  
   56          return 1;
   57      }
   58  
   59      auto bad_speed = valid;
   60      bad_speed.speed = 0;
   61  
   62      if (validator.valid(bad_speed))
   63      {
   64          std::cerr
   65              << "[FAIL] speed limit"
   66              << std::endl;
   67  
   68          return 1;
   69      }
   70  
   71      booster_t2::GripperRequest request;
   72  
   73      request.command = valid;
   74  
   75      request.hardware_enabled = true;
   76      request.commands_enabled = true;
   77      request.explicit_execute = true;
   78      request.service_available = true;
   79      request.hand_catalog_available = true;
   80      request.compatible_gripper_confirmed = true;
   81      request.mode_query_valid = true;
   82      request.damping_mode = false;
   83  
   84      booster_t2::MockGripperController controller;
   85      booster_t2::GripperService service;
   86  
   87      const auto result =
   88          service.execute(
   89              controller,
   90              request);
   91  
   92      if (
   93          result.status !=
   94              booster_t2::GripperStatus::SUCCESS ||
   95          !result.sent)
   96      {
   97          std::cerr
   98              << "[FAIL] mock ControlGripper"
   99              << std::endl;
  100  
  101          return 1;
  102      }
  103  
  104      auto damping = request;
  105      damping.damping_mode = true;
  106  
  107      const auto damping_result =
  108          service.execute(
  109              controller,
  110              damping);
  111  
  112      if (
  113          damping_result.status !=
  114          booster_t2::GripperStatus::DAMPING_MODE)
  115      {
  116          std::cerr
  117              << "[FAIL] damping block"
  118              << std::endl;
  119  
  120          return 1;
  121      }
  122  
  123      auto missing = request;
  124      missing.compatible_gripper_confirmed = false;
  125  
  126      const auto missing_result =
  127          service.execute(
  128              controller,
  129              missing);
  130  
  131      if (
  132          missing_result.status !=
  133          booster_t2::GripperStatus::
  134              HARDWARE_UNAVAILABLE)
  135      {
  136          std::cerr
  137              << "[FAIL] hardware catalog gate"
  138              << std::endl;
  139  
  140          return 1;
  141      }
  142  
  143      booster_t2::GripperStore store;
  144  
  145      store.update(result);
  146  
  147      const auto snapshot =
  148          store.snapshot();
  149  
  150      booster_t2::GripperFormatter formatter;
  151  
  152      const auto json =
  153          formatter.toJson(snapshot);
  154  
  155      if (
  156          json.find("\"position\":500") ==
  157          std::string::npos)
  158      {
  159          std::cerr
  160              << "[FAIL] JSON"
  161              << std::endl;
  162  
  163          return 1;
  164      }
  165  
  166      std::cout
  167          << json
  168          << std::endl;
  169  
  170      std::cout
  171          << "[PASS] valid scaled parameters"
  172          << std::endl;
  173  
  174      std::cout
  175          << "[PASS] position range"
  176          << std::endl;
  177  
  178      std::cout
  179          << "[PASS] force range"
  180          << std::endl;
  181  
  182      std::cout
  183          << "[PASS] speed range"
  184          << std::endl;
  185  
  186      std::cout
  187          << "[PASS] damping blocked"
  188          << std::endl;
  189  
  190      std::cout
  191          << "[PASS] hardware catalog gate"
  192          << std::endl;
  193  
  194      std::cout
  195          << "[PASS] ControlGripper model"
  196          << std::endl;
  197  
  198      std::cout
  199          << "[PASS] gripper store"
  200          << std::endl;
  201  
  202      std::cout
  203          << "[PASS] gripper JSON"
  204          << std::endl;
  205  
  206      std::cout
  207          << "[PASS] Section 22"
  208          << std::endl;
  209  
  210      return 0;
  211  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/gripper_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/gripper_service.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/gripper_store.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/gripper_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/mock_gripper_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_gripper_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | booster_t2::GripperValidator validator; | Statement / continuation | Contributes booster_t2::GripperValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | booster_t2::GripperCommand valid; | Statement / continuation | Contributes booster_t2::GripperCommand valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | valid.side = | Statement / continuation | Contributes valid.side = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | booster_t2::GripperSide::RIGHT; | Statement / continuation | Contributes booster_t2::GripperSide::RIGHT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | valid.mode = | Statement / continuation | Contributes valid.mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | booster_t2::GripperMode::POSITION; | Statement / continuation | Contributes booster_t2::GripperMode::POSITION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | valid.position = 500; | Assignment / declaration | Sets or initializes state with valid.position = 500;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | valid.force = 200; | Assignment / declaration | Sets or initializes state with valid.force = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | valid.speed = 200; | Assignment / declaration | Sets or initializes state with valid.speed = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | if (!validator.valid(valid)) | Branch, loop or handler | Controls the following block with if (!validator.valid(valid)). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | &lt;&lt; "[FAIL] valid parameter set" | JSX or markup | Contributes &lt;&lt; "[FAIL] valid parameter set" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | auto bad_position = valid; | Assignment / declaration | Sets or initializes state with auto bad_position = valid;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | bad_position.position = 1001; | Assignment / declaration | Sets or initializes state with bad_position.position = 1001;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if (validator.valid(bad_position)) | Branch, loop or handler | Controls the following block with if (validator.valid(bad_position)). | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | &lt;&lt; "[FAIL] position limit" | JSX or markup | Contributes &lt;&lt; "[FAIL] position limit" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | auto bad_force = valid; | Assignment / declaration | Sets or initializes state with auto bad_force = valid;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | bad_force.force = 49; | Assignment / declaration | Sets or initializes state with bad_force.force = 49;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | if (validator.valid(bad_force)) | Branch, loop or handler | Controls the following block with if (validator.valid(bad_force)). | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | &lt;&lt; "[FAIL] force limit" | JSX or markup | Contributes &lt;&lt; "[FAIL] force limit" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | auto bad_speed = valid; | Assignment / declaration | Sets or initializes state with auto bad_speed = valid;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | bad_speed.speed = 0; | Assignment / declaration | Sets or initializes state with bad_speed.speed = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | if (validator.valid(bad_speed)) | Branch, loop or handler | Controls the following block with if (validator.valid(bad_speed)). | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; "[FAIL] speed limit" | JSX or markup | Contributes &lt;&lt; "[FAIL] speed limit" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | booster_t2::GripperRequest request; | Statement / continuation | Contributes booster_t2::GripperRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | request.command = valid; | Assignment / declaration | Sets or initializes state with request.command = valid;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | request.hand_catalog_available = true; | Assignment / declaration | Sets or initializes state with request.hand_catalog_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | request.compatible_gripper_confirmed = true; | Assignment / declaration | Sets or initializes state with request.compatible_gripper_confirmed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | request.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with request.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | request.damping_mode = false; | Assignment / declaration | Sets or initializes state with request.damping_mode = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | booster_t2::MockGripperController controller; | Statement / continuation | Contributes booster_t2::MockGripperController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | booster_t2::GripperService service; | Statement / continuation | Contributes booster_t2::GripperService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 89 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | booster_t2::GripperStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::GripperStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | !result.sent) | Statement / continuation | Contributes !result.sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | &lt;&lt; "[FAIL] mock ControlGripper" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock ControlGripper" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | auto damping = request; | Assignment / declaration | Sets or initializes state with auto damping = request;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | damping.damping_mode = true; | Assignment / declaration | Sets or initializes state with damping.damping_mode = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | const auto damping_result = | Statement / continuation | Contributes const auto damping_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 109 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | damping); | Statement / continuation | Contributes damping); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | damping_result.status != | Statement / continuation | Contributes damping_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | booster_t2::GripperStatus::DAMPING_MODE) | Statement / continuation | Contributes booster_t2::GripperStatus::DAMPING_MODE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | &lt;&lt; "[FAIL] damping block" | JSX or markup | Contributes &lt;&lt; "[FAIL] damping block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 121 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | auto missing = request; | Assignment / declaration | Sets or initializes state with auto missing = request;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | missing.compatible_gripper_confirmed = false; | Assignment / declaration | Sets or initializes state with missing.compatible_gripper_confirmed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | const auto missing_result = | Statement / continuation | Contributes const auto missing_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 128 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | missing); | Statement / continuation | Contributes missing); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 132 | missing_result.status != | Statement / continuation | Contributes missing_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | booster_t2::GripperStatus:: | Statement / continuation | Contributes booster_t2::GripperStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | HARDWARE_UNAVAILABLE) | Statement / continuation | Contributes HARDWARE_UNAVAILABLE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | &lt;&lt; "[FAIL] hardware catalog gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] hardware catalog gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | booster_t2::GripperStore store; | Statement / continuation | Contributes booster_t2::GripperStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | store.update(result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | booster_t2::GripperFormatter formatter; | Statement / continuation | Contributes booster_t2::GripperFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 156 | json.find("\\"position\\":500") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 157 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | &lt;&lt; "[FAIL] JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 164 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | &lt;&lt; "[PASS] valid scaled parameters" | JSX or markup | Contributes &lt;&lt; "[PASS] valid scaled parameters" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | &lt;&lt; "[PASS] position range" | JSX or markup | Contributes &lt;&lt; "[PASS] position range" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | &lt;&lt; "[PASS] force range" | JSX or markup | Contributes &lt;&lt; "[PASS] force range" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 180 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | &lt;&lt; "[PASS] speed range" | JSX or markup | Contributes &lt;&lt; "[PASS] speed range" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | &lt;&lt; "[PASS] damping blocked" | JSX or markup | Contributes &lt;&lt; "[PASS] damping blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 188 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | &lt;&lt; "[PASS] hardware catalog gate" | JSX or markup | Contributes &lt;&lt; "[PASS] hardware catalog gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | &lt;&lt; "[PASS] ControlGripper model" | JSX or markup | Contributes &lt;&lt; "[PASS] ControlGripper model" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | &lt;&lt; "[PASS] gripper store" | JSX or markup | Contributes &lt;&lt; "[PASS] gripper store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | &lt;&lt; "[PASS] gripper JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] gripper JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 204 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | &lt;&lt; "[PASS] Section 22" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 22" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-bcd09f2e634c86"></a>

#### 10.1144 Booster_T2/tests/test_head_control.cpp

- Package and format — · cpp · test/development. 270 lines.
- Role test head control — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control_formatter.hpp](part_075.md#f-b52c20f481ff24), [Booster_T2/include/booster_t2/head_control_service.hpp](part_075.md#f-87c40baf0d9425), [Booster_T2/include/booster_t2/head_control_store.hpp](part_075.md#f-452081a9ac0d4c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <limits>
    3  #include <string>
    4  
    5  #include "booster_t2/head_control_formatter.hpp"
    6  #include "booster_t2/head_control_service.hpp"
    7  #include "booster_t2/head_control_store.hpp"
    8  
    9  namespace {
   10  
   11  booster_t2::HeadCommandRequest
   12  BaseRequest()
   13  {
   14      booster_t2::HeadCommandRequest r;
   15  
   16      r.enable_hardware = true;
   17      r.enable_commands = true;
   18      r.explicit_execute = true;
   19  
   20      return r;
   21  }
   22  
   23  }  // namespace
   24  
   25  int main()
   26  {
   27      booster_t2::HeadControlService service;
   28  
   29      /*
   30       * Gate test.
   31       */
   32      auto blocked =
   33          BaseRequest();
   34  
   35      blocked.type =
   36          booster_t2::HeadCommandType::
   37              POSITION_WITH_TIME;
   38  
   39      blocked.pitch_rad = 0.10F;
   40      blocked.yaw_rad = 0.15F;
   41      blocked.time_millis = 1000;
   42  
   43      blocked.explicit_execute = false;
   44  
   45      const auto blocked_result =
   46          service.executeMock(blocked);
   47  
   48      if (
   49          blocked_result.status !=
   50              booster_t2::HeadCommandStatus::BLOCKED ||
   51          blocked_result.command_sent)
   52      {
   53          std::cerr
   54              << "[FAIL] head command gate"
   55              << std::endl;
   56  
   57          return 1;
   58      }
   59  
   60      /*
   61       * RotateHead.
   62       */
   63      auto position =
   64          BaseRequest();
   65  
   66      position.type =
   67          booster_t2::HeadCommandType::POSITION;
   68  
   69      position.pitch_rad = 0.10F;
   70      position.yaw_rad = -0.10F;
   71  
   72      const auto position_result =
   73          service.executeMock(position);
   74  
   75      if (
   76          position_result.status !=
   77              booster_t2::HeadCommandStatus::SUCCESS)
   78      {
   79          std::cerr
   80              << "[FAIL] RotateHead mock"
   81              << std::endl;
   82  
   83          return 1;
   84      }
   85  
   86      /*
   87       * RotateHeadWithTime.
   88       */
   89      auto timed =
   90          BaseRequest();
   91  
   92      timed.type =
   93          booster_t2::HeadCommandType::
   94              POSITION_WITH_TIME;
   95  
   96      timed.pitch_rad = 0.10F;
   97      timed.yaw_rad = 0.15F;
   98      timed.time_millis = 1000;
   99  
  100      const auto timed_result =
  101          service.executeMock(timed);
  102  
  103      if (
  104          timed_result.status !=
  105              booster_t2::HeadCommandStatus::SUCCESS)
  106      {
  107          std::cerr
  108              << "[FAIL] RotateHeadWithTime mock"
  109              << std::endl;
  110  
  111          return 1;
  112      }
  113  
  114      /*
  115       * RotateHeadWithDirection.
  116       */
  117      auto direction =
  118          BaseRequest();
  119  
  120      direction.type =
  121          booster_t2::HeadCommandType::DIRECTION;
  122  
  123      direction.pitch_direction = 1;
  124      direction.yaw_direction = -1;
  125  
  126      const auto direction_result =
  127          service.executeMock(direction);
  128  
  129      if (
  130          direction_result.status !=
  131              booster_t2::HeadCommandStatus::SUCCESS)
  132      {
  133          std::cerr
  134              << "[FAIL] RotateHeadWithDirection mock"
  135              << std::endl;
  136  
  137          return 1;
  138      }
  139  
  140      /*
  141       * Invalid direction.
  142       */
  143      auto bad_direction =
  144          direction;
  145  
  146      bad_direction.pitch_direction = 2;
  147  
  148      if (
  149          service.executeMock(bad_direction).status !=
  150          booster_t2::HeadCommandStatus::INVALID_REQUEST)
  151      {
  152          std::cerr
  153              << "[FAIL] head direction validation"
  154              << std::endl;
  155  
  156          return 1;
  157      }
  158  
  159      /*
  160       * Application test angle limit.
  161       */
  162      auto bad_angle =
  163          timed;
  164  
  165      bad_angle.pitch_rad = 9.0F;
  166  
  167      if (
  168          service.executeMock(bad_angle).status !=
  169          booster_t2::HeadCommandStatus::INVALID_REQUEST)
  170      {
  171          std::cerr
  172              << "[FAIL] head angle validation"
  173              << std::endl;
  174  
  175          return 1;
  176      }
  177  
  178      /*
  179       * Non-finite rejection.
  180       */
  181      auto nonfinite =
  182          timed;
  183  
  184      nonfinite.yaw_rad =
  185          std::numeric_limits<float>::quiet_NaN();
  186  
  187      if (
  188          service.executeMock(nonfinite).status !=
  189          booster_t2::HeadCommandStatus::INVALID_REQUEST)
  190      {
  191          std::cerr
  192              << "[FAIL] non-finite rejection"
  193              << std::endl;
  194  
  195          return 1;
  196      }
  197  
  198      /*
  199       * Invalid timing.
  200       */
  201      auto bad_time =
  202          timed;
  203  
  204      bad_time.time_millis = 0;
  205  
  206      if (
  207          service.executeMock(bad_time).status !=
  208          booster_t2::HeadCommandStatus::INVALID_REQUEST)
  209      {
  210          std::cerr
  211              << "[FAIL] head timing validation"
  212              << std::endl;
  213  
  214          return 1;
  215      }
  216  
  217      booster_t2::HeadControlStore store;
  218  
  219      store.update(timed_result);
  220  
  221      const auto snapshot =
  222          store.snapshot();
  223  
  224      if (
  225          snapshot.type !=
  226          booster_t2::HeadCommandType::
  227              POSITION_WITH_TIME)
  228      {
  229          std::cerr
  230              << "[FAIL] head store"
  231              << std::endl;
  232  
  233          return 1;
  234      }
  235  
  236      booster_t2::HeadControlFormatter formatter;
  237  
  238      const auto json =
  239          formatter.toJson(snapshot);
  240  
  241      std::cout
  242          << json
  243          << std::endl;
  244  
  245      if (
  246          json.find(
  247              "\"status\":\"SUCCESS\"") ==
  248          std::string::npos)
  249      {
  250          std::cerr
  251              << "[FAIL] head JSON"
  252              << std::endl;
  253  
  254          return 1;
  255      }
  256  
  257      std::cout << "[PASS] command gate" << std::endl;
  258      std::cout << "[PASS] RotateHead model" << std::endl;
  259      std::cout << "[PASS] RotateHeadWithTime model" << std::endl;
  260      std::cout << "[PASS] RotateHeadWithDirection model" << std::endl;
  261      std::cout << "[PASS] direction validation" << std::endl;
  262      std::cout << "[PASS] application angle validation" << std::endl;
  263      std::cout << "[PASS] non-finite rejection" << std::endl;
  264      std::cout << "[PASS] time validation" << std::endl;
  265      std::cout << "[PASS] head store" << std::endl;
  266      std::cout << "[PASS] head JSON" << std::endl;
  267      std::cout << "[PASS] Section 18" << std::endl;
  268  
  269      return 0;
  270  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/head_control_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/head_control_service.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/head_control_store.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | booster_t2::HeadCommandRequest | Statement / continuation | Contributes booster_t2::HeadCommandRequest to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | BaseRequest() | Call, signature or argument list | Uses BaseRequest in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BaseRequest |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | booster_t2::HeadCommandRequest r; | Statement / continuation | Contributes booster_t2::HeadCommandRequest r; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | r.enable_hardware = true; | Assignment / declaration | Sets or initializes state with r.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | r.enable_commands = true; | Assignment / declaration | Sets or initializes state with r.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | r.explicit_execute = true; | Assignment / declaration | Sets or initializes state with r.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | return r; | Control transfer | Executes return r; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | booster_t2::HeadControlService service; | Statement / continuation | Contributes booster_t2::HeadControlService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | * Gate test. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | auto blocked = | Statement / continuation | Contributes auto blocked = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | BaseRequest(); | Call, signature or argument list | Uses BaseRequest in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BaseRequest |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | blocked.type = | Statement / continuation | Contributes blocked.type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | booster_t2::HeadCommandType:: | Statement / continuation | Contributes booster_t2::HeadCommandType:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | POSITION_WITH_TIME; | Statement / continuation | Contributes POSITION_WITH_TIME; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | blocked.pitch_rad = 0.10F; | Assignment / declaration | Sets or initializes state with blocked.pitch_rad = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | blocked.yaw_rad = 0.15F; | Assignment / declaration | Sets or initializes state with blocked.yaw_rad = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | blocked.time_millis = 1000; | Assignment / declaration | Sets or initializes state with blocked.time_millis = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | blocked.explicit_execute = false; | Assignment / declaration | Sets or initializes state with blocked.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | const auto blocked_result = | Statement / continuation | Contributes const auto blocked_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | service.executeMock(blocked); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | blocked_result.status != | Statement / continuation | Contributes blocked_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | booster_t2::HeadCommandStatus::BLOCKED \|\| | Statement / continuation | Contributes booster_t2::HeadCommandStatus::BLOCKED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | blocked_result.command_sent) | Statement / continuation | Contributes blocked_result.command_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | &lt;&lt; "[FAIL] head command gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] head command gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * RotateHead. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | auto position = | Statement / continuation | Contributes auto position = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | BaseRequest(); | Call, signature or argument list | Uses BaseRequest in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BaseRequest |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | position.type = | Statement / continuation | Contributes position.type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | booster_t2::HeadCommandType::POSITION; | Statement / continuation | Contributes booster_t2::HeadCommandType::POSITION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | position.pitch_rad = 0.10F; | Assignment / declaration | Sets or initializes state with position.pitch_rad = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | position.yaw_rad = -0.10F; | Assignment / declaration | Sets or initializes state with position.yaw_rad = -0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | const auto position_result = | Statement / continuation | Contributes const auto position_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | service.executeMock(position); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 76 | position_result.status != | Statement / continuation | Contributes position_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | booster_t2::HeadCommandStatus::SUCCESS) | Statement / continuation | Contributes booster_t2::HeadCommandStatus::SUCCESS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; "[FAIL] RotateHead mock" | JSX or markup | Contributes &lt;&lt; "[FAIL] RotateHead mock" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | * RotateHeadWithTime. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | auto timed = | Statement / continuation | Contributes auto timed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | BaseRequest(); | Call, signature or argument list | Uses BaseRequest in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BaseRequest |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | timed.type = | Statement / continuation | Contributes timed.type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | booster_t2::HeadCommandType:: | Statement / continuation | Contributes booster_t2::HeadCommandType:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | POSITION_WITH_TIME; | Statement / continuation | Contributes POSITION_WITH_TIME; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | timed.pitch_rad = 0.10F; | Assignment / declaration | Sets or initializes state with timed.pitch_rad = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | timed.yaw_rad = 0.15F; | Assignment / declaration | Sets or initializes state with timed.yaw_rad = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | timed.time_millis = 1000; | Assignment / declaration | Sets or initializes state with timed.time_millis = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | const auto timed_result = | Statement / continuation | Contributes const auto timed_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | service.executeMock(timed); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | timed_result.status != | Statement / continuation | Contributes timed_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | booster_t2::HeadCommandStatus::SUCCESS) | Statement / continuation | Contributes booster_t2::HeadCommandStatus::SUCCESS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | &lt;&lt; "[FAIL] RotateHeadWithTime mock" | JSX or markup | Contributes &lt;&lt; "[FAIL] RotateHeadWithTime mock" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | * RotateHeadWithDirection. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | auto direction = | Statement / continuation | Contributes auto direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | BaseRequest(); | Call, signature or argument list | Uses BaseRequest in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BaseRequest |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | direction.type = | Statement / continuation | Contributes direction.type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | booster_t2::HeadCommandType::DIRECTION; | Statement / continuation | Contributes booster_t2::HeadCommandType::DIRECTION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | direction.pitch_direction = 1; | Assignment / declaration | Sets or initializes state with direction.pitch_direction = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | direction.yaw_direction = -1; | Assignment / declaration | Sets or initializes state with direction.yaw_direction = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | const auto direction_result = | Statement / continuation | Contributes const auto direction_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | service.executeMock(direction); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | direction_result.status != | Statement / continuation | Contributes direction_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | booster_t2::HeadCommandStatus::SUCCESS) | Statement / continuation | Contributes booster_t2::HeadCommandStatus::SUCCESS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | &lt;&lt; "[FAIL] RotateHeadWithDirection mock" | JSX or markup | Contributes &lt;&lt; "[FAIL] RotateHeadWithDirection mock" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 138 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | * Invalid direction. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | auto bad_direction = | Statement / continuation | Contributes auto bad_direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | direction; | Statement / continuation | Contributes direction; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | bad_direction.pitch_direction = 2; | Assignment / declaration | Sets or initializes state with bad_direction.pitch_direction = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 149 | service.executeMock(bad_direction).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 150 | booster_t2::HeadCommandStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::HeadCommandStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | &lt;&lt; "[FAIL] head direction validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] head direction validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 157 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 160 | * Application test angle limit. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | auto bad_angle = | Statement / continuation | Contributes auto bad_angle = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | timed; | Statement / continuation | Contributes timed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | bad_angle.pitch_rad = 9.0F; | Assignment / declaration | Sets or initializes state with bad_angle.pitch_rad = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 168 | service.executeMock(bad_angle).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 169 | booster_t2::HeadCommandStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::HeadCommandStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | &lt;&lt; "[FAIL] head angle validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] head angle validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 176 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | * Non-finite rejection. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 181 | auto nonfinite = | Statement / continuation | Contributes auto nonfinite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | timed; | Statement / continuation | Contributes timed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | nonfinite.yaw_rad = | Statement / continuation | Contributes nonfinite.yaw_rad = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | std::numeric_limits&lt;float&gt;::quiet_NaN(); | Call, signature or argument list | Uses float&gt;::quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt;::quiet_NaN |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 188 | service.executeMock(nonfinite).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 189 | booster_t2::HeadCommandStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::HeadCommandStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | &lt;&lt; "[FAIL] non-finite rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] non-finite rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 196 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | * Invalid timing. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 201 | auto bad_time = | Statement / continuation | Contributes auto bad_time = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | timed; | Statement / continuation | Contributes timed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | bad_time.time_millis = 0; | Assignment / declaration | Sets or initializes state with bad_time.time_millis = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 207 | service.executeMock(bad_time).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 208 | booster_t2::HeadCommandStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::HeadCommandStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | &lt;&lt; "[FAIL] head timing validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] head timing validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 215 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | booster_t2::HeadControlStore store; | Statement / continuation | Contributes booster_t2::HeadControlStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | store.update(timed_result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 225 | snapshot.type != | Statement / continuation | Contributes snapshot.type != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | booster_t2::HeadCommandType:: | Statement / continuation | Contributes booster_t2::HeadCommandType:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | POSITION_WITH_TIME) | Statement / continuation | Contributes POSITION_WITH_TIME) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | &lt;&lt; "[FAIL] head store" | JSX or markup | Contributes &lt;&lt; "[FAIL] head store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 234 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | booster_t2::HeadControlFormatter formatter; | Statement / continuation | Contributes booster_t2::HeadControlFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 243 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 246 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 247 | "\\"status\\":\\"SUCCESS\\"") == | Statement / continuation | Contributes "\\"status\\":\\"SUCCESS\\"") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | &lt;&lt; "[FAIL] head JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] head JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 255 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | std::cout &lt;&lt; "[PASS] RotateHead model" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] RotateHead model" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | std::cout &lt;&lt; "[PASS] RotateHeadWithTime model" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] RotateHeadWithTime model" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | std::cout &lt;&lt; "[PASS] RotateHeadWithDirection model" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] RotateHeadWithDirection model" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | std::cout &lt;&lt; "[PASS] direction validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] direction validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | std::cout &lt;&lt; "[PASS] application angle validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] application angle validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | std::cout &lt;&lt; "[PASS] time validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] time validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | std::cout &lt;&lt; "[PASS] head store" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] head store" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | std::cout &lt;&lt; "[PASS] head JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] head JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | std::cout &lt;&lt; "[PASS] Section 18" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 18" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 270 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-cfa60f0945fc72"></a>

#### 10.1145 Booster_T2/tests/test_health_monitor.cpp

- Package and format — · cpp · test/development. 123 lines.
- Role test health monitor — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/health_monitor.hpp](part_075.md#f-5ff034d18536ef), [Booster_T2/include/booster_t2/mock_state_source.hpp](part_076.md#f-82c21391adc352), [Booster_T2/include/booster_t2/state_store.hpp](part_076.md#f-76d7ca1632c363).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  #include "booster_t2/health_monitor.hpp"
    4  #include "booster_t2/mock_state_source.hpp"
    5  #include "booster_t2/state_store.hpp"
    6  
    7  int main()
    8  {
    9      booster_t2::StateStore store;
   10  
   11      booster_t2::MockStateSource source(store);
   12  
   13      source.publishTestState();
   14  
   15      booster_t2::HealthMonitor monitor;
   16  
   17      auto state = store.snapshot();
   18  
   19      const uint64_t fresh_now =
   20          1200000000ULL;
   21  
   22      auto fresh =
   23          monitor.evaluate(
   24              state,
   25              fresh_now);
   26  
   27      std::cout
   28          << "Fresh overall: "
   29          << booster_t2::toString(fresh.overall)
   30          << std::endl;
   31  
   32      std::cout
   33          << "Fresh IMU: "
   34          << booster_t2::toString(fresh.imu.status)
   35          << std::endl;
   36  
   37      std::cout
   38          << "Fresh battery: "
   39          << booster_t2::toString(fresh.battery.status)
   40          << std::endl;
   41  
   42      std::cout
   43          << "Fresh odometry: "
   44          << booster_t2::toString(fresh.odometry.status)
   45          << std::endl;
   46  
   47      std::cout
   48          << "Fresh joints: "
   49          << booster_t2::toString(fresh.joints.status)
   50          << std::endl;
   51  
   52      if (fresh.overall != booster_t2::HealthStatus::OK)
   53      {
   54          std::cerr
   55              << "[FAIL] fresh state should be OK"
   56              << std::endl;
   57  
   58          return 1;
   59      }
   60  
   61      const uint64_t stale_now =
   62          8000000000ULL;
   63  
   64      auto stale =
   65          monitor.evaluate(
   66              state,
   67              stale_now);
   68  
   69      std::cout
   70          << "Stale overall: "
   71          << booster_t2::toString(stale.overall)
   72          << std::endl;
   73  
   74      std::cout
   75          << "Stale IMU: "
   76          << booster_t2::toString(stale.imu.status)
   77          << std::endl;
   78  
   79      std::cout
   80          << "Stale battery: "
   81          << booster_t2::toString(stale.battery.status)
   82          << std::endl;
   83  
   84      if (stale.overall != booster_t2::HealthStatus::STALE)
   85      {
   86          std::cerr
   87              << "[FAIL] stale state not detected"
   88              << std::endl;
   89  
   90          return 1;
   91      }
   92  
   93      store.setConnected(false);
   94  
   95      state = store.snapshot();
   96  
   97      auto disconnected =
   98          monitor.evaluate(
   99              state,
  100              stale_now);
  101  
  102      std::cout
  103          << "Disconnected overall: "
  104          << booster_t2::toString(disconnected.overall)
  105          << std::endl;
  106  
  107      if (
  108          disconnected.overall !=
  109          booster_t2::HealthStatus::DISCONNECTED)
  110      {
  111          std::cerr
  112              << "[FAIL] disconnect not detected"
  113              << std::endl;
  114  
  115          return 1;
  116      }
  117  
  118      std::cout
  119          << "[PASS] Section 05-05 health monitor"
  120          << std::endl;
  121  
  122      return 0;
  123  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/health_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/health_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/mock_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | booster_t2::StateStore store; | Statement / continuation | Contributes booster_t2::StateStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | booster_t2::MockStateSource source(store); | Call, signature or argument list | Uses source in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | source.publishTestState(); | Call, signature or argument list | Uses source.publishTestState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source.publishTestState |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | booster_t2::HealthMonitor monitor; | Statement / continuation | Contributes booster_t2::HealthMonitor monitor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | auto state = store.snapshot(); | Assignment / declaration | Sets or initializes state with auto state = store.snapshot();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const uint64_t fresh_now = | Statement / continuation | Contributes const uint64_t fresh_now = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | 1200000000ULL; | Statement / continuation | Contributes 1200000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | auto fresh = | Statement / continuation | Contributes auto fresh = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 24 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | fresh_now); | Statement / continuation | Contributes fresh_now); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | &lt;&lt; "Fresh overall: " | JSX or markup | Contributes &lt;&lt; "Fresh overall: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; booster_t2::toString(fresh.overall) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 30 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "Fresh IMU: " | JSX or markup | Contributes &lt;&lt; "Fresh IMU: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; booster_t2::toString(fresh.imu.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 35 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | &lt;&lt; "Fresh battery: " | JSX or markup | Contributes &lt;&lt; "Fresh battery: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; booster_t2::toString(fresh.battery.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 40 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | &lt;&lt; "Fresh odometry: " | JSX or markup | Contributes &lt;&lt; "Fresh odometry: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; booster_t2::toString(fresh.odometry.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 45 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | &lt;&lt; "Fresh joints: " | JSX or markup | Contributes &lt;&lt; "Fresh joints: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; booster_t2::toString(fresh.joints.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 50 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | if (fresh.overall != booster_t2::HealthStatus::OK) | Branch, loop or handler | Controls the following block with if (fresh.overall != booster_t2::HealthStatus::OK). | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;&lt; "[FAIL] fresh state should be OK" | JSX or markup | Contributes &lt;&lt; "[FAIL] fresh state should be OK" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | const uint64_t stale_now = | Statement / continuation | Contributes const uint64_t stale_now = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | 8000000000ULL; | Statement / continuation | Contributes 8000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | auto stale = | Statement / continuation | Contributes auto stale = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 66 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | stale_now); | Statement / continuation | Contributes stale_now); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | &lt;&lt; "Stale overall: " | JSX or markup | Contributes &lt;&lt; "Stale overall: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;&lt; booster_t2::toString(stale.overall) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 72 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | &lt;&lt; "Stale IMU: " | JSX or markup | Contributes &lt;&lt; "Stale IMU: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | &lt;&lt; booster_t2::toString(stale.imu.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 77 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; "Stale battery: " | JSX or markup | Contributes &lt;&lt; "Stale battery: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; booster_t2::toString(stale.battery.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 82 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | if (stale.overall != booster_t2::HealthStatus::STALE) | Branch, loop or handler | Controls the following block with if (stale.overall != booster_t2::HealthStatus::STALE). | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | &lt;&lt; "[FAIL] stale state not detected" | JSX or markup | Contributes &lt;&lt; "[FAIL] stale state not detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | store.setConnected(false); | Call, signature or argument list | Uses store.setConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.setConnected |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | state = store.snapshot(); | Assignment / declaration | Sets or initializes state with state = store.snapshot();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | auto disconnected = | Statement / continuation | Contributes auto disconnected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 99 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | stale_now); | Statement / continuation | Contributes stale_now); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | &lt;&lt; "Disconnected overall: " | JSX or markup | Contributes &lt;&lt; "Disconnected overall: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; booster_t2::toString(disconnected.overall) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 105 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 108 | disconnected.overall != | Statement / continuation | Contributes disconnected.overall != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | booster_t2::HealthStatus::DISCONNECTED) | Statement / continuation | Contributes booster_t2::HealthStatus::DISCONNECTED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | &lt;&lt; "[FAIL] disconnect not detected" | JSX or markup | Contributes &lt;&lt; "[FAIL] disconnect not detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | &lt;&lt; "[PASS] Section 05-05 health monitor" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 05-05 health monitor" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2fad4619f45593"></a>

#### 10.1146 Booster_T2/tests/test_imu.cpp

- Package and format — · cpp · test/development. 209 lines.
- Role test imu — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/imu_formatter.hpp](part_075.md#f-5bc658e010c99a), [Booster_T2/include/booster_t2/imu_monitor.hpp](part_075.md#f-1c4a1bb03e568b), [Booster_T2/include/booster_t2/imu_service.hpp](part_075.md#f-70a85e39a78feb), [Booster_T2/include/booster_t2/imu_store.hpp](part_075.md#f-4caca75f88f75c), [Booster_T2/include/booster_t2/imu_validator.hpp](part_075.md#f-efae96ae2fe425).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cmath>
    2  #include <iostream>
    3  #include <limits>
    4  #include <string>
    5  
    6  #include "booster_t2/imu_formatter.hpp"
    7  #include "booster_t2/imu_monitor.hpp"
    8  #include "booster_t2/imu_service.hpp"
    9  #include "booster_t2/imu_store.hpp"
   10  #include "booster_t2/imu_validator.hpp"
   11  
   12  int main()
   13  {
   14      booster_t2::ImuService service;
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
   25              << "[FAIL] mock IMU"
   26              << std::endl;
   27  
   28          return 1;
   29      }
   30  
   31      booster_t2::ImuStore store;
   32  
   33      store.update(sample);
   34  
   35      auto snapshot =
   36          store.snapshot();
   37  
   38      if (
   39          snapshot.sequence != 1)
   40      {
   41          std::cerr
   42              << "[FAIL] IMU store"
   43              << std::endl;
   44  
   45          return 1;
   46      }
   47  
   48      booster_t2::ImuMonitor monitor(
   49          1000000000ULL);
   50  
   51      const auto fresh =
   52          monitor.evaluate(
   53              snapshot,
   54              1200000000ULL);
   55  
   56      if (
   57          fresh.health !=
   58          booster_t2::ImuHealth::OK)
   59      {
   60          std::cerr
   61              << "[FAIL] fresh IMU"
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
   74          booster_t2::ImuHealth::STALE)
   75      {
   76          std::cerr
   77              << "[FAIL] stale IMU"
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
   96          booster_t2::ImuHealth::DISCONNECTED)
   97      {
   98          std::cerr
   99              << "[FAIL] disconnected IMU"
  100              << std::endl;
  101  
  102          return 1;
  103      }
  104  
  105      booster_t2::ImuValidator validator;
  106  
  107      const auto validation =
  108          validator.validate(snapshot);
  109  
  110      std::cout
  111          << "gyro_norm="
  112          << validation.gyro_norm
  113          << std::endl;
  114  
  115      std::cout
  116          << "acceleration_norm="
  117          << validation.acceleration_norm
  118          << std::endl;
  119  
  120      if (!validation.overall_valid)
  121      {
  122          std::cerr
  123              << "[FAIL] IMU validation"
  124              << std::endl;
  125  
  126          return 1;
  127      }
  128  
  129      auto invalid_sample =
  130          snapshot;
  131  
  132      invalid_sample.gyro[0] =
  133          std::numeric_limits<double>::quiet_NaN();
  134  
  135      const auto invalid_validation =
  136          validator.validate(
  137              invalid_sample);
  138  
  139      if (invalid_validation.overall_valid)
  140      {
  141          std::cerr
  142              << "[FAIL] NaN IMU rejection"
  143              << std::endl;
  144  
  145          return 1;
  146      }
  147  
  148      booster_t2::ImuFormatter formatter;
  149  
  150      const auto json =
  151          formatter.toJson(
  152              snapshot,
  153              fresh,
  154              validation);
  155  
  156      std::cout
  157          << json
  158          << std::endl;
  159  
  160      if (
  161          json.find(
  162              "\"validation_pass\":true")
  163          == std::string::npos)
  164      {
  165          std::cerr
  166              << "[FAIL] IMU JSON"
  167              << std::endl;
  168  
  169          return 1;
  170      }
  171  
  172      std::cout
  173          << "[PASS] mock IMU"
  174          << std::endl;
  175  
  176      std::cout
  177          << "[PASS] IMU store"
  178          << std::endl;
  179  
  180      std::cout
  181          << "[PASS] IMU freshness"
  182          << std::endl;
  183  
  184      std::cout
  185          << "[PASS] IMU stale detection"
  186          << std::endl;
  187  
  188      std::cout
  189          << "[PASS] IMU disconnected detection"
  190          << std::endl;
  191  
  192      std::cout
  193          << "[PASS] IMU plausibility validation"
  194          << std::endl;
  195  
  196      std::cout
  197          << "[PASS] non-finite IMU rejection"
  198          << std::endl;
  199  
  200      std::cout
  201          << "[PASS] IMU JSON"
  202          << std::endl;
  203  
  204      std::cout
  205          << "[PASS] Section 09"
  206          << std::endl;
  207  
  208      return 0;
  209  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/imu_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/imu_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/imu_service.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/imu_store.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "booster_t2/imu_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | booster_t2::ImuService service; | Statement / continuation | Contributes booster_t2::ImuService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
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
| 25 | &lt;&lt; "[FAIL] mock IMU" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock IMU" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | booster_t2::ImuStore store; | Statement / continuation | Contributes booster_t2::ImuStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | store.update(sample); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | auto snapshot = | Statement / continuation | Contributes auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | snapshot.sequence != 1) | Statement / continuation | Contributes snapshot.sequence != 1) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;&lt; "[FAIL] IMU store" | JSX or markup | Contributes &lt;&lt; "[FAIL] IMU store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | booster_t2::ImuMonitor monitor( | Call, signature or argument list | Uses monitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor |
| 49 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | const auto fresh = | Statement / continuation | Contributes const auto fresh = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 53 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | fresh.health != | Statement / continuation | Contributes fresh.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | booster_t2::ImuHealth::OK) | Statement / continuation | Contributes booster_t2::ImuHealth::OK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; "[FAIL] fresh IMU" | JSX or markup | Contributes &lt;&lt; "[FAIL] fresh IMU" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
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
| 74 | booster_t2::ImuHealth::STALE) | Statement / continuation | Contributes booster_t2::ImuHealth::STALE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "[FAIL] stale IMU" | JSX or markup | Contributes &lt;&lt; "[FAIL] stale IMU" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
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
| 96 | booster_t2::ImuHealth::DISCONNECTED) | Statement / continuation | Contributes booster_t2::ImuHealth::DISCONNECTED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; "[FAIL] disconnected IMU" | JSX or markup | Contributes &lt;&lt; "[FAIL] disconnected IMU" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | booster_t2::ImuValidator validator; | Statement / continuation | Contributes booster_t2::ImuValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | validator.validate(snapshot); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "gyro_norm=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "gyro_norm=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | &lt;&lt; validation.gyro_norm | JSX or markup | Contributes &lt;&lt; validation.gyro_norm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | &lt;&lt; "acceleration_norm=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "acceleration_norm=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 117 | &lt;&lt; validation.acceleration_norm | JSX or markup | Contributes &lt;&lt; validation.acceleration_norm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | &lt;&lt; "[FAIL] IMU validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] IMU validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | auto invalid_sample = | Statement / continuation | Contributes auto invalid_sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | invalid_sample.gyro[0] = | Statement / continuation | Contributes invalid_sample.gyro[0] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | std::numeric_limits&lt;double&gt;::quiet_NaN(); | Call, signature or argument list | Uses double&gt;::quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt;::quiet_NaN |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | const auto invalid_validation = | Statement / continuation | Contributes const auto invalid_validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | validator.validate( | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 137 | invalid_sample); | Statement / continuation | Contributes invalid_sample); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | if (invalid_validation.overall_valid) | Branch, loop or handler | Controls the following block with if (invalid_validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 140 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | &lt;&lt; "[FAIL] NaN IMU rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] NaN IMU rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | booster_t2::ImuFormatter formatter; | Statement / continuation | Contributes booster_t2::ImuFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 152 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | fresh, | Statement / continuation | Contributes fresh, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | validation); | Statement / continuation | Contributes validation); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 161 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 162 | "\\"validation_pass\\":true") | Statement / continuation | Contributes "\\"validation_pass\\":true") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | &lt;&lt; "[FAIL] IMU JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] IMU JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | &lt;&lt; "[PASS] mock IMU" | JSX or markup | Contributes &lt;&lt; "[PASS] mock IMU" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 174 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | &lt;&lt; "[PASS] IMU store" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | &lt;&lt; "[PASS] IMU freshness" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU freshness" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | &lt;&lt; "[PASS] IMU stale detection" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU stale detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | &lt;&lt; "[PASS] IMU disconnected detection" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU disconnected detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | &lt;&lt; "[PASS] IMU plausibility validation" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU plausibility validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | &lt;&lt; "[PASS] non-finite IMU rejection" | JSX or markup | Contributes &lt;&lt; "[PASS] non-finite IMU rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | &lt;&lt; "[PASS] IMU JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | &lt;&lt; "[PASS] Section 09" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 09" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 209 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f8d574c11537ed"></a>

#### 10.1147 Booster_T2/tests/test_keyboard_teleop.cpp

- Package and format — · cpp · test/development. 360 lines.
- Role test keyboard teleop — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/keyboard_teleop_evaluator.hpp](part_075.md#f-3d7638e3965126), [Booster_T2/include/booster_t2/keyboard_teleop_formatter.hpp](part_075.md#f-b450c234b6580c), [Booster_T2/include/booster_t2/keyboard_teleop_mapper.hpp](part_075.md#f-a66c543dcdb0e4).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cmath>
    2  #include <iostream>
    3  #include <string>
    4  
    5  #include <booster/robot/common/robot_shared.hpp>
    6  
    7  #include "booster_t2/keyboard_teleop_evaluator.hpp"
    8  #include "booster_t2/keyboard_teleop_formatter.hpp"
    9  #include "booster_t2/keyboard_teleop_mapper.hpp"
   10  
   11  namespace {
   12  
   13  bool Near(
   14      float a,
   15      float b)
   16  {
   17      return
   18          std::fabs(a - b) <
   19          0.0001F;
   20  }
   21  
   22  }  // namespace
   23  
   24  int main()
   25  {
   26      using namespace booster_t2;
   27  
   28      KeyboardTeleopMapper mapper;
   29  
   30      /*
   31       * Existing Section 16/17 validated development values.
   32       */
   33      const auto w =
   34          mapper.map('w');
   35  
   36      if (
   37          w.action !=
   38              KeyboardTeleopAction::MOVE ||
   39          !Near(w.command.vx_mps, 0.08F) ||
   40          !Near(w.command.vy_mps, 0.0F) ||
   41          !Near(w.command.vyaw_rad_s, 0.0F) ||
   42          w.command.duration_ms != 1000)
   43      {
   44          std::cerr
   45              << "[FAIL] W forward mapping"
   46              << std::endl;
   47  
   48          return 1;
   49      }
   50  
   51      const auto s =
   52          mapper.map('s');
   53  
   54      if (
   55          !Near(s.command.vx_mps, -0.08F))
   56      {
   57          std::cerr
   58              << "[FAIL] S backward mapping"
   59              << std::endl;
   60  
   61          return 1;
   62      }
   63  
   64      const auto a =
   65          mapper.map('a');
   66  
   67      if (
   68          !Near(a.command.vy_mps, 0.06F))
   69      {
   70          std::cerr
   71              << "[FAIL] A left mapping"
   72              << std::endl;
   73  
   74          return 1;
   75      }
   76  
   77      const auto d =
   78          mapper.map('d');
   79  
   80      if (
   81          !Near(d.command.vy_mps, -0.06F))
   82      {
   83          std::cerr
   84              << "[FAIL] D right mapping"
   85              << std::endl;
   86  
   87          return 1;
   88      }
   89  
   90      const auto q =
   91          mapper.map('q');
   92  
   93      if (
   94          !Near(q.command.vyaw_rad_s, 0.15F))
   95      {
   96          std::cerr
   97              << "[FAIL] Q positive yaw mapping"
   98              << std::endl;
   99  
  100          return 1;
  101      }
  102  
  103      const auto e =
  104          mapper.map('e');
  105  
  106      if (
  107          !Near(e.command.vyaw_rad_s, -0.15F))
  108      {
  109          std::cerr
  110              << "[FAIL] E negative yaw mapping"
  111              << std::endl;
  112  
  113          return 1;
  114      }
  115  
  116      /*
  117       * Uppercase should map identically.
  118       */
  119      const auto W =
  120          mapper.map('W');
  121  
  122      if (
  123          !Near(W.command.vx_mps, 0.08F))
  124      {
  125          std::cerr
  126              << "[FAIL] uppercase mapping"
  127              << std::endl;
  128  
  129          return 1;
  130      }
  131  
  132      /*
  133       * Stop.
  134       */
  135      const auto stop =
  136          mapper.map(' ');
  137  
  138      if (
  139          stop.action !=
  140              KeyboardTeleopAction::STOP ||
  141          !stop.stop_requested ||
  142          stop.command.vx_mps != 0.0F ||
  143          stop.command.vy_mps != 0.0F ||
  144          stop.command.vyaw_rad_s != 0.0F)
  145      {
  146          std::cerr
  147              << "[FAIL] SPACE stop mapping"
  148              << std::endl;
  149  
  150          return 1;
  151      }
  152  
  153      /*
  154       * Quit must also require stop.
  155       */
  156      const auto quit =
  157          mapper.map(27);
  158  
  159      if (
  160          quit.action !=
  161              KeyboardTeleopAction::QUIT ||
  162          !quit.stop_requested ||
  163          !quit.quit_requested)
  164      {
  165          std::cerr
  166              << "[FAIL] ESC quit mapping"
  167              << std::endl;
  168  
  169          return 1;
  170      }
  171  
  172      /*
  173       * Unmapped key.
  174       */
  175      const auto invalid =
  176          mapper.map('z');
  177  
  178      if (
  179          invalid.action !=
  180              KeyboardTeleopAction::INVALID)
  181      {
  182          std::cerr
  183              << "[FAIL] invalid key handling"
  184              << std::endl;
  185  
  186          return 1;
  187      }
  188  
  189      /*
  190       * Fully authorized Section 17 context.
  191       */
  192      LocomotionSupervisorContext context;
  193  
  194      context.enable_hardware = true;
  195      context.enable_commands = true;
  196      context.explicit_execute = true;
  197      context.operator_deadman = true;
  198      context.service_available = true;
  199      context.state_fresh = true;
  200      context.mode_query_valid = true;
  201  
  202      context.current_mode =
  203          static_cast<int>(
  204              booster::robot::RobotMode::kWalking);
  205  
  206      KeyboardTeleopEvaluator evaluator;
  207  
  208      auto decision =
  209          evaluator.evaluate(
  210              w,
  211              context);
  212  
  213      if (
  214          !decision.supervisor_evaluated ||
  215          !decision.motion_authorized ||
  216          decision.stop_required)
  217      {
  218          std::cerr
  219              << "[FAIL] supervisor authorized key"
  220              << std::endl;
  221  
  222          return 1;
  223      }
  224  
  225      /*
  226       * Deadman release must block motion and request stop.
  227       */
  228      auto blocked_context =
  229          context;
  230  
  231      blocked_context.operator_deadman =
  232          false;
  233  
  234      decision =
  235          evaluator.evaluate(
  236              w,
  237              blocked_context);
  238  
  239      if (
  240          decision.motion_authorized ||
  241          !decision.stop_required)
  242      {
  243          std::cerr
  244              << "[FAIL] deadman block"
  245              << std::endl;
  246  
  247          return 1;
  248      }
  249  
  250      /*
  251       * SPACE should request stop even without motion authorization.
  252       */
  253      decision =
  254          evaluator.evaluate(
  255              stop,
  256              blocked_context);
  257  
  258      if (
  259          decision.supervisor_evaluated ||
  260          !decision.stop_required)
  261      {
  262          std::cerr
  263              << "[FAIL] stop bypass semantics"
  264              << std::endl;
  265  
  266          return 1;
  267      }
  268  
  269      /*
  270       * ESC also guarantees stop intent.
  271       */
  272      decision =
  273          evaluator.evaluate(
  274              quit,
  275              blocked_context);
  276  
  277      if (
  278          !decision.stop_required ||
  279          !decision.quit_requested)
  280      {
  281          std::cerr
  282              << "[FAIL] quit stop semantics"
  283              << std::endl;
  284  
  285          return 1;
  286      }
  287  
  288      KeyboardTeleopFormatter formatter;
  289  
  290      const auto authorized =
  291          evaluator.evaluate(
  292              w,
  293              context);
  294  
  295      const auto json =
  296          formatter.toJson(
  297              authorized);
  298  
  299      if (
  300          json.find(
  301              "\"motion_authorized\":true") ==
  302              std::string::npos)
  303      {
  304          std::cerr
  305              << "[FAIL] keyboard JSON"
  306              << std::endl;
  307  
  308          return 1;
  309      }
  310  
  311      std::cout
  312          << json
  313          << std::endl;
  314  
  315      std::cout
  316          << "[PASS] W/S forward backward mapping"
  317          << std::endl;
  318  
  319      std::cout
  320          << "[PASS] A/D lateral mapping"
  321          << std::endl;
  322  
  323      std::cout
  324          << "[PASS] Q/E yaw mapping"
  325          << std::endl;
  326  
  327      std::cout
  328          << "[PASS] uppercase mapping"
  329          << std::endl;
  330  
  331      std::cout
  332          << "[PASS] SPACE zero-stop mapping"
  333          << std::endl;
  334  
  335      std::cout
  336          << "[PASS] ESC quit-stop mapping"
  337          << std::endl;
  338  
  339      std::cout
  340          << "[PASS] invalid key ignored"
  341          << std::endl;
  342  
  343      std::cout
  344          << "[PASS] Section 17 supervisor integration"
  345          << std::endl;
  346  
  347      std::cout
  348          << "[PASS] deadman rejection resolves to stop"
  349          << std::endl;
  350  
  351      std::cout
  352          << "[PASS] keyboard teleop JSON"
  353          << std::endl;
  354  
  355      std::cout
  356          << "[PASS] Section 28"
  357          << std::endl;
  358  
  359      return 0;
  360  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;booster/robot/common/robot_shared.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/robot_shared.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include "booster_t2/keyboard_teleop_evaluator.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_evaluator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/keyboard_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/keyboard_teleop_mapper.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_mapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | bool Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 14 | float a, | Statement / continuation | Contributes float a, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | float b) | Statement / continuation | Contributes float b) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | std::fabs(a - b) &lt; | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 19 | 0.0001F; | Statement / continuation | Contributes 0.0001F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | KeyboardTeleopMapper mapper; | Statement / continuation | Contributes KeyboardTeleopMapper mapper; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * Existing Section 16/17 validated development values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | const auto w = | Statement / continuation | Contributes const auto w = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | mapper.map('w'); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | w.action != | Statement / continuation | Contributes w.action != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | KeyboardTeleopAction::MOVE \|\| | Statement / continuation | Contributes KeyboardTeleopAction::MOVE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | !Near(w.command.vx_mps, 0.08F) \|\| | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 40 | !Near(w.command.vy_mps, 0.0F) \|\| | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 41 | !Near(w.command.vyaw_rad_s, 0.0F) \|\| | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 42 | w.command.duration_ms != 1000) | Statement / continuation | Contributes w.command.duration_ms != 1000) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; "[FAIL] W forward mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] W forward mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | const auto s = | Statement / continuation | Contributes const auto s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | mapper.map('s'); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | !Near(s.command.vx_mps, -0.08F)) | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; "[FAIL] S backward mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] S backward mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | const auto a = | Statement / continuation | Contributes const auto a = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | mapper.map('a'); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | !Near(a.command.vy_mps, 0.06F)) | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;&lt; "[FAIL] A left mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] A left mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | const auto d = | Statement / continuation | Contributes const auto d = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | mapper.map('d'); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | !Near(d.command.vy_mps, -0.06F)) | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | &lt;&lt; "[FAIL] D right mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] D right mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | const auto q = | Statement / continuation | Contributes const auto q = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | mapper.map('q'); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 94 | !Near(q.command.vyaw_rad_s, 0.15F)) | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | &lt;&lt; "[FAIL] Q positive yaw mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] Q positive yaw mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | const auto e = | Statement / continuation | Contributes const auto e = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | mapper.map('e'); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | !Near(e.command.vyaw_rad_s, -0.15F)) | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 108 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | &lt;&lt; "[FAIL] E negative yaw mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] E negative yaw mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 114 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | * Uppercase should map identically. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | const auto W = | Statement / continuation | Contributes const auto W = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | mapper.map('W'); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 123 | !Near(W.command.vx_mps, 0.08F)) | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 124 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | &lt;&lt; "[FAIL] uppercase mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] uppercase mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | * Stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | const auto stop = | Statement / continuation | Contributes const auto stop = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | mapper.map(' '); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 139 | stop.action != | Statement / continuation | Contributes stop.action != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | KeyboardTeleopAction::STOP \|\| | Statement / continuation | Contributes KeyboardTeleopAction::STOP \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | !stop.stop_requested \|\| | Statement / continuation | Contributes !stop.stop_requested \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | stop.command.vx_mps != 0.0F \|\| | Statement / continuation | Contributes stop.command.vx_mps != 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | stop.command.vy_mps != 0.0F \|\| | Statement / continuation | Contributes stop.command.vy_mps != 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | stop.command.vyaw_rad_s != 0.0F) | Statement / continuation | Contributes stop.command.vyaw_rad_s != 0.0F) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | &lt;&lt; "[FAIL] SPACE stop mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] SPACE stop mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | * Quit must also require stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | const auto quit = | Statement / continuation | Contributes const auto quit = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | mapper.map(27); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 160 | quit.action != | Statement / continuation | Contributes quit.action != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | KeyboardTeleopAction::QUIT \|\| | Statement / continuation | Contributes KeyboardTeleopAction::QUIT \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | !quit.stop_requested \|\| | Statement / continuation | Contributes !quit.stop_requested \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | !quit.quit_requested) | Statement / continuation | Contributes !quit.quit_requested) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | &lt;&lt; "[FAIL] ESC quit mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] ESC quit mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | * Unmapped key. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | const auto invalid = | Statement / continuation | Contributes const auto invalid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | mapper.map('z'); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 179 | invalid.action != | Statement / continuation | Contributes invalid.action != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | KeyboardTeleopAction::INVALID) | Statement / continuation | Contributes KeyboardTeleopAction::INVALID) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | &lt;&lt; "[FAIL] invalid key handling" | JSX or markup | Contributes &lt;&lt; "[FAIL] invalid key handling" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 187 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 190 | * Fully authorized Section 17 context. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | LocomotionSupervisorContext context; | Statement / continuation | Contributes LocomotionSupervisorContext context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | context.enable_hardware = true; | Assignment / declaration | Sets or initializes state with context.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 195 | context.enable_commands = true; | Assignment / declaration | Sets or initializes state with context.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 196 | context.explicit_execute = true; | Assignment / declaration | Sets or initializes state with context.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 197 | context.operator_deadman = true; | Assignment / declaration | Sets or initializes state with context.operator_deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 198 | context.service_available = true; | Assignment / declaration | Sets or initializes state with context.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 199 | context.state_fresh = true; | Assignment / declaration | Sets or initializes state with context.state_fresh = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 200 | context.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with context.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | context.current_mode = | Statement / continuation | Contributes context.current_mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 204 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | KeyboardTeleopEvaluator evaluator; | Statement / continuation | Contributes KeyboardTeleopEvaluator evaluator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | auto decision = | Statement / continuation | Contributes auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 210 | w, | Statement / continuation | Contributes w, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 214 | !decision.supervisor_evaluated \|\| | Statement / continuation | Contributes !decision.supervisor_evaluated \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | !decision.motion_authorized \|\| | Statement / continuation | Contributes !decision.motion_authorized \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | decision.stop_required) | Statement / continuation | Contributes decision.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | &lt;&lt; "[FAIL] supervisor authorized key" | JSX or markup | Contributes &lt;&lt; "[FAIL] supervisor authorized key" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 223 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 226 | * Deadman release must block motion and request stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 228 | auto blocked_context = | Statement / continuation | Contributes auto blocked_context = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | context; | Statement / continuation | Contributes context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | blocked_context.operator_deadman = | Statement / continuation | Contributes blocked_context.operator_deadman = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 236 | w, | Statement / continuation | Contributes w, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | blocked_context); | Statement / continuation | Contributes blocked_context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 240 | decision.motion_authorized \|\| | Statement / continuation | Contributes decision.motion_authorized \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | !decision.stop_required) | Statement / continuation | Contributes !decision.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | &lt;&lt; "[FAIL] deadman block" | JSX or markup | Contributes &lt;&lt; "[FAIL] deadman block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 248 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | * SPACE should request stop even without motion authorization. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 255 | stop, | Statement / continuation | Contributes stop, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | blocked_context); | Statement / continuation | Contributes blocked_context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 259 | decision.supervisor_evaluated \|\| | Statement / continuation | Contributes decision.supervisor_evaluated \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | !decision.stop_required) | Statement / continuation | Contributes !decision.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | &lt;&lt; "[FAIL] stop bypass semantics" | JSX or markup | Contributes &lt;&lt; "[FAIL] stop bypass semantics" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 264 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 267 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 | * ESC also guarantees stop intent. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 271 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 274 | quit, | Statement / continuation | Contributes quit, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | blocked_context); | Statement / continuation | Contributes blocked_context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 278 | !decision.stop_required \|\| | Statement / continuation | Contributes !decision.stop_required \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | !decision.quit_requested) | Statement / continuation | Contributes !decision.quit_requested) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | &lt;&lt; "[FAIL] quit stop semantics" | JSX or markup | Contributes &lt;&lt; "[FAIL] quit stop semantics" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 283 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 286 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | KeyboardTeleopFormatter formatter; | Statement / continuation | Contributes KeyboardTeleopFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | const auto authorized = | Statement / continuation | Contributes const auto authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 292 | w, | Statement / continuation | Contributes w, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 297 | authorized); | Statement / continuation | Contributes authorized); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 300 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 301 | "\\"motion_authorized\\":true") == | Statement / continuation | Contributes "\\"motion_authorized\\":true") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | &lt;&lt; "[FAIL] keyboard JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] keyboard JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 306 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 309 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 313 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | &lt;&lt; "[PASS] W/S forward backward mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] W/S forward backward mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 317 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | &lt;&lt; "[PASS] A/D lateral mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] A/D lateral mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 321 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | &lt;&lt; "[PASS] Q/E yaw mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] Q/E yaw mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 325 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | &lt;&lt; "[PASS] uppercase mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] uppercase mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 329 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | &lt;&lt; "[PASS] SPACE zero-stop mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] SPACE zero-stop mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 333 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | &lt;&lt; "[PASS] ESC quit-stop mapping" | JSX or markup | Contributes &lt;&lt; "[PASS] ESC quit-stop mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 337 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 339 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | &lt;&lt; "[PASS] invalid key ignored" | JSX or markup | Contributes &lt;&lt; "[PASS] invalid key ignored" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 341 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | &lt;&lt; "[PASS] Section 17 supervisor integration" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 17 supervisor integration" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 345 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | &lt;&lt; "[PASS] deadman rejection resolves to stop" | JSX or markup | Contributes &lt;&lt; "[PASS] deadman rejection resolves to stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 349 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | &lt;&lt; "[PASS] keyboard teleop JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] keyboard teleop JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 353 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 356 | &lt;&lt; "[PASS] Section 28" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 28" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 357 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 358 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 359 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 360 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-ff91178ad01cd8"></a>

#### 10.1148 Booster_T2/tests/test_lateral_motion.cpp

- Package and format — · cpp · test/development. 170 lines.
- Role test lateral motion — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_formatter.hpp](part_075.md#f-dc9101169615fb), [Booster_T2/include/booster_t2/lateral_motion_service.hpp](part_075.md#f-9c4bf6a7f34ffb), [Booster_T2/include/booster_t2/lateral_motion_store.hpp](part_075.md#f-454ad640adb7aa).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/lateral_motion_formatter.hpp"
    5  #include "booster_t2/lateral_motion_service.hpp"
    6  #include "booster_t2/lateral_motion_store.hpp"
    7  
    8  int main()
    9  {
   10      booster_t2::LateralMotionService service;
   11  
   12      booster_t2::LateralMotionRequest blocked;
   13  
   14      blocked.direction =
   15          booster_t2::LateralDirection::LEFT;
   16  
   17      blocked.speed_mps = 0.10F;
   18      blocked.duration_ms = 1000;
   19  
   20      blocked.enable_hardware = false;
   21      blocked.enable_commands = false;
   22      blocked.explicit_execute = false;
   23  
   24      auto blocked_result =
   25          service.executeMock(blocked);
   26  
   27      if (
   28          blocked_result.status !=
   29              booster_t2::LateralMotionStatus::BLOCKED ||
   30          blocked_result.command_sent)
   31      {
   32          std::cerr
   33              << "[FAIL] command gate"
   34              << std::endl;
   35  
   36          return 1;
   37      }
   38  
   39      booster_t2::LateralMotionRequest left;
   40  
   41      left.direction =
   42          booster_t2::LateralDirection::LEFT;
   43  
   44      left.speed_mps = 0.10F;
   45      left.duration_ms = 1000;
   46  
   47      left.enable_hardware = true;
   48      left.enable_commands = true;
   49      left.explicit_execute = true;
   50  
   51      auto left_result =
   52          service.executeMock(left);
   53  
   54      if (
   55          left_result.status !=
   56              booster_t2::LateralMotionStatus::SUCCESS ||
   57          left_result.commanded_vy_mps <= 0.0F ||
   58          !left_result.stop_sent)
   59      {
   60          std::cerr
   61              << "[FAIL] left command"
   62              << std::endl;
   63  
   64          return 1;
   65      }
   66  
   67      auto right = left;
   68  
   69      right.direction =
   70          booster_t2::LateralDirection::RIGHT;
   71  
   72      auto right_result =
   73          service.executeMock(right);
   74  
   75      if (
   76          right_result.status !=
   77              booster_t2::LateralMotionStatus::SUCCESS ||
   78          right_result.commanded_vy_mps >= 0.0F ||
   79          !right_result.stop_sent)
   80      {
   81          std::cerr
   82              << "[FAIL] right command"
   83              << std::endl;
   84  
   85          return 1;
   86      }
   87  
   88      auto excessive =
   89          left;
   90  
   91      excessive.speed_mps = 9.0F;
   92  
   93      if (
   94          service.executeMock(excessive).status !=
   95          booster_t2::LateralMotionStatus::INVALID_REQUEST)
   96      {
   97          std::cerr
   98              << "[FAIL] excessive speed rejection"
   99              << std::endl;
  100  
  101          return 1;
  102      }
  103  
  104      auto zero_duration =
  105          left;
  106  
  107      zero_duration.duration_ms = 0;
  108  
  109      if (
  110          service.executeMock(zero_duration).status !=
  111          booster_t2::LateralMotionStatus::INVALID_REQUEST)
  112      {
  113          std::cerr
  114              << "[FAIL] zero duration rejection"
  115              << std::endl;
  116  
  117          return 1;
  118      }
  119  
  120      booster_t2::LateralMotionStore store;
  121  
  122      store.update(right_result);
  123  
  124      const auto snapshot =
  125          store.snapshot();
  126  
  127      if (
  128          snapshot.direction !=
  129          booster_t2::LateralDirection::RIGHT)
  130      {
  131          std::cerr
  132              << "[FAIL] lateral store"
  133              << std::endl;
  134  
  135          return 1;
  136      }
  137  
  138      booster_t2::LateralMotionFormatter formatter;
  139  
  140      const auto json =
  141          formatter.toJson(snapshot);
  142  
  143      std::cout
  144          << json
  145          << std::endl;
  146  
  147      if (
  148          json.find(
  149              "\"status\":\"SUCCESS\"")
  150          == std::string::npos)
  151      {
  152          std::cerr
  153              << "[FAIL] lateral JSON"
  154              << std::endl;
  155  
  156          return 1;
  157      }
  158  
  159      std::cout << "[PASS] command gate" << std::endl;
  160      std::cout << "[PASS] mock left" << std::endl;
  161      std::cout << "[PASS] mock right" << std::endl;
  162      std::cout << "[PASS] stop-after-motion" << std::endl;
  163      std::cout << "[PASS] speed validation" << std::endl;
  164      std::cout << "[PASS] duration validation" << std::endl;
  165      std::cout << "[PASS] lateral store" << std::endl;
  166      std::cout << "[PASS] lateral JSON" << std::endl;
  167      std::cout << "[PASS] Section 14" << std::endl;
  168  
  169      return 0;
  170  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/lateral_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/lateral_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/lateral_motion_store.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | booster_t2::LateralMotionService service; | Statement / continuation | Contributes booster_t2::LateralMotionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | booster_t2::LateralMotionRequest blocked; | Statement / continuation | Contributes booster_t2::LateralMotionRequest blocked; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | blocked.direction = | Statement / continuation | Contributes blocked.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | booster_t2::LateralDirection::LEFT; | Statement / continuation | Contributes booster_t2::LateralDirection::LEFT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | blocked.speed_mps = 0.10F; | Assignment / declaration | Sets or initializes state with blocked.speed_mps = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | blocked.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with blocked.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | blocked.enable_hardware = false; | Assignment / declaration | Sets or initializes state with blocked.enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | blocked.enable_commands = false; | Assignment / declaration | Sets or initializes state with blocked.enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | blocked.explicit_execute = false; | Assignment / declaration | Sets or initializes state with blocked.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | auto blocked_result = | Statement / continuation | Contributes auto blocked_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | service.executeMock(blocked); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | blocked_result.status != | Statement / continuation | Contributes blocked_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | booster_t2::LateralMotionStatus::BLOCKED \|\| | Statement / continuation | Contributes booster_t2::LateralMotionStatus::BLOCKED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | blocked_result.command_sent) | Statement / continuation | Contributes blocked_result.command_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "[FAIL] command gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] command gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | booster_t2::LateralMotionRequest left; | Statement / continuation | Contributes booster_t2::LateralMotionRequest left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | left.direction = | Statement / continuation | Contributes left.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | booster_t2::LateralDirection::LEFT; | Statement / continuation | Contributes booster_t2::LateralDirection::LEFT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | left.speed_mps = 0.10F; | Assignment / declaration | Sets or initializes state with left.speed_mps = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | left.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with left.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | left.enable_hardware = true; | Assignment / declaration | Sets or initializes state with left.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | left.enable_commands = true; | Assignment / declaration | Sets or initializes state with left.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | left.explicit_execute = true; | Assignment / declaration | Sets or initializes state with left.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | auto left_result = | Statement / continuation | Contributes auto left_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | service.executeMock(left); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | left_result.status != | Statement / continuation | Contributes left_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | booster_t2::LateralMotionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::LateralMotionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | left_result.commanded_vy_mps &lt;= 0.0F \|\| | Statement / continuation | Contributes left_result.commanded_vy_mps &lt;= 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | !left_result.stop_sent) | Statement / continuation | Contributes !left_result.stop_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; "[FAIL] left command" | JSX or markup | Contributes &lt;&lt; "[FAIL] left command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | auto right = left; | Assignment / declaration | Sets or initializes state with auto right = left;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | right.direction = | Statement / continuation | Contributes right.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | booster_t2::LateralDirection::RIGHT; | Statement / continuation | Contributes booster_t2::LateralDirection::RIGHT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | auto right_result = | Statement / continuation | Contributes auto right_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | service.executeMock(right); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 76 | right_result.status != | Statement / continuation | Contributes right_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | booster_t2::LateralMotionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::LateralMotionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | right_result.commanded_vy_mps &gt;= 0.0F \|\| | Statement / continuation | Contributes right_result.commanded_vy_mps &gt;= 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | !right_result.stop_sent) | Statement / continuation | Contributes !right_result.stop_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "[FAIL] right command" | JSX or markup | Contributes &lt;&lt; "[FAIL] right command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | auto excessive = | Statement / continuation | Contributes auto excessive = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | left; | Statement / continuation | Contributes left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | excessive.speed_mps = 9.0F; | Assignment / declaration | Sets or initializes state with excessive.speed_mps = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 94 | service.executeMock(excessive).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 95 | booster_t2::LateralMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::LateralMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | &lt;&lt; "[FAIL] excessive speed rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] excessive speed rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | auto zero_duration = | Statement / continuation | Contributes auto zero_duration = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | left; | Statement / continuation | Contributes left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | zero_duration.duration_ms = 0; | Assignment / declaration | Sets or initializes state with zero_duration.duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | service.executeMock(zero_duration).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 111 | booster_t2::LateralMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::LateralMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | &lt;&lt; "[FAIL] zero duration rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] zero duration rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | booster_t2::LateralMotionStore store; | Statement / continuation | Contributes booster_t2::LateralMotionStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | store.update(right_result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 128 | snapshot.direction != | Statement / continuation | Contributes snapshot.direction != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | booster_t2::LateralDirection::RIGHT) | Statement / continuation | Contributes booster_t2::LateralDirection::RIGHT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | &lt;&lt; "[FAIL] lateral store" | JSX or markup | Contributes &lt;&lt; "[FAIL] lateral store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | booster_t2::LateralMotionFormatter formatter; | Statement / continuation | Contributes booster_t2::LateralMotionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 148 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 149 | "\\"status\\":\\"SUCCESS\\"") | Statement / continuation | Contributes "\\"status\\":\\"SUCCESS\\"") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | &lt;&lt; "[FAIL] lateral JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] lateral JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 157 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | std::cout &lt;&lt; "[PASS] mock left" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] mock left" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | std::cout &lt;&lt; "[PASS] mock right" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] mock right" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | std::cout &lt;&lt; "[PASS] stop-after-motion" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] stop-after-motion" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | std::cout &lt;&lt; "[PASS] speed validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] speed validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | std::cout &lt;&lt; "[PASS] duration validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] duration validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | std::cout &lt;&lt; "[PASS] lateral store" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] lateral store" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | std::cout &lt;&lt; "[PASS] lateral JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] lateral JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | std::cout &lt;&lt; "[PASS] Section 14" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 14" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-813899cc45f325"></a>

#### 10.1149 Booster_T2/tests/test_linear_motion.cpp

- Package and format — · cpp · test/development. 191 lines.
- Role test linear motion — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion_formatter.hpp](part_075.md#f-76504c894b7268), [Booster_T2/include/booster_t2/linear_motion_service.hpp](part_075.md#f-ccaf4f1505453c), [Booster_T2/include/booster_t2/linear_motion_store.hpp](part_075.md#f-f15a9d24a21501), [Booster_T2/include/booster_t2/linear_motion_validator.hpp](part_075.md#f-154adfab525797).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <limits>
    3  #include <string>
    4  
    5  #include "booster_t2/linear_motion_formatter.hpp"
    6  #include "booster_t2/linear_motion_service.hpp"
    7  #include "booster_t2/linear_motion_store.hpp"
    8  #include "booster_t2/linear_motion_validator.hpp"
    9  
   10  int main()
   11  {
   12      booster_t2::LinearMotionService service;
   13  
   14      /*
   15       * Command gate test.
   16       */
   17      booster_t2::LinearMotionRequest blocked;
   18  
   19      blocked.direction =
   20          booster_t2::LinearMotionDirection::FORWARD;
   21  
   22      blocked.speed_mps = 0.10F;
   23      blocked.duration_ms = 1000;
   24  
   25      blocked.enable_hardware = false;
   26      blocked.enable_commands = false;
   27      blocked.explicit_execute = false;
   28  
   29      auto blocked_result =
   30          service.executeMock(blocked);
   31  
   32      if (
   33          blocked_result.status !=
   34              booster_t2::LinearMotionStatus::BLOCKED ||
   35          blocked_result.command_sent)
   36      {
   37          std::cerr
   38              << "[FAIL] motion command gate"
   39              << std::endl;
   40  
   41          return 1;
   42      }
   43  
   44      /*
   45       * Forward.
   46       */
   47      booster_t2::LinearMotionRequest forward;
   48  
   49      forward.direction =
   50          booster_t2::LinearMotionDirection::FORWARD;
   51  
   52      forward.speed_mps = 0.10F;
   53      forward.duration_ms = 1000;
   54  
   55      forward.enable_hardware = true;
   56      forward.enable_commands = true;
   57      forward.explicit_execute = true;
   58  
   59      auto forward_result =
   60          service.executeMock(forward);
   61  
   62      if (
   63          forward_result.status !=
   64              booster_t2::LinearMotionStatus::SUCCESS ||
   65          forward_result.commanded_vx_mps <= 0.0F ||
   66          !forward_result.stop_sent)
   67      {
   68          std::cerr
   69              << "[FAIL] forward command"
   70              << std::endl;
   71  
   72          return 1;
   73      }
   74  
   75      /*
   76       * Backward.
   77       */
   78      booster_t2::LinearMotionRequest backward =
   79          forward;
   80  
   81      backward.direction =
   82          booster_t2::LinearMotionDirection::BACKWARD;
   83  
   84      auto backward_result =
   85          service.executeMock(backward);
   86  
   87      if (
   88          backward_result.status !=
   89              booster_t2::LinearMotionStatus::SUCCESS ||
   90          backward_result.commanded_vx_mps >= 0.0F ||
   91          !backward_result.stop_sent)
   92      {
   93          std::cerr
   94              << "[FAIL] backward command"
   95              << std::endl;
   96  
   97          return 1;
   98      }
   99  
  100      /*
  101       * Excessive development test speed.
  102       */
  103      auto excessive =
  104          forward;
  105  
  106      excessive.speed_mps = 9.0F;
  107  
  108      auto excessive_result =
  109          service.executeMock(excessive);
  110  
  111      if (
  112          excessive_result.status !=
  113          booster_t2::LinearMotionStatus::INVALID_REQUEST)
  114      {
  115          std::cerr
  116              << "[FAIL] excessive speed rejection"
  117              << std::endl;
  118  
  119          return 1;
  120      }
  121  
  122      /*
  123       * Zero duration must reject.
  124       */
  125      auto zero_duration =
  126          forward;
  127  
  128      zero_duration.duration_ms = 0;
  129  
  130      if (
  131          service.executeMock(zero_duration).status !=
  132          booster_t2::LinearMotionStatus::INVALID_REQUEST)
  133      {
  134          std::cerr
  135              << "[FAIL] duration validation"
  136              << std::endl;
  137  
  138          return 1;
  139      }
  140  
  141      booster_t2::LinearMotionStore store;
  142  
  143      store.update(backward_result);
  144  
  145      const auto snapshot =
  146          store.snapshot();
  147  
  148      if (
  149          snapshot.direction !=
  150          booster_t2::LinearMotionDirection::BACKWARD)
  151      {
  152          std::cerr
  153              << "[FAIL] linear motion store"
  154              << std::endl;
  155  
  156          return 1;
  157      }
  158  
  159      booster_t2::LinearMotionFormatter formatter;
  160  
  161      const auto json =
  162          formatter.toJson(snapshot);
  163  
  164      std::cout
  165          << json
  166          << std::endl;
  167  
  168      if (
  169          json.find(
  170              "\"status\":\"SUCCESS\"")
  171          == std::string::npos)
  172      {
  173          std::cerr
  174              << "[FAIL] locomotion JSON"
  175              << std::endl;
  176  
  177          return 1;
  178      }
  179  
  180      std::cout << "[PASS] command gate" << std::endl;
  181      std::cout << "[PASS] forward command" << std::endl;
  182      std::cout << "[PASS] backward command" << std::endl;
  183      std::cout << "[PASS] stop-after-motion" << std::endl;
  184      std::cout << "[PASS] speed validation" << std::endl;
  185      std::cout << "[PASS] duration validation" << std::endl;
  186      std::cout << "[PASS] motion store" << std::endl;
  187      std::cout << "[PASS] locomotion JSON" << std::endl;
  188      std::cout << "[PASS] Section 13" << std::endl;
  189  
  190      return 0;
  191  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/linear_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/linear_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/linear_motion_store.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/linear_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | booster_t2::LinearMotionService service; | Statement / continuation | Contributes booster_t2::LinearMotionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | * Command gate test. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | booster_t2::LinearMotionRequest blocked; | Statement / continuation | Contributes booster_t2::LinearMotionRequest blocked; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | blocked.direction = | Statement / continuation | Contributes blocked.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | booster_t2::LinearMotionDirection::FORWARD; | Statement / continuation | Contributes booster_t2::LinearMotionDirection::FORWARD; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | blocked.speed_mps = 0.10F; | Assignment / declaration | Sets or initializes state with blocked.speed_mps = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | blocked.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with blocked.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | blocked.enable_hardware = false; | Assignment / declaration | Sets or initializes state with blocked.enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | blocked.enable_commands = false; | Assignment / declaration | Sets or initializes state with blocked.enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | blocked.explicit_execute = false; | Assignment / declaration | Sets or initializes state with blocked.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | auto blocked_result = | Statement / continuation | Contributes auto blocked_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | service.executeMock(blocked); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | blocked_result.status != | Statement / continuation | Contributes blocked_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | booster_t2::LinearMotionStatus::BLOCKED \|\| | Statement / continuation | Contributes booster_t2::LinearMotionStatus::BLOCKED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | blocked_result.command_sent) | Statement / continuation | Contributes blocked_result.command_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | &lt;&lt; "[FAIL] motion command gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] motion command gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | * Forward. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | booster_t2::LinearMotionRequest forward; | Statement / continuation | Contributes booster_t2::LinearMotionRequest forward; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | forward.direction = | Statement / continuation | Contributes forward.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | booster_t2::LinearMotionDirection::FORWARD; | Statement / continuation | Contributes booster_t2::LinearMotionDirection::FORWARD; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | forward.speed_mps = 0.10F; | Assignment / declaration | Sets or initializes state with forward.speed_mps = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | forward.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with forward.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | forward.enable_hardware = true; | Assignment / declaration | Sets or initializes state with forward.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | forward.enable_commands = true; | Assignment / declaration | Sets or initializes state with forward.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | forward.explicit_execute = true; | Assignment / declaration | Sets or initializes state with forward.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | auto forward_result = | Statement / continuation | Contributes auto forward_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | service.executeMock(forward); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | forward_result.status != | Statement / continuation | Contributes forward_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | booster_t2::LinearMotionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::LinearMotionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | forward_result.commanded_vx_mps &lt;= 0.0F \|\| | Statement / continuation | Contributes forward_result.commanded_vx_mps &lt;= 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | !forward_result.stop_sent) | Statement / continuation | Contributes !forward_result.stop_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &lt;&lt; "[FAIL] forward command" | JSX or markup | Contributes &lt;&lt; "[FAIL] forward command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | * Backward. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | booster_t2::LinearMotionRequest backward = | Statement / continuation | Contributes booster_t2::LinearMotionRequest backward = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | forward; | Statement / continuation | Contributes forward; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | backward.direction = | Statement / continuation | Contributes backward.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | booster_t2::LinearMotionDirection::BACKWARD; | Statement / continuation | Contributes booster_t2::LinearMotionDirection::BACKWARD; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | auto backward_result = | Statement / continuation | Contributes auto backward_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | service.executeMock(backward); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 88 | backward_result.status != | Statement / continuation | Contributes backward_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | booster_t2::LinearMotionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::LinearMotionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | backward_result.commanded_vx_mps &gt;= 0.0F \|\| | Statement / continuation | Contributes backward_result.commanded_vx_mps &gt;= 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | !backward_result.stop_sent) | Statement / continuation | Contributes !backward_result.stop_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | &lt;&lt; "[FAIL] backward command" | JSX or markup | Contributes &lt;&lt; "[FAIL] backward command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | * Excessive development test speed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | auto excessive = | Statement / continuation | Contributes auto excessive = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | forward; | Statement / continuation | Contributes forward; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | excessive.speed_mps = 9.0F; | Assignment / declaration | Sets or initializes state with excessive.speed_mps = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | auto excessive_result = | Statement / continuation | Contributes auto excessive_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | service.executeMock(excessive); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 112 | excessive_result.status != | Statement / continuation | Contributes excessive_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | booster_t2::LinearMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::LinearMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | &lt;&lt; "[FAIL] excessive speed rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] excessive speed rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | * Zero duration must reject. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 124 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | auto zero_duration = | Statement / continuation | Contributes auto zero_duration = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | forward; | Statement / continuation | Contributes forward; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | zero_duration.duration_ms = 0; | Assignment / declaration | Sets or initializes state with zero_duration.duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 131 | service.executeMock(zero_duration).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 132 | booster_t2::LinearMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::LinearMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | &lt;&lt; "[FAIL] duration validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] duration validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | booster_t2::LinearMotionStore store; | Statement / continuation | Contributes booster_t2::LinearMotionStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | store.update(backward_result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 149 | snapshot.direction != | Statement / continuation | Contributes snapshot.direction != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | booster_t2::LinearMotionDirection::BACKWARD) | Statement / continuation | Contributes booster_t2::LinearMotionDirection::BACKWARD) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | &lt;&lt; "[FAIL] linear motion store" | JSX or markup | Contributes &lt;&lt; "[FAIL] linear motion store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 157 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | booster_t2::LinearMotionFormatter formatter; | Statement / continuation | Contributes booster_t2::LinearMotionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 169 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 170 | "\\"status\\":\\"SUCCESS\\"") | Statement / continuation | Contributes "\\"status\\":\\"SUCCESS\\"") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | &lt;&lt; "[FAIL] locomotion JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] locomotion JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 178 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | std::cout &lt;&lt; "[PASS] forward command" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] forward command" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | std::cout &lt;&lt; "[PASS] backward command" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] backward command" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | std::cout &lt;&lt; "[PASS] stop-after-motion" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] stop-after-motion" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | std::cout &lt;&lt; "[PASS] speed validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] speed validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | std::cout &lt;&lt; "[PASS] duration validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] duration validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | std::cout &lt;&lt; "[PASS] motion store" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] motion store" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | std::cout &lt;&lt; "[PASS] locomotion JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] locomotion JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | std::cout &lt;&lt; "[PASS] Section 13" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 13" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 191 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-7ba9b76bc47d77"></a>

#### 10.1150 Booster_T2/tests/test_locomotion_supervisor.cpp

- Package and format — · cpp · test/development. 386 lines.
- Role test locomotion supervisor — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/locomotion_supervisor.hpp](part_075.md#f-9f4b437345e5ab), [Booster_T2/include/booster_t2/locomotion_supervisor_formatter.hpp](part_075.md#f-ad8f6c953134be), [Booster_T2/include/booster_t2/locomotion_watchdog.hpp](part_075.md#f-6a406520104657).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <limits>
    3  #include <string>
    4  
    5  #include "booster_t2/locomotion_supervisor.hpp"
    6  #include "booster_t2/locomotion_supervisor_formatter.hpp"
    7  #include "booster_t2/locomotion_watchdog.hpp"
    8  
    9  namespace {
   10  
   11  booster_t2::LocomotionSupervisorContext
   12  GoodContext()
   13  {
   14      booster_t2::LocomotionSupervisorContext c;
   15  
   16      c.enable_hardware = true;
   17      c.enable_commands = true;
   18      c.explicit_execute = true;
   19      c.operator_deadman = true;
   20  
   21      c.service_available = true;
   22      c.state_fresh = true;
   23  
   24      c.mode_query_valid = true;
   25      c.current_mode = 2;
   26  
   27      return c;
   28  }
   29  
   30  booster_t2::LocomotionCommand
   31  GoodCommand()
   32  {
   33      booster_t2::LocomotionCommand c;
   34  
   35      c.vx_mps = 0.08F;
   36      c.vy_mps = 0.06F;
   37      c.vyaw_rad_s = 0.15F;
   38      c.duration_ms = 1000;
   39  
   40      return c;
   41  }
   42  
   43  bool ExpectBlocked(
   44      const booster_t2::LocomotionSupervisor& supervisor,
   45      const booster_t2::LocomotionCommand& command,
   46      const booster_t2::LocomotionSupervisorContext& context,
   47      booster_t2::LocomotionSupervisorStatus expected)
   48  {
   49      const auto d =
   50          supervisor.evaluate(
   51              command,
   52              context);
   53  
   54      return
   55          !d.authorized &&
   56          d.status == expected;
   57  }
   58  
   59  }  // namespace
   60  
   61  int main()
   62  {
   63      booster_t2::LocomotionSupervisor supervisor;
   64  
   65      const auto good_command =
   66          GoodCommand();
   67  
   68      const auto good_context =
   69          GoodContext();
   70  
   71      const auto authorized =
   72          supervisor.evaluate(
   73              good_command,
   74              good_context);
   75  
   76      if (
   77          !authorized.authorized ||
   78          authorized.status !=
   79              booster_t2::LocomotionSupervisorStatus::AUTHORIZED)
   80      {
   81          std::cerr
   82              << "[FAIL] valid command authorization"
   83              << std::endl;
   84  
   85          return 1;
   86      }
   87  
   88      {
   89          auto c = good_context;
   90          c.enable_hardware = false;
   91  
   92          if (!ExpectBlocked(
   93                  supervisor,
   94                  good_command,
   95                  c,
   96                  booster_t2::LocomotionSupervisorStatus::
   97                      BLOCKED_HARDWARE_DISABLED))
   98          {
   99              std::cerr << "[FAIL] hardware gate" << std::endl;
  100              return 1;
  101          }
  102      }
  103  
  104      {
  105          auto c = good_context;
  106          c.enable_commands = false;
  107  
  108          if (!ExpectBlocked(
  109                  supervisor,
  110                  good_command,
  111                  c,
  112                  booster_t2::LocomotionSupervisorStatus::
  113                      BLOCKED_COMMANDS_DISABLED))
  114          {
  115              std::cerr << "[FAIL] command gate" << std::endl;
  116              return 1;
  117          }
  118      }
  119  
  120      {
  121          auto c = good_context;
  122          c.explicit_execute = false;
  123  
  124          if (!ExpectBlocked(
  125                  supervisor,
  126                  good_command,
  127                  c,
  128                  booster_t2::LocomotionSupervisorStatus::
  129                      BLOCKED_NO_EXPLICIT_EXECUTE))
  130          {
  131              std::cerr << "[FAIL] explicit execute gate" << std::endl;
  132              return 1;
  133          }
  134      }
  135  
  136      {
  137          auto c = good_context;
  138          c.operator_deadman = false;
  139  
  140          if (!ExpectBlocked(
  141                  supervisor,
  142                  good_command,
  143                  c,
  144                  booster_t2::LocomotionSupervisorStatus::
  145                      BLOCKED_DEADMAN_RELEASED))
  146          {
  147              std::cerr << "[FAIL] deadman gate" << std::endl;
  148              return 1;
  149          }
  150      }
  151  
  152      {
  153          auto c = good_context;
  154          c.service_available = false;
  155  
  156          if (!ExpectBlocked(
  157                  supervisor,
  158                  good_command,
  159                  c,
  160                  booster_t2::LocomotionSupervisorStatus::
  161                      BLOCKED_SERVICE_UNAVAILABLE))
  162          {
  163              std::cerr << "[FAIL] service gate" << std::endl;
  164              return 1;
  165          }
  166      }
  167  
  168      {
  169          auto c = good_context;
  170          c.state_fresh = false;
  171  
  172          if (!ExpectBlocked(
  173                  supervisor,
  174                  good_command,
  175                  c,
  176                  booster_t2::LocomotionSupervisorStatus::
  177                      BLOCKED_STATE_NOT_FRESH))
  178          {
  179              std::cerr << "[FAIL] freshness gate" << std::endl;
  180              return 1;
  181          }
  182      }
  183  
  184      {
  185          auto c = good_context;
  186          c.mode_query_valid = false;
  187  
  188          if (!ExpectBlocked(
  189                  supervisor,
  190                  good_command,
  191                  c,
  192                  booster_t2::LocomotionSupervisorStatus::
  193                      BLOCKED_MODE_QUERY_INVALID))
  194          {
  195              std::cerr << "[FAIL] mode query gate" << std::endl;
  196              return 1;
  197          }
  198      }
  199  
  200      {
  201          auto c = good_context;
  202          c.current_mode = 1;
  203  
  204          if (!ExpectBlocked(
  205                  supervisor,
  206                  good_command,
  207                  c,
  208                  booster_t2::LocomotionSupervisorStatus::
  209                      BLOCKED_NOT_WALKING))
  210          {
  211              std::cerr << "[FAIL] walking mode gate" << std::endl;
  212              return 1;
  213          }
  214      }
  215  
  216      {
  217          auto command = good_command;
  218  
  219          command.vx_mps =
  220              std::numeric_limits<float>::quiet_NaN();
  221  
  222          if (!ExpectBlocked(
  223                  supervisor,
  224                  command,
  225                  good_context,
  226                  booster_t2::LocomotionSupervisorStatus::
  227                      BLOCKED_NONFINITE))
  228          {
  229              std::cerr << "[FAIL] nonfinite gate" << std::endl;
  230              return 1;
  231          }
  232      }
  233  
  234      {
  235          auto command = good_command;
  236          command.vx_mps = 9.0F;
  237  
  238          if (!ExpectBlocked(
  239                  supervisor,
  240                  command,
  241                  good_context,
  242                  booster_t2::LocomotionSupervisorStatus::
  243                      BLOCKED_LIMIT))
  244          {
  245              std::cerr << "[FAIL] vx limit" << std::endl;
  246              return 1;
  247          }
  248      }
  249  
  250      {
  251          auto command = good_command;
  252          command.vy_mps = 9.0F;
  253  
  254          if (!ExpectBlocked(
  255                  supervisor,
  256                  command,
  257                  good_context,
  258                  booster_t2::LocomotionSupervisorStatus::
  259                      BLOCKED_LIMIT))
  260          {
  261              std::cerr << "[FAIL] vy limit" << std::endl;
  262              return 1;
  263          }
  264      }
  265  
  266      {
  267          auto command = good_command;
  268          command.vyaw_rad_s = 9.0F;
  269  
  270          if (!ExpectBlocked(
  271                  supervisor,
  272                  command,
  273                  good_context,
  274                  booster_t2::LocomotionSupervisorStatus::
  275                      BLOCKED_LIMIT))
  276          {
  277              std::cerr << "[FAIL] vyaw limit" << std::endl;
  278              return 1;
  279          }
  280      }
  281  
  282      {
  283          auto command = good_command;
  284          command.duration_ms = 0;
  285  
  286          if (!ExpectBlocked(
  287                  supervisor,
  288                  command,
  289                  good_context,
  290                  booster_t2::LocomotionSupervisorStatus::
  291                      BLOCKED_DURATION))
  292          {
  293              std::cerr << "[FAIL] zero duration" << std::endl;
  294              return 1;
  295          }
  296      }
  297  
  298      {
  299          auto command = good_command;
  300          command.duration_ms = 5000;
  301  
  302          if (!ExpectBlocked(
  303                  supervisor,
  304                  command,
  305                  good_context,
  306                  booster_t2::LocomotionSupervisorStatus::
  307                      BLOCKED_DURATION))
  308          {
  309              std::cerr << "[FAIL] excessive duration" << std::endl;
  310              return 1;
  311          }
  312      }
  313  
  314      booster_t2::LocomotionWatchdog watchdog;
  315  
  316      watchdog.arm(
  317          1000,
  318          500);
  319  
  320      if (watchdog.expired(1499))
  321      {
  322          std::cerr
  323              << "[FAIL] watchdog early expiration"
  324              << std::endl;
  325  
  326          return 1;
  327      }
  328  
  329      if (!watchdog.expired(1500))
  330      {
  331          std::cerr
  332              << "[FAIL] watchdog expiration"
  333              << std::endl;
  334  
  335          return 1;
  336      }
  337  
  338      watchdog.clear();
  339  
  340      if (watchdog.expired(999999))
  341      {
  342          std::cerr
  343              << "[FAIL] cleared watchdog"
  344              << std::endl;
  345  
  346          return 1;
  347      }
  348  
  349      booster_t2::LocomotionSupervisorFormatter formatter;
  350  
  351      const auto json =
  352          formatter.toJson(authorized);
  353  
  354      std::cout
  355          << json
  356          << std::endl;
  357  
  358      if (
  359          json.find("\"authorized\":true") ==
  360          std::string::npos)
  361      {
  362          std::cerr
  363              << "[FAIL] supervisor JSON"
  364              << std::endl;
  365  
  366          return 1;
  367      }
  368  
  369      std::cout << "[PASS] valid authorization" << std::endl;
  370      std::cout << "[PASS] hardware gate" << std::endl;
  371      std::cout << "[PASS] command enable gate" << std::endl;
  372      std::cout << "[PASS] explicit execute gate" << std::endl;
  373      std::cout << "[PASS] operator deadman gate" << std::endl;
  374      std::cout << "[PASS] Loco service gate" << std::endl;
  375      std::cout << "[PASS] state freshness gate" << std::endl;
  376      std::cout << "[PASS] mode query gate" << std::endl;
  377      std::cout << "[PASS] walking mode gate" << std::endl;
  378      std::cout << "[PASS] non-finite rejection" << std::endl;
  379      std::cout << "[PASS] component limits" << std::endl;
  380      std::cout << "[PASS] duration limits" << std::endl;
  381      std::cout << "[PASS] watchdog" << std::endl;
  382      std::cout << "[PASS] supervisor JSON" << std::endl;
  383      std::cout << "[PASS] Section 17" << std::endl;
  384  
  385      return 0;
  386  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/locomotion_supervisor.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/locomotion_supervisor_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/locomotion_watchdog.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_watchdog.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | booster_t2::LocomotionSupervisorContext | Statement / continuation | Contributes booster_t2::LocomotionSupervisorContext to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | GoodContext() | Call, signature or argument list | Uses GoodContext in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GoodContext |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | booster_t2::LocomotionSupervisorContext c; | Statement / continuation | Contributes booster_t2::LocomotionSupervisorContext c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | c.enable_hardware = true; | Assignment / declaration | Sets or initializes state with c.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | c.enable_commands = true; | Assignment / declaration | Sets or initializes state with c.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | c.explicit_execute = true; | Assignment / declaration | Sets or initializes state with c.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | c.operator_deadman = true; | Assignment / declaration | Sets or initializes state with c.operator_deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | c.service_available = true; | Assignment / declaration | Sets or initializes state with c.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | c.state_fresh = true; | Assignment / declaration | Sets or initializes state with c.state_fresh = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | c.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with c.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | c.current_mode = 2; | Assignment / declaration | Sets or initializes state with c.current_mode = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | return c; | Control transfer | Executes return c; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | booster_t2::LocomotionCommand | Statement / continuation | Contributes booster_t2::LocomotionCommand to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | GoodCommand() | Call, signature or argument list | Uses GoodCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GoodCommand |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | booster_t2::LocomotionCommand c; | Statement / continuation | Contributes booster_t2::LocomotionCommand c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | c.vx_mps = 0.08F; | Assignment / declaration | Sets or initializes state with c.vx_mps = 0.08F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | c.vy_mps = 0.06F; | Assignment / declaration | Sets or initializes state with c.vy_mps = 0.06F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | c.vyaw_rad_s = 0.15F; | Assignment / declaration | Sets or initializes state with c.vyaw_rad_s = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | c.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with c.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return c; | Control transfer | Executes return c; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | bool ExpectBlocked( | Call, signature or argument list | Uses ExpectBlocked in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExpectBlocked |
| 44 | const booster_t2::LocomotionSupervisor& supervisor, | Statement / continuation | Contributes const booster_t2::LocomotionSupervisor& supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | const booster_t2::LocomotionCommand& command, | Statement / continuation | Contributes const booster_t2::LocomotionCommand& command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | const booster_t2::LocomotionSupervisorContext& context, | Statement / continuation | Contributes const booster_t2::LocomotionSupervisorContext& context, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | booster_t2::LocomotionSupervisorStatus expected) | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus expected) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | const auto d = | Statement / continuation | Contributes const auto d = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | supervisor.evaluate( | Call, signature or argument list | Uses supervisor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | supervisor.evaluate |
| 51 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | !d.authorized && | Statement / continuation | Contributes !d.authorized && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | d.status == expected; | Statement / continuation | Contributes d.status == expected; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | booster_t2::LocomotionSupervisor supervisor; | Statement / continuation | Contributes booster_t2::LocomotionSupervisor supervisor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | const auto good_command = | Statement / continuation | Contributes const auto good_command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | GoodCommand(); | Call, signature or argument list | Uses GoodCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GoodCommand |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | const auto good_context = | Statement / continuation | Contributes const auto good_context = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | GoodContext(); | Call, signature or argument list | Uses GoodContext in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GoodContext |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | const auto authorized = | Statement / continuation | Contributes const auto authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | supervisor.evaluate( | Call, signature or argument list | Uses supervisor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | supervisor.evaluate |
| 73 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | good_context); | Statement / continuation | Contributes good_context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 77 | !authorized.authorized \|\| | Statement / continuation | Contributes !authorized.authorized \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | authorized.status != | Statement / continuation | Contributes authorized.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | booster_t2::LocomotionSupervisorStatus::AUTHORIZED) | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus::AUTHORIZED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "[FAIL] valid command authorization" | JSX or markup | Contributes &lt;&lt; "[FAIL] valid command authorization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | auto c = good_context; | Assignment / declaration | Sets or initializes state with auto c = good_context;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | c.enable_hardware = false; | Assignment / declaration | Sets or initializes state with c.enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | c, | Statement / continuation | Contributes c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | BLOCKED_HARDWARE_DISABLED)) | Statement / continuation | Contributes BLOCKED_HARDWARE_DISABLED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | std::cerr &lt;&lt; "[FAIL] hardware gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] hardware gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | auto c = good_context; | Assignment / declaration | Sets or initializes state with auto c = good_context;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | c.enable_commands = false; | Assignment / declaration | Sets or initializes state with c.enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 109 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | c, | Statement / continuation | Contributes c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | BLOCKED_COMMANDS_DISABLED)) | Statement / continuation | Contributes BLOCKED_COMMANDS_DISABLED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | std::cerr &lt;&lt; "[FAIL] command gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] command gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | auto c = good_context; | Assignment / declaration | Sets or initializes state with auto c = good_context;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | c.explicit_execute = false; | Assignment / declaration | Sets or initializes state with c.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 125 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | c, | Statement / continuation | Contributes c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | BLOCKED_NO_EXPLICIT_EXECUTE)) | Statement / continuation | Contributes BLOCKED_NO_EXPLICIT_EXECUTE)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | std::cerr &lt;&lt; "[FAIL] explicit execute gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] explicit execute gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | auto c = good_context; | Assignment / declaration | Sets or initializes state with auto c = good_context;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 138 | c.operator_deadman = false; | Assignment / declaration | Sets or initializes state with c.operator_deadman = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 141 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | c, | Statement / continuation | Contributes c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | BLOCKED_DEADMAN_RELEASED)) | Statement / continuation | Contributes BLOCKED_DEADMAN_RELEASED)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | std::cerr &lt;&lt; "[FAIL] deadman gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] deadman gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | auto c = good_context; | Assignment / declaration | Sets or initializes state with auto c = good_context;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 154 | c.service_available = false; | Assignment / declaration | Sets or initializes state with c.service_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 157 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | c, | Statement / continuation | Contributes c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | BLOCKED_SERVICE_UNAVAILABLE)) | Statement / continuation | Contributes BLOCKED_SERVICE_UNAVAILABLE)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | std::cerr &lt;&lt; "[FAIL] service gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] service gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | auto c = good_context; | Assignment / declaration | Sets or initializes state with auto c = good_context;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 170 | c.state_fresh = false; | Assignment / declaration | Sets or initializes state with c.state_fresh = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 173 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | c, | Statement / continuation | Contributes c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | BLOCKED_STATE_NOT_FRESH)) | Statement / continuation | Contributes BLOCKED_STATE_NOT_FRESH)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | std::cerr &lt;&lt; "[FAIL] freshness gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] freshness gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | auto c = good_context; | Assignment / declaration | Sets or initializes state with auto c = good_context;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 186 | c.mode_query_valid = false; | Assignment / declaration | Sets or initializes state with c.mode_query_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 189 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | c, | Statement / continuation | Contributes c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | BLOCKED_MODE_QUERY_INVALID)) | Statement / continuation | Contributes BLOCKED_MODE_QUERY_INVALID)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | std::cerr &lt;&lt; "[FAIL] mode query gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] mode query gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 197 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | auto c = good_context; | Assignment / declaration | Sets or initializes state with auto c = good_context;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 | c.current_mode = 1; | Assignment / declaration | Sets or initializes state with c.current_mode = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 205 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | good_command, | Statement / continuation | Contributes good_command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | c, | Statement / continuation | Contributes c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | BLOCKED_NOT_WALKING)) | Statement / continuation | Contributes BLOCKED_NOT_WALKING)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | std::cerr &lt;&lt; "[FAIL] walking mode gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] walking mode gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 213 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | auto command = good_command; | Assignment / declaration | Sets or initializes state with auto command = good_command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | command.vx_mps = | Statement / continuation | Contributes command.vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | std::numeric_limits&lt;float&gt;::quiet_NaN(); | Call, signature or argument list | Uses float&gt;::quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt;::quiet_NaN |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 223 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | good_context, | Statement / continuation | Contributes good_context, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | BLOCKED_NONFINITE)) | Statement / continuation | Contributes BLOCKED_NONFINITE)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 | std::cerr &lt;&lt; "[FAIL] nonfinite gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] nonfinite gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 231 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 | auto command = good_command; | Assignment / declaration | Sets or initializes state with auto command = good_command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 236 | command.vx_mps = 9.0F; | Assignment / declaration | Sets or initializes state with command.vx_mps = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 239 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | good_context, | Statement / continuation | Contributes good_context, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | BLOCKED_LIMIT)) | Statement / continuation | Contributes BLOCKED_LIMIT)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 | std::cerr &lt;&lt; "[FAIL] vx limit" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] vx limit" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 247 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | auto command = good_command; | Assignment / declaration | Sets or initializes state with auto command = good_command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 252 | command.vy_mps = 9.0F; | Assignment / declaration | Sets or initializes state with command.vy_mps = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 255 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | good_context, | Statement / continuation | Contributes good_context, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | BLOCKED_LIMIT)) | Statement / continuation | Contributes BLOCKED_LIMIT)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | std::cerr &lt;&lt; "[FAIL] vy limit" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] vy limit" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 263 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | auto command = good_command; | Assignment / declaration | Sets or initializes state with auto command = good_command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 268 | command.vyaw_rad_s = 9.0F; | Assignment / declaration | Sets or initializes state with command.vyaw_rad_s = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 271 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | good_context, | Statement / continuation | Contributes good_context, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | BLOCKED_LIMIT)) | Statement / continuation | Contributes BLOCKED_LIMIT)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 | std::cerr &lt;&lt; "[FAIL] vyaw limit" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] vyaw limit" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 279 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 | auto command = good_command; | Assignment / declaration | Sets or initializes state with auto command = good_command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 284 | command.duration_ms = 0; | Assignment / declaration | Sets or initializes state with command.duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 287 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | good_context, | Statement / continuation | Contributes good_context, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | BLOCKED_DURATION)) | Statement / continuation | Contributes BLOCKED_DURATION)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 | std::cerr &lt;&lt; "[FAIL] zero duration" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] zero duration" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 295 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 | auto command = good_command; | Assignment / declaration | Sets or initializes state with auto command = good_command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 300 | command.duration_ms = 5000; | Assignment / declaration | Sets or initializes state with command.duration_ms = 5000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | if (!ExpectBlocked( | Branch, loop or handler | Controls the following block with if (!ExpectBlocked(. | Can change which calls and state updates execute. | Enclosing implementation |
| 303 | supervisor, | Statement / continuation | Contributes supervisor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | good_context, | Statement / continuation | Contributes good_context, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | booster_t2::LocomotionSupervisorStatus:: | Statement / continuation | Contributes booster_t2::LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | BLOCKED_DURATION)) | Statement / continuation | Contributes BLOCKED_DURATION)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 | std::cerr &lt;&lt; "[FAIL] excessive duration" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] excessive duration" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 311 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 312 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | booster_t2::LocomotionWatchdog watchdog; | Statement / continuation | Contributes booster_t2::LocomotionWatchdog watchdog; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | watchdog.arm( | Call, signature or argument list | Uses watchdog.arm in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | watchdog.arm |
| 317 | 1000, | Statement / continuation | Contributes 1000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | 500); | Statement / continuation | Contributes 500); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | if (watchdog.expired(1499)) | Branch, loop or handler | Controls the following block with if (watchdog.expired(1499)). | Can change which calls and state updates execute. | Enclosing implementation |
| 321 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | &lt;&lt; "[FAIL] watchdog early expiration" | JSX or markup | Contributes &lt;&lt; "[FAIL] watchdog early expiration" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 324 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 327 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | if (!watchdog.expired(1500)) | Branch, loop or handler | Controls the following block with if (!watchdog.expired(1500)). | Can change which calls and state updates execute. | Enclosing implementation |
| 330 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | &lt;&lt; "[FAIL] watchdog expiration" | JSX or markup | Contributes &lt;&lt; "[FAIL] watchdog expiration" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 333 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 336 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | watchdog.clear(); | Call, signature or argument list | Uses watchdog.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | watchdog.clear |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | if (watchdog.expired(999999)) | Branch, loop or handler | Controls the following block with if (watchdog.expired(999999)). | Can change which calls and state updates execute. | Enclosing implementation |
| 341 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 342 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | &lt;&lt; "[FAIL] cleared watchdog" | JSX or markup | Contributes &lt;&lt; "[FAIL] cleared watchdog" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 344 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 345 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 346 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 347 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | booster_t2::LocomotionSupervisorFormatter formatter; | Statement / continuation | Contributes booster_t2::LocomotionSupervisorFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | formatter.toJson(authorized); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 356 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 359 | json.find("\\"authorized\\":true") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 360 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 362 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | &lt;&lt; "[FAIL] supervisor JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] supervisor JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 364 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 367 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 369 | std::cout &lt;&lt; "[PASS] valid authorization" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] valid authorization" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | std::cout &lt;&lt; "[PASS] hardware gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] hardware gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | std::cout &lt;&lt; "[PASS] command enable gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] command enable gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | std::cout &lt;&lt; "[PASS] explicit execute gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] explicit execute gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | std::cout &lt;&lt; "[PASS] operator deadman gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] operator deadman gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 | std::cout &lt;&lt; "[PASS] Loco service gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Loco service gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | std::cout &lt;&lt; "[PASS] state freshness gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] state freshness gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | std::cout &lt;&lt; "[PASS] mode query gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] mode query gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | std::cout &lt;&lt; "[PASS] walking mode gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] walking mode gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | std::cout &lt;&lt; "[PASS] component limits" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] component limits" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | std::cout &lt;&lt; "[PASS] duration limits" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] duration limits" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | std::cout &lt;&lt; "[PASS] watchdog" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] watchdog" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | std::cout &lt;&lt; "[PASS] supervisor JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] supervisor JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | std::cout &lt;&lt; "[PASS] Section 17" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 17" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 386 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-11e999581bc827"></a>

#### 10.1151 Booster_T2/tests/test_low_level_state.cpp

- Package and format — · cpp · test/development. 201 lines.
- Role test low level state — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/low_level_state_formatter.hpp](part_075.md#f-889f2734c8d7c1), [Booster_T2/include/booster_t2/low_level_state_monitor.hpp](part_075.md#f-26b607650c378e), [Booster_T2/include/booster_t2/low_level_state_service.hpp](part_075.md#f-d47ce09ac3be64), [Booster_T2/include/booster_t2/low_level_state_store.hpp](part_075.md#f-cee4ca01a17a41).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/low_level_state_formatter.hpp"
    5  #include "booster_t2/low_level_state_monitor.hpp"
    6  #include "booster_t2/low_level_state_service.hpp"
    7  #include "booster_t2/low_level_state_store.hpp"
    8  
    9  int main()
   10  {
   11      booster_t2::LowLevelStateService service;
   12  
   13      auto state =
   14          service.read(
   15              booster_t2::StartupProfile::MOCK);
   16  
   17      std::cout
   18          << "connected="
   19          << state.connected
   20          << std::endl;
   21  
   22      std::cout
   23          << "valid="
   24          << state.valid
   25          << std::endl;
   26  
   27      std::cout
   28          << "serial_motor_count="
   29          << state.serial_motors.size()
   30          << std::endl;
   31  
   32      std::cout
   33          << "parallel_motor_count="
   34          << state.parallel_motors.size()
   35          << std::endl;
   36  
   37      if (
   38          !state.connected ||
   39          !state.valid ||
   40          !state.imu.valid)
   41      {
   42          std::cerr
   43              << "[FAIL] mock LowState validity"
   44              << std::endl;
   45  
   46          return 1;
   47      }
   48  
   49      booster_t2::LowLevelStateStore store;
   50  
   51      store.update(state);
   52  
   53      auto snapshot =
   54          store.snapshot();
   55  
   56      if (
   57          snapshot.sequence != 1 ||
   58          snapshot.serial_motors.size() != 3 ||
   59          snapshot.parallel_motors.size() != 2)
   60      {
   61          std::cerr
   62              << "[FAIL] LowState store"
   63              << std::endl;
   64  
   65          return 1;
   66      }
   67  
   68      booster_t2::LowLevelStateMonitor monitor(
   69          1000000000ULL);
   70  
   71      auto fresh =
   72          monitor.evaluate(
   73              snapshot,
   74              1200000000ULL);
   75  
   76      std::cout
   77          << "fresh="
   78          << booster_t2::lowLevelStateHealthToString(
   79              fresh.health)
   80          << std::endl;
   81  
   82      if (
   83          fresh.health !=
   84          booster_t2::LowLevelStateHealth::OK)
   85      {
   86          std::cerr
   87              << "[FAIL] fresh LowState"
   88              << std::endl;
   89  
   90          return 1;
   91      }
   92  
   93      auto stale =
   94          monitor.evaluate(
   95              snapshot,
   96              3000000000ULL);
   97  
   98      std::cout
   99          << "stale="
  100          << booster_t2::lowLevelStateHealthToString(
  101              stale.health)
  102          << std::endl;
  103  
  104      if (
  105          stale.health !=
  106          booster_t2::LowLevelStateHealth::STALE)
  107      {
  108          std::cerr
  109              << "[FAIL] stale LowState"
  110              << std::endl;
  111  
  112          return 1;
  113      }
  114  
  115      auto disconnected_state =
  116          snapshot;
  117  
  118      disconnected_state.connected =
  119          false;
  120  
  121      auto disconnected =
  122          monitor.evaluate(
  123              disconnected_state,
  124              1200000000ULL);
  125  
  126      if (
  127          disconnected.health !=
  128          booster_t2::LowLevelStateHealth::DISCONNECTED)
  129      {
  130          std::cerr
  131              << "[FAIL] disconnected LowState"
  132              << std::endl;
  133  
  134          return 1;
  135      }
  136  
  137      booster_t2::LowLevelStateFormatter formatter;
  138  
  139      const auto json =
  140          formatter.toJson(
  141              snapshot,
  142              fresh);
  143  
  144      std::cout
  145          << json
  146          << std::endl;
  147  
  148      if (
  149          json.find(
  150              "\"serial_motor_count\":3")
  151              == std::string::npos)
  152      {
  153          std::cerr
  154              << "[FAIL] JSON serial motor count"
  155              << std::endl;
  156  
  157          return 1;
  158      }
  159  
  160      if (
  161          json.find(
  162              "\"parallel_motor_count\":2")
  163              == std::string::npos)
  164      {
  165          std::cerr
  166              << "[FAIL] JSON parallel motor count"
  167              << std::endl;
  168  
  169          return 1;
  170      }
  171  
  172      std::cout
  173          << "[PASS] mock LowState"
  174          << std::endl;
  175  
  176      std::cout
  177          << "[PASS] LowState store"
  178          << std::endl;
  179  
  180      std::cout
  181          << "[PASS] LowState freshness"
  182          << std::endl;
  183  
  184      std::cout
  185          << "[PASS] LowState stale detection"
  186          << std::endl;
  187  
  188      std::cout
  189          << "[PASS] LowState disconnected detection"
  190          << std::endl;
  191  
  192      std::cout
  193          << "[PASS] LowState JSON"
  194          << std::endl;
  195  
  196      std::cout
  197          << "[PASS] Section 08"
  198          << std::endl;
  199  
  200      return 0;
  201  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/low_level_state_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/low_level_state_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/low_level_state_service.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/low_level_state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | booster_t2::LowLevelStateService service; | Statement / continuation | Contributes booster_t2::LowLevelStateService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | auto state = | Statement / continuation | Contributes auto state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | service.read( | Call, signature or argument list | Uses service.read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.read |
| 15 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | &lt;&lt; "connected=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "connected=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; state.connected | JSX or markup | Contributes &lt;&lt; state.connected to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | &lt;&lt; "valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;&lt; state.valid | JSX or markup | Contributes &lt;&lt; state.valid to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | &lt;&lt; "serial_motor_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial_motor_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | &lt;&lt; state.serial_motors.size() | Call, signature or argument list | Uses state.serial_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.serial_motors.size |
| 30 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "parallel_motor_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "parallel_motor_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;&lt; state.parallel_motors.size() | Call, signature or argument list | Uses state.parallel_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.parallel_motors.size |
| 35 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | !state.connected \|\| | Statement / continuation | Contributes !state.connected \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | !state.valid \|\| | Statement / continuation | Contributes !state.valid \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | !state.imu.valid) | Statement / continuation | Contributes !state.imu.valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | &lt;&lt; "[FAIL] mock LowState validity" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock LowState validity" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | booster_t2::LowLevelStateStore store; | Statement / continuation | Contributes booster_t2::LowLevelStateStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | store.update(state); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | auto snapshot = | Statement / continuation | Contributes auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | snapshot.sequence != 1 \|\| | Statement / continuation | Contributes snapshot.sequence != 1 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | snapshot.serial_motors.size() != 3 \|\| | Call, signature or argument list | Uses snapshot.serial_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot.serial_motors.size |
| 59 | snapshot.parallel_motors.size() != 2) | Call, signature or argument list | Uses snapshot.parallel_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot.parallel_motors.size |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;&lt; "[FAIL] LowState store" | JSX or markup | Contributes &lt;&lt; "[FAIL] LowState store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | booster_t2::LowLevelStateMonitor monitor( | Call, signature or argument list | Uses monitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor |
| 69 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | auto fresh = | Statement / continuation | Contributes auto fresh = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 73 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "fresh=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "fresh=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | &lt;&lt; booster_t2::lowLevelStateHealthToString( | Call, signature or argument list | Uses booster_t2::lowLevelStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::lowLevelStateHealthToString |
| 79 | fresh.health) | Statement / continuation | Contributes fresh.health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | fresh.health != | Statement / continuation | Contributes fresh.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | booster_t2::LowLevelStateHealth::OK) | Statement / continuation | Contributes booster_t2::LowLevelStateHealth::OK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | &lt;&lt; "[FAIL] fresh LowState" | JSX or markup | Contributes &lt;&lt; "[FAIL] fresh LowState" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | auto stale = | Statement / continuation | Contributes auto stale = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 95 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | 3000000000ULL); | Statement / continuation | Contributes 3000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; "stale=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stale=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | &lt;&lt; booster_t2::lowLevelStateHealthToString( | Call, signature or argument list | Uses booster_t2::lowLevelStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::lowLevelStateHealthToString |
| 101 | stale.health) | Statement / continuation | Contributes stale.health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 105 | stale.health != | Statement / continuation | Contributes stale.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | booster_t2::LowLevelStateHealth::STALE) | Statement / continuation | Contributes booster_t2::LowLevelStateHealth::STALE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | &lt;&lt; "[FAIL] stale LowState" | JSX or markup | Contributes &lt;&lt; "[FAIL] stale LowState" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 113 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | auto disconnected_state = | Statement / continuation | Contributes auto disconnected_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | disconnected_state.connected = | Statement / continuation | Contributes disconnected_state.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | auto disconnected = | Statement / continuation | Contributes auto disconnected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 123 | disconnected_state, | Statement / continuation | Contributes disconnected_state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 127 | disconnected.health != | Statement / continuation | Contributes disconnected.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | booster_t2::LowLevelStateHealth::DISCONNECTED) | Statement / continuation | Contributes booster_t2::LowLevelStateHealth::DISCONNECTED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | &lt;&lt; "[FAIL] disconnected LowState" | JSX or markup | Contributes &lt;&lt; "[FAIL] disconnected LowState" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | booster_t2::LowLevelStateFormatter formatter; | Statement / continuation | Contributes booster_t2::LowLevelStateFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 141 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | fresh); | Statement / continuation | Contributes fresh); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 149 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 150 | "\\"serial_motor_count\\":3") | Statement / continuation | Contributes "\\"serial_motor_count\\":3") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | &lt;&lt; "[FAIL] JSON serial motor count" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON serial motor count" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 158 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 161 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 162 | "\\"parallel_motor_count\\":2") | Statement / continuation | Contributes "\\"parallel_motor_count\\":2") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | &lt;&lt; "[FAIL] JSON parallel motor count" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON parallel motor count" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | &lt;&lt; "[PASS] mock LowState" | JSX or markup | Contributes &lt;&lt; "[PASS] mock LowState" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 174 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | &lt;&lt; "[PASS] LowState store" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | &lt;&lt; "[PASS] LowState freshness" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState freshness" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | &lt;&lt; "[PASS] LowState stale detection" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState stale detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | &lt;&lt; "[PASS] LowState disconnected detection" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState disconnected detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | &lt;&lt; "[PASS] LowState JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | &lt;&lt; "[PASS] Section 08" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 08" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 201 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-321fdf4d4091f2"></a>

#### 10.1152 Booster_T2/tests/test_mock_robot.cpp

- Package and format — · cpp · test/development. 69 lines.
- Role test mock robot — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_robot.hpp](part_076.md#f-4cd4ad8c36087e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  #include "booster_t2/mock_robot.hpp"
    4  
    5  int main()
    6  {
    7      booster_t2::RobotConfig config;
    8  
    9      config.enable_hardware = false;
   10      config.enable_commands = false;
   11  
   12      booster_t2::MockRobot robot;
   13  
   14      if (!robot.initialize(config))
   15      {
   16          std::cerr << "[FAIL] initialize" << std::endl;
   17          return 1;
   18      }
   19  
   20      if (!robot.isConnected())
   21      {
   22          std::cerr << "[FAIL] connection state" << std::endl;
   23          return 1;
   24      }
   25  
   26      const auto state = robot.getState();
   27  
   28      std::cout << "Connected: "
   29                << state.connected
   30                << std::endl;
   31  
   32      std::cout << "Mode: "
   33                << state.mode
   34                << std::endl;
   35  
   36      std::cout << "Battery: "
   37                << state.battery.percentage
   38                << std::endl;
   39  
   40      if (robot.commandsEnabled())
   41      {
   42          std::cerr
   43              << "[FAIL] commands must be disabled"
   44              << std::endl;
   45  
   46          return 1;
   47      }
   48  
   49      if (robot.move(0.2, 0.0, 0.0))
   50      {
   51          std::cerr
   52              << "[FAIL] move accepted while commands disabled"
   53              << std::endl;
   54  
   55          return 1;
   56      }
   57  
   58      std::cout
   59          << "[PASS] command gate blocks motion"
   60          << std::endl;
   61  
   62      robot.shutdown();
   63  
   64      std::cout
   65          << "[PASS] Section 05-02 mock wrapper"
   66          << std::endl;
   67  
   68      return 0;
   69  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_robot.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_robot.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | booster_t2::RobotConfig config; | Statement / continuation | Contributes booster_t2::RobotConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | config.enable_hardware = false; | Assignment / declaration | Sets or initializes state with config.enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | config.enable_commands = false; | Assignment / declaration | Sets or initializes state with config.enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | booster_t2::MockRobot robot; | Statement / continuation | Contributes booster_t2::MockRobot robot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | if (!robot.initialize(config)) | Branch, loop or handler | Controls the following block with if (!robot.initialize(config)). | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::cerr &lt;&lt; "[FAIL] initialize" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] initialize" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | if (!robot.isConnected()) | Branch, loop or handler | Controls the following block with if (!robot.isConnected()). | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | std::cerr &lt;&lt; "[FAIL] connection state" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] connection state" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | const auto state = robot.getState(); | Assignment / declaration | Sets or initializes state with const auto state = robot.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | std::cout &lt;&lt; "Connected: " | Statement / continuation | Contributes std::cout &lt;&lt; "Connected: " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | &lt;&lt; state.connected | JSX or markup | Contributes &lt;&lt; state.connected to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | std::cout &lt;&lt; "Mode: " | Statement / continuation | Contributes std::cout &lt;&lt; "Mode: " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; state.mode | JSX or markup | Contributes &lt;&lt; state.mode to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | std::cout &lt;&lt; "Battery: " | Statement / continuation | Contributes std::cout &lt;&lt; "Battery: " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | &lt;&lt; state.battery.percentage | JSX or markup | Contributes &lt;&lt; state.battery.percentage to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | if (robot.commandsEnabled()) | Branch, loop or handler | Controls the following block with if (robot.commandsEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | &lt;&lt; "[FAIL] commands must be disabled" | JSX or markup | Contributes &lt;&lt; "[FAIL] commands must be disabled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | if (robot.move(0.2, 0.0, 0.0)) | Branch, loop or handler | Controls the following block with if (robot.move(0.2, 0.0, 0.0)). | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | &lt;&lt; "[FAIL] move accepted while commands disabled" | JSX or markup | Contributes &lt;&lt; "[FAIL] move accepted while commands disabled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | &lt;&lt; "[PASS] command gate blocks motion" | JSX or markup | Contributes &lt;&lt; "[PASS] command gate blocks motion" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | robot.shutdown(); | Call, signature or argument list | Uses robot.shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot.shutdown |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; "[PASS] Section 05-02 mock wrapper" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 05-02 mock wrapper" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

