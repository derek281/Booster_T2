# Source atlas · Part 80

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_079.md) · [Next part](part_081.md)

<a id="f-d1c1ae4a005167"></a>

#### 10.1052 Booster_T2/src/core/low_level_state_formatter.cpp

- Package and format — · cpp · mode depends on caller. 256 lines.
- Role low level state formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/low_level_state_formatter.hpp](part_075.md#f-889f2734c8d7c1).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/low_level_state_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  LowLevelStateFormatter::toText(
   10      const LowLevelStateSnapshot& s,
   11      const LowLevelStateStatus& h) const
   12  {
   13      std::ostringstream out;
   14  
   15      out
   16          << std::fixed
   17          << std::setprecision(4)
   18  
   19          << "health="
   20          << lowLevelStateHealthToString(
   21              h.health)
   22          << "\n"
   23  
   24          << "connected="
   25          << (s.connected ? "true" : "false")
   26          << "\n"
   27  
   28          << "valid="
   29          << (s.valid ? "true" : "false")
   30          << "\n"
   31  
   32          << "sequence="
   33          << s.sequence
   34          << "\n"
   35  
   36          << "timestamp_ns="
   37          << s.timestamp_ns
   38          << "\n"
   39  
   40          << "age_ns="
   41          << h.age_ns
   42          << "\n"
   43  
   44          << "imu.valid="
   45          << (s.imu.valid ? "true" : "false")
   46          << "\n"
   47  
   48          << "imu.rpy="
   49          << s.imu.rpy[0]
   50          << ","
   51          << s.imu.rpy[1]
   52          << ","
   53          << s.imu.rpy[2]
   54          << "\n"
   55  
   56          << "imu.gyro="
   57          << s.imu.gyro[0]
   58          << ","
   59          << s.imu.gyro[1]
   60          << ","
   61          << s.imu.gyro[2]
   62          << "\n"
   63  
   64          << "imu.acc="
   65          << s.imu.acc[0]
   66          << ","
   67          << s.imu.acc[1]
   68          << ","
   69          << s.imu.acc[2]
   70          << "\n"
   71  
   72          << "serial_motor_count="
   73          << s.serial_motors.size()
   74          << "\n"
   75  
   76          << "parallel_motor_count="
   77          << s.parallel_motors.size()
   78          << "\n"
   79  
   80          << "source="
   81          << s.source
   82          << "\n"
   83  
   84          << "message="
   85          << s.message
   86          << "\n";
   87  
   88      return out.str();
   89  }
   90  
   91  std::string
   92  LowLevelStateFormatter::toJson(
   93      const LowLevelStateSnapshot& s,
   94      const LowLevelStateStatus& h) const
   95  {
   96      std::ostringstream out;
   97  
   98      out
   99          << std::fixed
  100          << std::setprecision(6)
  101  
  102          << "{"
  103  
  104          << "\"health\":\""
  105          << lowLevelStateHealthToString(
  106              h.health)
  107          << "\","
  108  
  109          << "\"connected\":"
  110          << (s.connected ? "true" : "false")
  111          << ","
  112  
  113          << "\"valid\":"
  114          << (s.valid ? "true" : "false")
  115          << ","
  116  
  117          << "\"sequence\":"
  118          << s.sequence
  119          << ","
  120  
  121          << "\"timestamp_ns\":"
  122          << s.timestamp_ns
  123          << ","
  124  
  125          << "\"age_ns\":"
  126          << h.age_ns
  127          << ","
  128  
  129          << "\"imu\":{"
  130  
  131          << "\"valid\":"
  132          << (s.imu.valid ? "true" : "false")
  133          << ","
  134  
  135          << "\"rpy\":["
  136          << s.imu.rpy[0]
  137          << ","
  138          << s.imu.rpy[1]
  139          << ","
  140          << s.imu.rpy[2]
  141          << "],"
  142  
  143          << "\"gyro\":["
  144          << s.imu.gyro[0]
  145          << ","
  146          << s.imu.gyro[1]
  147          << ","
  148          << s.imu.gyro[2]
  149          << "],"
  150  
  151          << "\"acc\":["
  152          << s.imu.acc[0]
  153          << ","
  154          << s.imu.acc[1]
  155          << ","
  156          << s.imu.acc[2]
  157          << "]"
  158  
  159          << "},"
  160  
  161          << "\"serial_motor_count\":"
  162          << s.serial_motors.size()
  163          << ","
  164  
  165          << "\"parallel_motor_count\":"
  166          << s.parallel_motors.size()
  167          << ","
  168  
  169          << "\"serial_motors\":[";
  170  
  171      for (
  172          std::size_t i = 0;
  173          i < s.serial_motors.size();
  174          ++i)
  175      {
  176          if (i != 0)
  177          {
  178              out << ",";
  179          }
  180  
  181          const auto& m =
  182              s.serial_motors[i];
  183  
  184          out
  185              << "{"
  186              << "\"index\":"
  187              << i
  188              << ","
  189              << "\"dq\":"
  190              << m.dq
  191              << ","
  192              << "\"ddq\":"
  193              << m.ddq
  194              << ","
  195              << "\"tau_est\":"
  196              << m.tau_est
  197              << ","
  198              << "\"valid\":"
  199              << (m.valid ? "true" : "false")
  200              << "}";
  201      }
  202  
  203      out
  204          << "],"
  205  
  206          << "\"parallel_motors\":[";
  207  
  208      for (
  209          std::size_t i = 0;
  210          i < s.parallel_motors.size();
  211          ++i)
  212      {
  213          if (i != 0)
  214          {
  215              out << ",";
  216          }
  217  
  218          const auto& m =
  219              s.parallel_motors[i];
  220  
  221          out
  222              << "{"
  223              << "\"index\":"
  224              << i
  225              << ","
  226              << "\"dq\":"
  227              << m.dq
  228              << ","
  229              << "\"ddq\":"
  230              << m.ddq
  231              << ","
  232              << "\"tau_est\":"
  233              << m.tau_est
  234              << ","
  235              << "\"valid\":"
  236              << (m.valid ? "true" : "false")
  237              << "}";
  238      }
  239  
  240      out
  241          << "],"
  242  
  243          << "\"source\":\""
  244          << s.source
  245          << "\","
  246  
  247          << "\"message\":\""
  248          << s.message
  249          << "\""
  250  
  251          << "}";
  252  
  253      return out.str();
  254  }
  255  
  256  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/low_level_state_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | LowLevelStateFormatter::toText( | Call, signature or argument list | Uses LowLevelStateFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateFormatter::toText |
| 10 | const LowLevelStateSnapshot& s, | Statement / continuation | Contributes const LowLevelStateSnapshot& s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | const LowLevelStateStatus& h) const | Statement / continuation | Contributes const LowLevelStateStatus& h) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | &lt;&lt; "health=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "health=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | &lt;&lt; lowLevelStateHealthToString( | Call, signature or argument list | Uses lowLevelStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lowLevelStateHealthToString |
| 21 | h.health) | Statement / continuation | Contributes h.health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | &lt;&lt; "connected=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "connected=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | &lt;&lt; (s.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | &lt;&lt; "valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | &lt;&lt; (s.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | &lt;&lt; "sequence=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "sequence=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;&lt; s.sequence | JSX or markup | Contributes &lt;&lt; s.sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | &lt;&lt; "timestamp_ns=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "timestamp_ns=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; s.timestamp_ns | JSX or markup | Contributes &lt;&lt; s.timestamp_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | &lt;&lt; "age_ns=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "age_ns=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; h.age_ns | JSX or markup | Contributes &lt;&lt; h.age_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | &lt;&lt; "imu.valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "imu.valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | &lt;&lt; (s.imu.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.imu.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | &lt;&lt; "imu.rpy=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "imu.rpy=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | &lt;&lt; s.imu.rpy[0] | JSX or markup | Contributes &lt;&lt; s.imu.rpy[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; s.imu.rpy[1] | JSX or markup | Contributes &lt;&lt; s.imu.rpy[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | &lt;&lt; s.imu.rpy[2] | JSX or markup | Contributes &lt;&lt; s.imu.rpy[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | &lt;&lt; "imu.gyro=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "imu.gyro=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | &lt;&lt; s.imu.gyro[0] | JSX or markup | Contributes &lt;&lt; s.imu.gyro[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; s.imu.gyro[1] | JSX or markup | Contributes &lt;&lt; s.imu.gyro[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; s.imu.gyro[2] | JSX or markup | Contributes &lt;&lt; s.imu.gyro[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | &lt;&lt; "imu.acc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "imu.acc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | &lt;&lt; s.imu.acc[0] | JSX or markup | Contributes &lt;&lt; s.imu.acc[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | &lt;&lt; s.imu.acc[1] | JSX or markup | Contributes &lt;&lt; s.imu.acc[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; s.imu.acc[2] | JSX or markup | Contributes &lt;&lt; s.imu.acc[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | &lt;&lt; "serial_motor_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial_motor_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; s.serial_motors.size() | Call, signature or argument list | Uses s.serial_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | s.serial_motors.size |
| 74 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | &lt;&lt; "parallel_motor_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "parallel_motor_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | &lt;&lt; s.parallel_motors.size() | Call, signature or argument list | Uses s.parallel_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | s.parallel_motors.size |
| 78 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | &lt;&lt; "source=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "source=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | &lt;&lt; s.message | JSX or markup | Contributes &lt;&lt; s.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | LowLevelStateFormatter::toJson( | Call, signature or argument list | Uses LowLevelStateFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateFormatter::toJson |
| 93 | const LowLevelStateSnapshot& s, | Statement / continuation | Contributes const LowLevelStateSnapshot& s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | const LowLevelStateStatus& h) const | Statement / continuation | Contributes const LowLevelStateStatus& h) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | &lt;&lt; "\\"health\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"health\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; lowLevelStateHealthToString( | Call, signature or argument list | Uses lowLevelStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lowLevelStateHealthToString |
| 106 | h.health) | Statement / continuation | Contributes h.health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | &lt;&lt; "\\"connected\\":" | JSX or markup | Contributes &lt;&lt; "\\"connected\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; (s.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; (s.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | &lt;&lt; "\\"sequence\\":" | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; s.sequence | JSX or markup | Contributes &lt;&lt; s.sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | &lt;&lt; "\\"timestamp_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"timestamp_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; s.timestamp_ns | JSX or markup | Contributes &lt;&lt; s.timestamp_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | &lt;&lt; "\\"age_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"age_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; h.age_ns | JSX or markup | Contributes &lt;&lt; h.age_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | &lt;&lt; "\\"imu\\":{" | JSX or markup | Contributes &lt;&lt; "\\"imu\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; (s.imu.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.imu.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | &lt;&lt; "\\"rpy\\":[" | JSX or markup | Contributes &lt;&lt; "\\"rpy\\":[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; s.imu.rpy[0] | JSX or markup | Contributes &lt;&lt; s.imu.rpy[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; s.imu.rpy[1] | JSX or markup | Contributes &lt;&lt; s.imu.rpy[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | &lt;&lt; s.imu.rpy[2] | JSX or markup | Contributes &lt;&lt; s.imu.rpy[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | &lt;&lt; "\\"gyro\\":[" | JSX or markup | Contributes &lt;&lt; "\\"gyro\\":[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; s.imu.gyro[0] | JSX or markup | Contributes &lt;&lt; s.imu.gyro[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; s.imu.gyro[1] | JSX or markup | Contributes &lt;&lt; s.imu.gyro[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; s.imu.gyro[2] | JSX or markup | Contributes &lt;&lt; s.imu.gyro[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | &lt;&lt; "\\"acc\\":[" | JSX or markup | Contributes &lt;&lt; "\\"acc\\":[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; s.imu.acc[0] | JSX or markup | Contributes &lt;&lt; s.imu.acc[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; s.imu.acc[1] | JSX or markup | Contributes &lt;&lt; s.imu.acc[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 | &lt;&lt; s.imu.acc[2] | JSX or markup | Contributes &lt;&lt; s.imu.acc[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; "]" | JSX or markup | Contributes &lt;&lt; "]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | &lt;&lt; "\\"serial_motor_count\\":" | JSX or markup | Contributes &lt;&lt; "\\"serial_motor_count\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 | &lt;&lt; s.serial_motors.size() | Call, signature or argument list | Uses s.serial_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | s.serial_motors.size |
| 163 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | &lt;&lt; "\\"parallel_motor_count\\":" | JSX or markup | Contributes &lt;&lt; "\\"parallel_motor_count\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;&lt; s.parallel_motors.size() | Call, signature or argument list | Uses s.parallel_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | s.parallel_motors.size |
| 167 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | &lt;&lt; "\\"serial_motors\\":["; | JSX or markup | Contributes &lt;&lt; "\\"serial_motors\\":["; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 172 | std::size_t i = 0; | Assignment / declaration | Sets or initializes state with std::size_t i = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 173 | i &lt; s.serial_motors.size(); | Call, signature or argument list | Uses s.serial_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | s.serial_motors.size |
| 174 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 177 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | const auto& m = | Statement / continuation | Contributes const auto& m = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | s.serial_motors[i]; | Statement / continuation | Contributes s.serial_motors[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 | &lt;&lt; "\\"index\\":" | JSX or markup | Contributes &lt;&lt; "\\"index\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 187 | &lt;&lt; i | JSX or markup | Contributes &lt;&lt; i to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 188 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 189 | &lt;&lt; "\\"dq\\":" | JSX or markup | Contributes &lt;&lt; "\\"dq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 | &lt;&lt; m.dq | JSX or markup | Contributes &lt;&lt; m.dq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | &lt;&lt; "\\"ddq\\":" | JSX or markup | Contributes &lt;&lt; "\\"ddq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 | &lt;&lt; m.ddq | JSX or markup | Contributes &lt;&lt; m.ddq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 | &lt;&lt; "\\"tau_est\\":" | JSX or markup | Contributes &lt;&lt; "\\"tau_est\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 | &lt;&lt; m.tau_est | JSX or markup | Contributes &lt;&lt; m.tau_est to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 | &lt;&lt; (m.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (m.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 201 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | &lt;&lt; "\\"parallel_motors\\":["; | JSX or markup | Contributes &lt;&lt; "\\"parallel_motors\\":["; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 209 | std::size_t i = 0; | Assignment / declaration | Sets or initializes state with std::size_t i = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 210 | i &lt; s.parallel_motors.size(); | Call, signature or argument list | Uses s.parallel_motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | s.parallel_motors.size |
| 211 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 214 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | const auto& m = | Statement / continuation | Contributes const auto& m = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | s.parallel_motors[i]; | Statement / continuation | Contributes s.parallel_motors[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 223 | &lt;&lt; "\\"index\\":" | JSX or markup | Contributes &lt;&lt; "\\"index\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 | &lt;&lt; i | JSX or markup | Contributes &lt;&lt; i to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 225 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 226 | &lt;&lt; "\\"dq\\":" | JSX or markup | Contributes &lt;&lt; "\\"dq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 227 | &lt;&lt; m.dq | JSX or markup | Contributes &lt;&lt; m.dq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 228 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 | &lt;&lt; "\\"ddq\\":" | JSX or markup | Contributes &lt;&lt; "\\"ddq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 | &lt;&lt; m.ddq | JSX or markup | Contributes &lt;&lt; m.ddq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | &lt;&lt; "\\"tau_est\\":" | JSX or markup | Contributes &lt;&lt; "\\"tau_est\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 | &lt;&lt; m.tau_est | JSX or markup | Contributes &lt;&lt; m.tau_est to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 236 | &lt;&lt; (m.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (m.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 238 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | &lt;&lt; "\\"source\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | &lt;&lt; "\\"message\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"message\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 248 | &lt;&lt; s.message | JSX or markup | Contributes &lt;&lt; s.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 249 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 254 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c2ff7f72a21770"></a>

#### 10.1053 Booster_T2/src/core/low_level_state_monitor.cpp

- Package and format — · cpp · mode depends on caller. 77 lines.
- Role low level state monitor — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/low_level_state_monitor.hpp](part_075.md#f-26b607650c378e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/low_level_state_monitor.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  LowLevelStateMonitor::LowLevelStateMonitor(
    6      uint64_t stale_threshold_ns)
    7      : stale_threshold_ns_(
    8            stale_threshold_ns)
    9  {
   10  }
   11  
   12  LowLevelStateStatus
   13  LowLevelStateMonitor::evaluate(
   14      const LowLevelStateSnapshot& state,
   15      uint64_t now_ns) const
   16  {
   17      LowLevelStateStatus status;
   18  
   19      status.now_ns = now_ns;
   20  
   21      status.state_timestamp_ns =
   22          state.timestamp_ns;
   23  
   24      status.stale_threshold_ns =
   25          stale_threshold_ns_;
   26  
   27      status.connected =
   28          state.connected;
   29  
   30      status.valid =
   31          state.valid;
   32  
   33      if (!state.connected)
   34      {
   35          status.health =
   36              LowLevelStateHealth::DISCONNECTED;
   37  
   38          return status;
   39      }
   40  
   41      if (!state.valid)
   42      {
   43          status.health =
   44              LowLevelStateHealth::UNKNOWN;
   45  
   46          return status;
   47      }
   48  
   49      if (now_ns < state.timestamp_ns)
   50      {
   51          status.health =
   52              LowLevelStateHealth::ERROR;
   53  
   54          return status;
   55      }
   56  
   57      status.age_ns =
   58          now_ns -
   59          state.timestamp_ns;
   60  
   61      if (
   62          status.age_ns >
   63          stale_threshold_ns_)
   64      {
   65          status.health =
   66              LowLevelStateHealth::STALE;
   67  
   68          return status;
   69      }
   70  
   71      status.health =
   72          LowLevelStateHealth::OK;
   73  
   74      return status;
   75  }
   76  
   77  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/low_level_state_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | LowLevelStateMonitor::LowLevelStateMonitor( | Call, signature or argument list | Uses LowLevelStateMonitor::LowLevelStateMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateMonitor::LowLevelStateMonitor |
| 6 | uint64_t stale_threshold_ns) | Statement / continuation | Contributes uint64_t stale_threshold_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | : stale_threshold_ns_( | Call, signature or argument list | Uses stale_threshold_ns_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stale_threshold_ns_ |
| 8 | stale_threshold_ns) | Statement / continuation | Contributes stale_threshold_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | LowLevelStateStatus | Statement / continuation | Contributes LowLevelStateStatus to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | LowLevelStateMonitor::evaluate( | Call, signature or argument list | Uses LowLevelStateMonitor::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateMonitor::evaluate |
| 14 | const LowLevelStateSnapshot& state, | Statement / continuation | Contributes const LowLevelStateSnapshot& state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | uint64_t now_ns) const | Statement / continuation | Contributes uint64_t now_ns) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | LowLevelStateStatus status; | Statement / continuation | Contributes LowLevelStateStatus status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | status.now_ns = now_ns; | Assignment / declaration | Sets or initializes state with status.now_ns = now_ns;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | status.state_timestamp_ns = | Statement / continuation | Contributes status.state_timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | state.timestamp_ns; | Statement / continuation | Contributes state.timestamp_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | status.stale_threshold_ns = | Statement / continuation | Contributes status.stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | stale_threshold_ns_; | Statement / continuation | Contributes stale_threshold_ns_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | status.connected = | Statement / continuation | Contributes status.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | state.connected; | Statement / continuation | Contributes state.connected; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | status.valid = | Statement / continuation | Contributes status.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | state.valid; | Statement / continuation | Contributes state.valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | if (!state.connected) | Branch, loop or handler | Controls the following block with if (!state.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | LowLevelStateHealth::DISCONNECTED; | Statement / continuation | Contributes LowLevelStateHealth::DISCONNECTED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if (!state.valid) | Branch, loop or handler | Controls the following block with if (!state.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | LowLevelStateHealth::UNKNOWN; | Statement / continuation | Contributes LowLevelStateHealth::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | if (now_ns &lt; state.timestamp_ns) | Branch, loop or handler | Controls the following block with if (now_ns &lt; state.timestamp_ns). | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | LowLevelStateHealth::ERROR; | Statement / continuation | Contributes LowLevelStateHealth::ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | status.age_ns = | Statement / continuation | Contributes status.age_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | now_ns - | Statement / continuation | Contributes now_ns - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | state.timestamp_ns; | Statement / continuation | Contributes state.timestamp_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | status.age_ns &gt; | Statement / continuation | Contributes status.age_ns &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | stale_threshold_ns_) | Statement / continuation | Contributes stale_threshold_ns_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | LowLevelStateHealth::STALE; | Statement / continuation | Contributes LowLevelStateHealth::STALE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | LowLevelStateHealth::OK; | Statement / continuation | Contributes LowLevelStateHealth::OK; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6d122cf407edc3"></a>

#### 10.1054 Booster_T2/src/core/low_level_state_service.cpp

- Package and format — · cpp · mode depends on caller. 62 lines.
- Role low level state service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/low_level_state_service.hpp](part_075.md#f-d47ce09ac3be64), [Booster_T2/include/booster_t2/mock_low_level_state_source.hpp](part_075.md#f-a603a55558b738).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/low_level_state_service.hpp"
    2  
    3  #include "booster_t2/mock_low_level_state_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  std::unique_ptr<LowLevelStateSource>
    8  LowLevelStateService::createSource(
    9      StartupProfile profile) const
   10  {
   11      if (
   12          profile ==
   13          StartupProfile::MOCK)
   14      {
   15          return std::make_unique<
   16              MockLowLevelStateSource>();
   17      }
   18  
   19      return nullptr;
   20  }
   21  
   22  LowLevelStateSnapshot
   23  LowLevelStateService::read(
   24      StartupProfile profile) const
   25  {
   26      auto source =
   27          createSource(profile);
   28  
   29      if (source)
   30      {
   31          return source->read();
   32      }
   33  
   34      LowLevelStateSnapshot result;
   35  
   36      result.connected = false;
   37  
   38      result.valid = false;
   39  
   40      if (
   41          profile ==
   42          StartupProfile::REAL_READONLY)
   43      {
   44          result.source =
   45              "RealLowState";
   46  
   47          result.message =
   48              "Use booster_real_low_state_probe with physical T2";
   49  
   50          return result;
   51      }
   52  
   53      result.source =
   54          "LowLevelStateService";
   55  
   56      result.message =
   57          "Low-level state not available for this profile";
   58  
   59      return result;
   60  }
   61  
   62  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/low_level_state_service.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_low_level_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_low_level_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::unique_ptr&lt;LowLevelStateSource&gt; | Statement / continuation | Contributes std::unique_ptr&lt;LowLevelStateSource&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | LowLevelStateService::createSource( | Call, signature or argument list | Uses LowLevelStateService::createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateService::createSource |
| 9 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | StartupProfile::MOCK) | Statement / continuation | Contributes StartupProfile::MOCK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return std::make_unique&lt; | Control transfer | Executes return std::make_unique&lt; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | MockLowLevelStateSource&gt;(); | Call, signature or argument list | Uses MockLowLevelStateSource&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockLowLevelStateSource&gt; |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | LowLevelStateSnapshot | Statement / continuation | Contributes LowLevelStateSnapshot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | LowLevelStateService::read( | Call, signature or argument list | Uses LowLevelStateService::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateService::read |
| 24 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | auto source = | Statement / continuation | Contributes auto source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | createSource(profile); | Call, signature or argument list | Uses createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createSource |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | if (source) | Branch, loop or handler | Controls the following block with if (source). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | return source-&gt;read(); | Control transfer | Executes return source-&gt;read(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | LowLevelStateSnapshot result; | Statement / continuation | Contributes LowLevelStateSnapshot result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | result.connected = false; | Assignment / declaration | Sets or initializes state with result.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | result.valid = false; | Assignment / declaration | Sets or initializes state with result.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | StartupProfile::REAL_READONLY) | Statement / continuation | Contributes StartupProfile::REAL_READONLY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | result.source = | Statement / continuation | Contributes result.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "RealLowState"; | Statement / continuation | Contributes "RealLowState"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "Use booster_real_low_state_probe with physical T2"; | Statement / continuation | Contributes "Use booster_real_low_state_probe with physical T2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | result.source = | Statement / continuation | Contributes result.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | "LowLevelStateService"; | Statement / continuation | Contributes "LowLevelStateService"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "Low-level state not available for this profile"; | Statement / continuation | Contributes "Low-level state not available for this profile"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5c1a8db219f518"></a>

#### 10.1055 Booster_T2/src/core/low_level_state_store.cpp

- Package and format — · cpp · mode depends on caller. 29 lines.
- Role low level state store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/low_level_state_store.hpp](part_075.md#f-cee4ca01a17a41).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/low_level_state_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void LowLevelStateStore::update(
    6      const LowLevelStateSnapshot& state)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      state_ = state;
   11  }
   12  
   13  LowLevelStateSnapshot
   14  LowLevelStateStore::snapshot() const
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      return state_;
   19  }
   20  
   21  void LowLevelStateStore::clear()
   22  {
   23      std::lock_guard<std::mutex> lock(mutex_);
   24  
   25      state_ =
   26          LowLevelStateSnapshot{};
   27  }
   28  
   29  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/low_level_state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void LowLevelStateStore::update( | Call, signature or argument list | Uses LowLevelStateStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateStore::update |
| 6 | const LowLevelStateSnapshot& state) | Statement / continuation | Contributes const LowLevelStateSnapshot& state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | state_ = state; | Assignment / declaration | Sets or initializes state with state_ = state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | LowLevelStateSnapshot | Statement / continuation | Contributes LowLevelStateSnapshot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | LowLevelStateStore::snapshot() const | Call, signature or argument list | Uses LowLevelStateStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateStore::snapshot |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return state_; | Control transfer | Executes return state_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | void LowLevelStateStore::clear() | Call, signature or argument list | Uses LowLevelStateStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateStore::clear |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | state_ = | Statement / continuation | Contributes state_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | LowLevelStateSnapshot{}; | Statement / continuation | Contributes LowLevelStateSnapshot{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c6a64586d24016"></a>

#### 10.1056 Booster_T2/src/core/mock_action_sequence_backend.cpp

- Package and format — · cpp · mode depends on caller. 71 lines.
- Role mock action sequence backend — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_action_sequence_backend.hpp](part_075.md#f-5a974703225b92).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_action_sequence_backend.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void
    6  MockActionSequenceBackend::setFailureStep(
    7      int index)
    8  {
    9      failure_step_ = index;
   10  }
   11  
   12  void
   13  MockActionSequenceBackend::setTimeoutStep(
   14      int index)
   15  {
   16      timeout_step_ = index;
   17  }
   18  
   19  std::size_t
   20  MockActionSequenceBackend::callCount() const
   21  {
   22      return call_count_;
   23  }
   24  
   25  ActionExecutionResult
   26  MockActionSequenceBackend::execute(
   27      const ActionSequenceStep& step)
   28  {
   29      const int index =
   30          static_cast<int>(call_count_);
   31  
   32      ++call_count_;
   33  
   34      ActionExecutionResult result;
   35  
   36      if (index == timeout_step_)
   37      {
   38          result.success = false;
   39          result.timed_out = true;
   40          result.rpc_code = 0;
   41          result.reason =
   42              "Synthetic timeout";
   43  
   44          return result;
   45      }
   46  
   47      if (index == failure_step_)
   48      {
   49          result.success = false;
   50          result.timed_out = false;
   51          result.rpc_code = -1;
   52          result.reason =
   53              "Synthetic execution failure";
   54  
   55          return result;
   56      }
   57  
   58      result.success = true;
   59      result.timed_out = false;
   60      result.rpc_code = 0;
   61  
   62      result.reason =
   63          std::string(
   64              "Synthetic success for ") +
   65          extendedActionToString(
   66              step.action);
   67  
   68      return result;
   69  }
   70  
   71  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_action_sequence_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_action_sequence_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | MockActionSequenceBackend::setFailureStep( | Call, signature or argument list | Uses MockActionSequenceBackend::setFailureStep in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockActionSequenceBackend::setFailureStep |
| 7 | int index) | Statement / continuation | Contributes int index) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | failure_step_ = index; | Assignment / declaration | Sets or initializes state with failure_step_ = index;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | MockActionSequenceBackend::setTimeoutStep( | Call, signature or argument list | Uses MockActionSequenceBackend::setTimeoutStep in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockActionSequenceBackend::setTimeoutStep |
| 14 | int index) | Statement / continuation | Contributes int index) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | timeout_step_ = index; | Assignment / declaration | Sets or initializes state with timeout_step_ = index;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | std::size_t | Statement / continuation | Contributes std::size_t to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | MockActionSequenceBackend::callCount() const | Call, signature or argument list | Uses MockActionSequenceBackend::callCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockActionSequenceBackend::callCount |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | return call_count_; | Control transfer | Executes return call_count_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | ActionExecutionResult | Statement / continuation | Contributes ActionExecutionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | MockActionSequenceBackend::execute( | Call, signature or argument list | Uses MockActionSequenceBackend::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockActionSequenceBackend::execute |
| 27 | const ActionSequenceStep& step) | Statement / continuation | Contributes const ActionSequenceStep& step) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | const int index = | Statement / continuation | Contributes const int index = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | static_cast&lt;int&gt;(call_count_); | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | ++call_count_; | Statement / continuation | Contributes ++call_count_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | ActionExecutionResult result; | Statement / continuation | Contributes ActionExecutionResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | if (index == timeout_step_) | Branch, loop or handler | Controls the following block with if (index == timeout_step_). | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | result.success = false; | Assignment / declaration | Sets or initializes state with result.success = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | result.timed_out = true; | Assignment / declaration | Sets or initializes state with result.timed_out = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | result.rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "Synthetic timeout"; | Statement / continuation | Contributes "Synthetic timeout"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | if (index == failure_step_) | Branch, loop or handler | Controls the following block with if (index == failure_step_). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | result.success = false; | Assignment / declaration | Sets or initializes state with result.success = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | result.timed_out = false; | Assignment / declaration | Sets or initializes state with result.timed_out = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | result.rpc_code = -1; | Assignment / declaration | Sets or initializes state with result.rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "Synthetic execution failure"; | Statement / continuation | Contributes "Synthetic execution failure"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | result.success = true; | Assignment / declaration | Sets or initializes state with result.success = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | result.timed_out = false; | Assignment / declaration | Sets or initializes state with result.timed_out = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | result.rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | std::string( | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 64 | "Synthetic success for ") + | Statement / continuation | Contributes "Synthetic success for ") + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | extendedActionToString( | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 66 | step.action); | Statement / continuation | Contributes step.action); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ec333bb57c2e1f"></a>

#### 10.1057 Booster_T2/src/core/mock_arm_state_source.cpp

- Package and format — · cpp · mode depends on caller. 85 lines.
- Role mock arm state source — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_arm_state_source.hpp](part_075.md#f-52e40df4752307), [Booster_T2/include/booster_t2/t2_arm_joint_map.hpp](part_076.md#f-5aaa2cc21ecbb3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_arm_state_source.hpp"
    2  
    3  #include "booster_t2/t2_arm_joint_map.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  bool MockArmStateSource::read(
    8      ArmState& state)
    9  {
   10      state = ArmState{};
   11  
   12      state.connected = true;
   13      state.valid = true;
   14  
   15      state.sequence = 1;
   16      state.timestamp_ns = 1000000000ULL;
   17  
   18      state.health =
   19          ArmStateHealth::OK;
   20  
   21      state.source =
   22          "MockArmStateSource";
   23  
   24      state.message =
   25          "Synthetic T2 7-DOF arm state";
   26  
   27      state.left.reserve(7);
   28      state.right.reserve(7);
   29  
   30      for (std::size_t i = 0;
   31           i < kT2LeftArmJointMap.size();
   32           ++i)
   33      {
   34          const auto& d =
   35              kT2LeftArmJointMap[i];
   36  
   37          ArmJointState joint;
   38  
   39          joint.joint_index = d.index;
   40          joint.name = d.name;
   41  
   42          joint.dq =
   43              0.10 + static_cast<double>(i) * 0.01;
   44  
   45          joint.ddq =
   46              0.01 + static_cast<double>(i) * 0.001;
   47  
   48          joint.tau_est =
   49              1.0 + static_cast<double>(i) * 0.1;
   50  
   51          joint.valid = true;
   52  
   53          state.left.push_back(joint);
   54      }
   55  
   56      for (std::size_t i = 0;
   57           i < kT2RightArmJointMap.size();
   58           ++i)
   59      {
   60          const auto& d =
   61              kT2RightArmJointMap[i];
   62  
   63          ArmJointState joint;
   64  
   65          joint.joint_index = d.index;
   66          joint.name = d.name;
   67  
   68          joint.dq =
   69              -0.10 - static_cast<double>(i) * 0.01;
   70  
   71          joint.ddq =
   72              -0.01 - static_cast<double>(i) * 0.001;
   73  
   74          joint.tau_est =
   75              2.0 + static_cast<double>(i) * 0.1;
   76  
   77          joint.valid = true;
   78  
   79          state.right.push_back(joint);
   80      }
   81  
   82      return true;
   83  }
   84  
   85  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_arm_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_arm_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/t2_arm_joint_map.hpp" | Preprocessor directive | Applies #include "booster_t2/t2_arm_joint_map.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | bool MockArmStateSource::read( | Call, signature or argument list | Uses MockArmStateSource::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockArmStateSource::read |
| 8 | ArmState& state) | Statement / continuation | Contributes ArmState& state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | state = ArmState{}; | Assignment / declaration | Sets or initializes state with state = ArmState{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | state.connected = true; | Assignment / declaration | Sets or initializes state with state.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | state.valid = true; | Assignment / declaration | Sets or initializes state with state.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | state.sequence = 1; | Assignment / declaration | Sets or initializes state with state.sequence = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | state.timestamp_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with state.timestamp_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | state.health = | Statement / continuation | Contributes state.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ArmStateHealth::OK; | Statement / continuation | Contributes ArmStateHealth::OK; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | state.source = | Statement / continuation | Contributes state.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | "MockArmStateSource"; | Statement / continuation | Contributes "MockArmStateSource"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | state.message = | Statement / continuation | Contributes state.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | "Synthetic T2 7-DOF arm state"; | Statement / continuation | Contributes "Synthetic T2 7-DOF arm state"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | state.left.reserve(7); | Call, signature or argument list | Uses state.left.reserve in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.reserve |
| 28 | state.right.reserve(7); | Call, signature or argument list | Uses state.right.reserve in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.reserve |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | for (std::size_t i = 0; | Branch, loop or handler | Controls the following block with for (std::size_t i = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | i &lt; kT2LeftArmJointMap.size(); | Call, signature or argument list | Uses kT2LeftArmJointMap.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | kT2LeftArmJointMap.size |
| 32 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | const auto& d = | Statement / continuation | Contributes const auto& d = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | kT2LeftArmJointMap[i]; | Statement / continuation | Contributes kT2LeftArmJointMap[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | ArmJointState joint; | Statement / continuation | Contributes ArmJointState joint; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | joint.joint_index = d.index; | Assignment / declaration | Sets or initializes state with joint.joint_index = d.index;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | joint.name = d.name; | Assignment / declaration | Sets or initializes state with joint.name = d.name;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | joint.dq = | Statement / continuation | Contributes joint.dq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | 0.10 + static_cast&lt;double&gt;(i) * 0.01; | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | joint.ddq = | Statement / continuation | Contributes joint.ddq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | 0.01 + static_cast&lt;double&gt;(i) * 0.001; | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | joint.tau_est = | Statement / continuation | Contributes joint.tau_est = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | 1.0 + static_cast&lt;double&gt;(i) * 0.1; | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | joint.valid = true; | Assignment / declaration | Sets or initializes state with joint.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | state.left.push_back(joint); | Call, signature or argument list | Uses state.left.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.push_back |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | for (std::size_t i = 0; | Branch, loop or handler | Controls the following block with for (std::size_t i = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | i &lt; kT2RightArmJointMap.size(); | Call, signature or argument list | Uses kT2RightArmJointMap.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | kT2RightArmJointMap.size |
| 58 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | const auto& d = | Statement / continuation | Contributes const auto& d = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | kT2RightArmJointMap[i]; | Statement / continuation | Contributes kT2RightArmJointMap[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | ArmJointState joint; | Statement / continuation | Contributes ArmJointState joint; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | joint.joint_index = d.index; | Assignment / declaration | Sets or initializes state with joint.joint_index = d.index;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | joint.name = d.name; | Assignment / declaration | Sets or initializes state with joint.name = d.name;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | joint.dq = | Statement / continuation | Contributes joint.dq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | -0.10 - static_cast&lt;double&gt;(i) * 0.01; | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | joint.ddq = | Statement / continuation | Contributes joint.ddq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | -0.01 - static_cast&lt;double&gt;(i) * 0.001; | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | joint.tau_est = | Statement / continuation | Contributes joint.tau_est = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | 2.0 + static_cast&lt;double&gt;(i) * 0.1; | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | joint.valid = true; | Assignment / declaration | Sets or initializes state with joint.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | state.right.push_back(joint); | Call, signature or argument list | Uses state.right.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.push_back |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7084fef3269e4a"></a>

#### 10.1058 Booster_T2/src/core/mock_builtin_action_controller.cpp

- Package and format — · cpp · mode depends on caller. 43 lines.
- Role mock builtin action controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/builtin_action_gate.hpp](part_075.md#f-1b20d6874bbb56), [Booster_T2/include/booster_t2/mock_builtin_action_controller.hpp](part_075.md#f-fca04a407e59f9).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_builtin_action_controller.hpp"
    2  
    3  #include "booster_t2/builtin_action_gate.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  BuiltinActionResult
    8  MockBuiltinActionController::execute(
    9      const BuiltinActionRequest& request)
   10  {
   11      BuiltinActionResult result;
   12  
   13      result.type = request.type;
   14      result.backend = "MockBuiltinActionController";
   15  
   16      BuiltinActionGate gate;
   17  
   18      result.authorized =
   19          gate.authorize(request);
   20  
   21      if (!result.authorized)
   22      {
   23          result.status =
   24              BuiltinActionStatus::BLOCKED;
   25  
   26          result.message =
   27              "Built-in action blocked by command gate";
   28  
   29          return result;
   30      }
   31  
   32      result.sent = true;
   33      result.rpc_code = 0;
   34      result.status =
   35          BuiltinActionStatus::SUCCESS;
   36  
   37      result.message =
   38          "Synthetic official built-in action success";
   39  
   40      return result;
   41  }
   42  
   43  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_builtin_action_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_builtin_action_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/builtin_action_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | BuiltinActionResult | Statement / continuation | Contributes BuiltinActionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | MockBuiltinActionController::execute( | Call, signature or argument list | Uses MockBuiltinActionController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockBuiltinActionController::execute |
| 9 | const BuiltinActionRequest& request) | Statement / continuation | Contributes const BuiltinActionRequest& request) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | BuiltinActionResult result; | Statement / continuation | Contributes BuiltinActionResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | result.type = request.type; | Assignment / declaration | Sets or initializes state with result.type = request.type;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | result.backend = "MockBuiltinActionController"; | Assignment / declaration | Sets or initializes state with result.backend = "MockBuiltinActionController";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | BuiltinActionGate gate; | Statement / continuation | Contributes BuiltinActionGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | result.authorized = | Statement / continuation | Contributes result.authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | gate.authorize(request); | Call, signature or argument list | Uses gate.authorize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.authorize |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | if (!result.authorized) | Branch, loop or handler | Controls the following block with if (!result.authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | BuiltinActionStatus::BLOCKED; | Statement / continuation | Contributes BuiltinActionStatus::BLOCKED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | "Built-in action blocked by command gate"; | Statement / continuation | Contributes "Built-in action blocked by command gate"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | result.sent = true; | Assignment / declaration | Sets or initializes state with result.sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | result.rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | BuiltinActionStatus::SUCCESS; | Statement / continuation | Contributes BuiltinActionStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "Synthetic official built-in action success"; | Statement / continuation | Contributes "Synthetic official built-in action success"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ec853fd10ee1b1"></a>

#### 10.1059 Booster_T2/src/core/mock_dexterous_hand_controller.cpp

- Package and format — · cpp · mode depends on caller. 42 lines.
- Role mock dexterous hand controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand_gate.hpp](part_075.md#f-7a21853faf3286), [Booster_T2/include/booster_t2/mock_dexterous_hand_controller.hpp](part_075.md#f-91e8d58bde12ab).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_dexterous_hand_controller.hpp"
    2  
    3  #include "booster_t2/dexterous_hand_gate.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  DexterousResult
    8  MockDexterousHandController::execute(
    9      const DexterousRequest& request)
   10  {
   11      DexterousResult result;
   12  
   13      result.command = request.command;
   14      result.backend =
   15          "MockDexterousHandController";
   16  
   17      DexterousHandGate gate;
   18  
   19      result.status =
   20          gate.evaluate(request);
   21  
   22      if (result.status != DexterousStatus::READY)
   23      {
   24          result.reason =
   25              "Dexterous-hand request blocked";
   26  
   27          return result;
   28      }
   29  
   30      result.authorized = true;
   31      result.sent = true;
   32      result.rpc_code = 0;
   33      result.status =
   34          DexterousStatus::SUCCESS;
   35  
   36      result.reason =
   37          "Synthetic ControlDexterousHand success";
   38  
   39      return result;
   40  }
   41  
   42  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_dexterous_hand_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_dexterous_hand_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/dexterous_hand_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | DexterousResult | Statement / continuation | Contributes DexterousResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | MockDexterousHandController::execute( | Call, signature or argument list | Uses MockDexterousHandController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockDexterousHandController::execute |
| 9 | const DexterousRequest& request) | Statement / continuation | Contributes const DexterousRequest& request) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | DexterousResult result; | Statement / continuation | Contributes DexterousResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | result.command = request.command; | Assignment / declaration | Sets or initializes state with result.command = request.command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | "MockDexterousHandController"; | Statement / continuation | Contributes "MockDexterousHandController"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | DexterousHandGate gate; | Statement / continuation | Contributes DexterousHandGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | gate.evaluate(request); | Call, signature or argument list | Uses gate.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.evaluate |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | if (result.status != DexterousStatus::READY) | Branch, loop or handler | Controls the following block with if (result.status != DexterousStatus::READY). | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | "Dexterous-hand request blocked"; | Statement / continuation | Contributes "Dexterous-hand request blocked"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | result.authorized = true; | Assignment / declaration | Sets or initializes state with result.authorized = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | result.sent = true; | Assignment / declaration | Sets or initializes state with result.sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | result.rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | DexterousStatus::SUCCESS; | Statement / continuation | Contributes DexterousStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | "Synthetic ControlDexterousHand success"; | Statement / continuation | Contributes "Synthetic ControlDexterousHand success"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1b7f36109c8d86"></a>

#### 10.1060 Booster_T2/src/core/mock_discovery.cpp

- Package and format — · cpp · mode depends on caller. 84 lines.
- Role mock discovery — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_discovery.hpp](part_075.md#f-a25b2b593a8a94).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_discovery.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  DiscoveryResult MockDiscovery::discover(
    6      const DiscoveryOptions& options)
    7  {
    8      DiscoveryResult result;
    9  
   10      result.backend =
   11          backendName();
   12  
   13      result.started_at_ns =
   14          1000000000ULL;
   15  
   16      if (options.timeout_ms == 0)
   17      {
   18          result.status =
   19              DiscoveryStatus::TIMEOUT;
   20  
   21          result.message =
   22              "Mock discovery timeout";
   23  
   24          result.finished_at_ns =
   25              result.started_at_ns;
   26  
   27          result.duration_ns = 0;
   28  
   29          return result;
   30      }
   31  
   32      result.robot.robot_name =
   33          options.robot_name.empty()
   34              ? "mock_booster_t2"
   35              : options.robot_name;
   36  
   37      result.robot.model =
   38          "T2";
   39  
   40      result.robot.serial_number =
   41          "MOCK-T2-0001";
   42  
   43      result.robot.software_version =
   44          "mock";
   45  
   46      result.robot.sdk_compatible_version =
   47          "1.7.3";
   48  
   49      result.robot.network_interface =
   50          options.network_interface.empty()
   51              ? "mock0"
   52              : options.network_interface;
   53  
   54      result.robot.robot_address =
   55          "mock://booster-t2";
   56  
   57      result.robot.domain_id =
   58          options.domain_id;
   59  
   60      result.robot.valid =
   61          true;
   62  
   63      result.status =
   64          DiscoveryStatus::FOUND;
   65  
   66      result.message =
   67          "Mock Booster T2 discovered";
   68  
   69      result.finished_at_ns =
   70          1200000000ULL;
   71  
   72      result.duration_ns =
   73          result.finished_at_ns -
   74          result.started_at_ns;
   75  
   76      return result;
   77  }
   78  
   79  const char* MockDiscovery::backendName() const
   80  {
   81      return "MockDiscovery";
   82  }
   83  
   84  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | DiscoveryResult MockDiscovery::discover( | Call, signature or argument list | Uses MockDiscovery::discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockDiscovery::discover |
| 6 | const DiscoveryOptions& options) | Statement / continuation | Contributes const DiscoveryOptions& options) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | DiscoveryResult result; | Statement / continuation | Contributes DiscoveryResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | backendName(); | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | result.started_at_ns = | Statement / continuation | Contributes result.started_at_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | if (options.timeout_ms == 0) | Branch, loop or handler | Controls the following block with if (options.timeout_ms == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | DiscoveryStatus::TIMEOUT; | Statement / continuation | Contributes DiscoveryStatus::TIMEOUT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | "Mock discovery timeout"; | Statement / continuation | Contributes "Mock discovery timeout"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | result.finished_at_ns = | Statement / continuation | Contributes result.finished_at_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | result.started_at_ns; | Statement / continuation | Contributes result.started_at_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | result.duration_ns = 0; | Assignment / declaration | Sets or initializes state with result.duration_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | result.robot.robot_name = | Statement / continuation | Contributes result.robot.robot_name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | options.robot_name.empty() | Call, signature or argument list | Uses options.robot_name.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | options.robot_name.empty |
| 34 | ? "mock_booster_t2" | Statement / continuation | Contributes ? "mock_booster_t2" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | : options.robot_name; | Statement / continuation | Contributes : options.robot_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | result.robot.model = | Statement / continuation | Contributes result.robot.model = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "T2"; | Statement / continuation | Contributes "T2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | result.robot.serial_number = | Statement / continuation | Contributes result.robot.serial_number = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | "MOCK-T2-0001"; | Statement / continuation | Contributes "MOCK-T2-0001"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | result.robot.software_version = | Statement / continuation | Contributes result.robot.software_version = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "mock"; | Statement / continuation | Contributes "mock"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | result.robot.sdk_compatible_version = | Statement / continuation | Contributes result.robot.sdk_compatible_version = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "1.7.3"; | Statement / continuation | Contributes "1.7.3"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | result.robot.network_interface = | Statement / continuation | Contributes result.robot.network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | options.network_interface.empty() | Call, signature or argument list | Uses options.network_interface.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | options.network_interface.empty |
| 51 | ? "mock0" | Statement / continuation | Contributes ? "mock0" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | : options.network_interface; | Statement / continuation | Contributes : options.network_interface; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | result.robot.robot_address = | Statement / continuation | Contributes result.robot.robot_address = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "mock://booster-t2"; | Statement / continuation | Contributes "mock://booster-t2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | result.robot.domain_id = | Statement / continuation | Contributes result.robot.domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | options.domain_id; | Statement / continuation | Contributes options.domain_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | result.robot.valid = | Statement / continuation | Contributes result.robot.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | DiscoveryStatus::FOUND; | Statement / continuation | Contributes DiscoveryStatus::FOUND; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | "Mock Booster T2 discovered"; | Statement / continuation | Contributes "Mock Booster T2 discovered"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | result.finished_at_ns = | Statement / continuation | Contributes result.finished_at_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | 1200000000ULL; | Statement / continuation | Contributes 1200000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | result.duration_ns = | Statement / continuation | Contributes result.duration_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | result.finished_at_ns - | Statement / continuation | Contributes result.finished_at_ns - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | result.started_at_ns; | Statement / continuation | Contributes result.started_at_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | const char* MockDiscovery::backendName() const | Call, signature or argument list | Uses MockDiscovery::backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockDiscovery::backendName |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | return "MockDiscovery"; | Control transfer | Executes return "MockDiscovery"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c7c4d9b683680c"></a>

#### 10.1061 Booster_T2/src/core/mock_gripper_controller.cpp

- Package and format — · cpp · mode depends on caller. 40 lines.
- Role mock gripper controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_gate.hpp](part_075.md#f-1ba835fdfabaef), [Booster_T2/include/booster_t2/mock_gripper_controller.hpp](part_075.md#f-5041279cf4097c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_gripper_controller.hpp"
    2  
    3  #include "booster_t2/gripper_gate.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  GripperResult
    8  MockGripperController::execute(
    9      const GripperRequest& request)
   10  {
   11      GripperResult result;
   12  
   13      result.command = request.command;
   14      result.backend = "MockGripperController";
   15  
   16      GripperGate gate;
   17  
   18      result.status =
   19          gate.evaluate(request);
   20  
   21      if (result.status != GripperStatus::READY)
   22      {
   23          result.reason =
   24              "Gripper request blocked by gate";
   25  
   26          return result;
   27      }
   28  
   29      result.authorized = true;
   30      result.sent = true;
   31      result.rpc_code = 0;
   32      result.status = GripperStatus::SUCCESS;
   33  
   34      result.reason =
   35          "Synthetic ControlGripper success";
   36  
   37      return result;
   38  }
   39  
   40  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_gripper_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_gripper_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gripper_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | GripperResult | Statement / continuation | Contributes GripperResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | MockGripperController::execute( | Call, signature or argument list | Uses MockGripperController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockGripperController::execute |
| 9 | const GripperRequest& request) | Statement / continuation | Contributes const GripperRequest& request) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | GripperResult result; | Statement / continuation | Contributes GripperResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | result.command = request.command; | Assignment / declaration | Sets or initializes state with result.command = request.command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | result.backend = "MockGripperController"; | Assignment / declaration | Sets or initializes state with result.backend = "MockGripperController";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | GripperGate gate; | Statement / continuation | Contributes GripperGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | gate.evaluate(request); | Call, signature or argument list | Uses gate.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.evaluate |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | if (result.status != GripperStatus::READY) | Branch, loop or handler | Controls the following block with if (result.status != GripperStatus::READY). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | "Gripper request blocked by gate"; | Statement / continuation | Contributes "Gripper request blocked by gate"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | result.authorized = true; | Assignment / declaration | Sets or initializes state with result.authorized = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | result.sent = true; | Assignment / declaration | Sets or initializes state with result.sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | result.rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | result.status = GripperStatus::SUCCESS; | Assignment / declaration | Sets or initializes state with result.status = GripperStatus::SUCCESS;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | "Synthetic ControlGripper success"; | Statement / continuation | Contributes "Synthetic ControlGripper success"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-df0ed54d0a0d0f"></a>

#### 10.1062 Booster_T2/src/core/mock_head_controller.cpp

- Package and format — · cpp · mode depends on caller. 79 lines.
- Role mock head controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control_gate.hpp](part_075.md#f-194db26c6f402f), [Booster_T2/include/booster_t2/head_control_validator.hpp](part_075.md#f-e17a386501c874), [Booster_T2/include/booster_t2/mock_head_controller.hpp](part_075.md#f-2eb002f196484c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_head_controller.hpp"
    2  
    3  #include "booster_t2/head_control_gate.hpp"
    4  #include "booster_t2/head_control_validator.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  HeadCommandResult
    9  MockHeadController::execute(
   10      const HeadCommandRequest& request) const
   11  {
   12      HeadCommandResult result;
   13  
   14      result.type =
   15          request.type;
   16  
   17      result.requested_pitch_rad =
   18          request.pitch_rad;
   19  
   20      result.requested_yaw_rad =
   21          request.yaw_rad;
   22  
   23      result.requested_time_millis =
   24          request.time_millis;
   25  
   26      result.requested_pitch_direction =
   27          request.pitch_direction;
   28  
   29      result.requested_yaw_direction =
   30          request.yaw_direction;
   31  
   32      result.backend =
   33          "MockHeadController";
   34  
   35      HeadControlValidator validator;
   36  
   37      const auto validation =
   38          validator.validate(request);
   39  
   40      if (!validation.overall_valid)
   41      {
   42          result.status =
   43              HeadCommandStatus::INVALID_REQUEST;
   44  
   45          result.message =
   46              validation.message;
   47  
   48          return result;
   49      }
   50  
   51      HeadControlGate gate;
   52  
   53      result.command_authorized =
   54          gate.authorized(request);
   55  
   56      if (!result.command_authorized)
   57      {
   58          result.status =
   59              HeadCommandStatus::BLOCKED;
   60  
   61          result.message =
   62              "Head command blocked";
   63  
   64          return result;
   65      }
   66  
   67      result.command_sent = true;
   68      result.rpc_code = 0;
   69  
   70      result.status =
   71          HeadCommandStatus::SUCCESS;
   72  
   73      result.message =
   74          "Synthetic head command completed";
   75  
   76      return result;
   77  }
   78  
   79  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_head_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_head_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/head_control_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/head_control_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | HeadCommandResult | Statement / continuation | Contributes HeadCommandResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | MockHeadController::execute( | Call, signature or argument list | Uses MockHeadController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockHeadController::execute |
| 10 | const HeadCommandRequest& request) const | Statement / continuation | Contributes const HeadCommandRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | HeadCommandResult result; | Statement / continuation | Contributes HeadCommandResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | result.type = | Statement / continuation | Contributes result.type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request.type; | Statement / continuation | Contributes request.type; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | result.requested_pitch_rad = | Statement / continuation | Contributes result.requested_pitch_rad = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | request.pitch_rad; | Statement / continuation | Contributes request.pitch_rad; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.requested_yaw_rad = | Statement / continuation | Contributes result.requested_yaw_rad = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | request.yaw_rad; | Statement / continuation | Contributes request.yaw_rad; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | result.requested_time_millis = | Statement / continuation | Contributes result.requested_time_millis = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | request.time_millis; | Statement / continuation | Contributes request.time_millis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | result.requested_pitch_direction = | Statement / continuation | Contributes result.requested_pitch_direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | request.pitch_direction; | Statement / continuation | Contributes request.pitch_direction; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | result.requested_yaw_direction = | Statement / continuation | Contributes result.requested_yaw_direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | request.yaw_direction; | Statement / continuation | Contributes request.yaw_direction; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | "MockHeadController"; | Statement / continuation | Contributes "MockHeadController"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | HeadControlValidator validator; | Statement / continuation | Contributes HeadControlValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | validator.validate(request); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | HeadCommandStatus::INVALID_REQUEST; | Statement / continuation | Contributes HeadCommandStatus::INVALID_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | validation.message; | Statement / continuation | Contributes validation.message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | HeadControlGate gate; | Statement / continuation | Contributes HeadControlGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | result.command_authorized = | Statement / continuation | Contributes result.command_authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | gate.authorized(request); | Call, signature or argument list | Uses gate.authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.authorized |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | if (!result.command_authorized) | Branch, loop or handler | Controls the following block with if (!result.command_authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | HeadCommandStatus::BLOCKED; | Statement / continuation | Contributes HeadCommandStatus::BLOCKED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "Head command blocked"; | Statement / continuation | Contributes "Head command blocked"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | result.command_sent = true; | Assignment / declaration | Sets or initializes state with result.command_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | result.rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | HeadCommandStatus::SUCCESS; | Statement / continuation | Contributes HeadCommandStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "Synthetic head command completed"; | Statement / continuation | Contributes "Synthetic head command completed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-016d497959839b"></a>

#### 10.1063 Booster_T2/src/core/mock_imu_source.cpp

- Package and format — · cpp · mode depends on caller. 54 lines.
- Role mock imu source — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_imu_source.hpp](part_075.md#f-727c4b26d2b99e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_imu_source.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  ImuSample MockImuSource::read()
    6  {
    7      ImuSample sample;
    8  
    9      sample.connected = true;
   10  
   11      sample.valid = true;
   12  
   13      sample.timestamp_ns =
   14          1000000000ULL;
   15  
   16      sample.sequence = 1;
   17  
   18      sample.rpy =
   19      {
   20          0.01,
   21          -0.02,
   22          0.03
   23      };
   24  
   25      sample.gyro =
   26      {
   27          0.02,
   28          -0.01,
   29          0.03
   30      };
   31  
   32      sample.acc =
   33      {
   34          0.10,
   35          -0.20,
   36          9.79
   37      };
   38  
   39      sample.source =
   40          backendName();
   41  
   42      sample.message =
   43          "Synthetic IMU sample for offline testing";
   44  
   45      return sample;
   46  }
   47  
   48  const char*
   49  MockImuSource::backendName() const
   50  {
   51      return "MockImuSource";
   52  }
   53  
   54  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_imu_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_imu_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | ImuSample MockImuSource::read() | Call, signature or argument list | Uses MockImuSource::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockImuSource::read |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | ImuSample sample; | Statement / continuation | Contributes ImuSample sample; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | sample.connected = true; | Assignment / declaration | Sets or initializes state with sample.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | sample.valid = true; | Assignment / declaration | Sets or initializes state with sample.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | sample.timestamp_ns = | Statement / continuation | Contributes sample.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | sample.sequence = 1; | Assignment / declaration | Sets or initializes state with sample.sequence = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | sample.rpy = | Statement / continuation | Contributes sample.rpy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | 0.01, | Statement / continuation | Contributes 0.01, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | -0.02, | Statement / continuation | Contributes -0.02, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | 0.03 | Statement / continuation | Contributes 0.03 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | sample.gyro = | Statement / continuation | Contributes sample.gyro = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | 0.02, | Statement / continuation | Contributes 0.02, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | -0.01, | Statement / continuation | Contributes -0.01, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | 0.03 | Statement / continuation | Contributes 0.03 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | sample.acc = | Statement / continuation | Contributes sample.acc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | 0.10, | Statement / continuation | Contributes 0.10, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | -0.20, | Statement / continuation | Contributes -0.20, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | 9.79 | Statement / continuation | Contributes 9.79 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | backendName(); | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "Synthetic IMU sample for offline testing"; | Statement / continuation | Contributes "Synthetic IMU sample for offline testing"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | MockImuSource::backendName() const | Call, signature or argument list | Uses MockImuSource::backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockImuSource::backendName |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | return "MockImuSource"; | Control transfer | Executes return "MockImuSource"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5286db521dd20c"></a>

#### 10.1064 Booster_T2/src/core/mock_lateral_motion_controller.cpp

- Package and format — · cpp · mode depends on caller. 102 lines.
- Role mock lateral motion controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_gate.hpp](part_075.md#f-a8456b10977b97), [Booster_T2/include/booster_t2/lateral_motion_validator.hpp](part_075.md#f-51cee108aba957), [Booster_T2/include/booster_t2/mock_lateral_motion_controller.hpp](part_075.md#f-ce32e6818ccace).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_lateral_motion_controller.hpp"
    2  
    3  #include "booster_t2/lateral_motion_gate.hpp"
    4  #include "booster_t2/lateral_motion_validator.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  LateralMotionResult
    9  MockLateralMotionController::execute(
   10      const LateralMotionRequest& request) const
   11  {
   12      LateralMotionResult result;
   13  
   14      result.direction =
   15          request.direction;
   16  
   17      result.requested_speed_mps =
   18          request.speed_mps;
   19  
   20      result.duration_ms =
   21          request.duration_ms;
   22  
   23      result.backend =
   24          "MockLateralMotionController";
   25  
   26      LateralMotionValidator validator;
   27  
   28      const auto validation =
   29          validator.validate(request);
   30  
   31      if (!validation.overall_valid)
   32      {
   33          result.status =
   34              LateralMotionStatus::INVALID_REQUEST;
   35  
   36          result.message =
   37              validation.message;
   38  
   39          return result;
   40      }
   41  
   42      LateralMotionGate gate;
   43  
   44      result.command_authorized =
   45          gate.authorized(request);
   46  
   47      if (!result.command_authorized)
   48      {
   49          result.status =
   50              LateralMotionStatus::BLOCKED;
   51  
   52          result.message =
   53              "Lateral command blocked";
   54  
   55          return result;
   56      }
   57  
   58      /*
   59       * Development convention:
   60       *
   61       * positive vy -> LEFT
   62       * negative vy -> RIGHT
   63       *
   64       * Must be physically confirmed on T2.
   65       */
   66      if (
   67          request.direction ==
   68          LateralDirection::LEFT)
   69      {
   70          result.commanded_vy_mps =
   71              request.speed_mps;
   72      }
   73      else if (
   74          request.direction ==
   75          LateralDirection::RIGHT)
   76      {
   77          result.commanded_vy_mps =
   78              -request.speed_mps;
   79      }
   80      else
   81      {
   82          result.commanded_vy_mps =
   83              0.0F;
   84      }
   85  
   86      result.walking_mode_rpc_code = 0;
   87      result.move_rpc_code = 0;
   88      result.stop_rpc_code = 0;
   89  
   90      result.command_sent = true;
   91      result.stop_sent = true;
   92  
   93      result.status =
   94          LateralMotionStatus::SUCCESS;
   95  
   96      result.message =
   97          "Synthetic lateral motion completed";
   98  
   99      return result;
  100  }
  101  
  102  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_lateral_motion_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_lateral_motion_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/lateral_motion_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/lateral_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | LateralMotionResult | Statement / continuation | Contributes LateralMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | MockLateralMotionController::execute( | Call, signature or argument list | Uses MockLateralMotionController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockLateralMotionController::execute |
| 10 | const LateralMotionRequest& request) const | Statement / continuation | Contributes const LateralMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | LateralMotionResult result; | Statement / continuation | Contributes LateralMotionResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | result.direction = | Statement / continuation | Contributes result.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request.direction; | Statement / continuation | Contributes request.direction; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | result.requested_speed_mps = | Statement / continuation | Contributes result.requested_speed_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | request.speed_mps; | Statement / continuation | Contributes request.speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.duration_ms = | Statement / continuation | Contributes result.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | request.duration_ms; | Statement / continuation | Contributes request.duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | "MockLateralMotionController"; | Statement / continuation | Contributes "MockLateralMotionController"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | LateralMotionValidator validator; | Statement / continuation | Contributes LateralMotionValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | validator.validate(request); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | LateralMotionStatus::INVALID_REQUEST; | Statement / continuation | Contributes LateralMotionStatus::INVALID_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | validation.message; | Statement / continuation | Contributes validation.message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | LateralMotionGate gate; | Statement / continuation | Contributes LateralMotionGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | result.command_authorized = | Statement / continuation | Contributes result.command_authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | gate.authorized(request); | Call, signature or argument list | Uses gate.authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.authorized |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | if (!result.command_authorized) | Branch, loop or handler | Controls the following block with if (!result.command_authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | LateralMotionStatus::BLOCKED; | Statement / continuation | Contributes LateralMotionStatus::BLOCKED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "Lateral command blocked"; | Statement / continuation | Contributes "Lateral command blocked"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | * Development convention: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | * positive vy -&gt; LEFT | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | * negative vy -&gt; RIGHT | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | * Must be physically confirmed on T2. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | LateralDirection::LEFT) | Statement / continuation | Contributes LateralDirection::LEFT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | result.commanded_vy_mps = | Statement / continuation | Contributes result.commanded_vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | request.speed_mps; | Statement / continuation | Contributes request.speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | LateralDirection::RIGHT) | Statement / continuation | Contributes LateralDirection::RIGHT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | result.commanded_vy_mps = | Statement / continuation | Contributes result.commanded_vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | -request.speed_mps; | Statement / continuation | Contributes -request.speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | result.commanded_vy_mps = | Statement / continuation | Contributes result.commanded_vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | 0.0F; | Statement / continuation | Contributes 0.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | result.walking_mode_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.walking_mode_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | result.move_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.move_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | result.stop_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.stop_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | result.command_sent = true; | Assignment / declaration | Sets or initializes state with result.command_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | result.stop_sent = true; | Assignment / declaration | Sets or initializes state with result.stop_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | LateralMotionStatus::SUCCESS; | Statement / continuation | Contributes LateralMotionStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | "Synthetic lateral motion completed"; | Statement / continuation | Contributes "Synthetic lateral motion completed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-80d134829f7abe"></a>

#### 10.1065 Booster_T2/src/core/mock_linear_motion_controller.cpp

- Package and format — · cpp · mode depends on caller. 94 lines.
- Role mock linear motion controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion_gate.hpp](part_075.md#f-3cc2e0d298cc97), [Booster_T2/include/booster_t2/linear_motion_validator.hpp](part_075.md#f-154adfab525797), [Booster_T2/include/booster_t2/mock_linear_motion_controller.hpp](part_075.md#f-59fddc90554423).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_linear_motion_controller.hpp"
    2  
    3  #include "booster_t2/linear_motion_gate.hpp"
    4  #include "booster_t2/linear_motion_validator.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  LinearMotionResult
    9  MockLinearMotionController::execute(
   10      const LinearMotionRequest& request) const
   11  {
   12      LinearMotionResult result;
   13  
   14      result.direction =
   15          request.direction;
   16  
   17      result.requested_speed_mps =
   18          request.speed_mps;
   19  
   20      result.duration_ms =
   21          request.duration_ms;
   22  
   23      result.backend =
   24          "MockLinearMotionController";
   25  
   26      LinearMotionValidator validator;
   27  
   28      const auto validation =
   29          validator.validate(request);
   30  
   31      if (!validation.overall_valid)
   32      {
   33          result.status =
   34              LinearMotionStatus::INVALID_REQUEST;
   35  
   36          result.message =
   37              validation.message;
   38  
   39          return result;
   40      }
   41  
   42      LinearMotionGate gate;
   43  
   44      result.command_authorized =
   45          gate.authorized(request);
   46  
   47      if (!result.command_authorized)
   48      {
   49          result.status =
   50              LinearMotionStatus::BLOCKED;
   51  
   52          result.message =
   53              "Linear motion command blocked";
   54  
   55          return result;
   56      }
   57  
   58      if (
   59          request.direction ==
   60          LinearMotionDirection::FORWARD)
   61      {
   62          result.commanded_vx_mps =
   63              request.speed_mps;
   64      }
   65      else if (
   66          request.direction ==
   67          LinearMotionDirection::BACKWARD)
   68      {
   69          result.commanded_vx_mps =
   70              -request.speed_mps;
   71      }
   72      else
   73      {
   74          result.commanded_vx_mps =
   75              0.0F;
   76      }
   77  
   78      result.walking_mode_rpc_code = 0;
   79      result.move_rpc_code = 0;
   80      result.stop_rpc_code = 0;
   81  
   82      result.command_sent = true;
   83      result.stop_sent = true;
   84  
   85      result.status =
   86          LinearMotionStatus::SUCCESS;
   87  
   88      result.message =
   89          "Synthetic linear locomotion completed";
   90  
   91      return result;
   92  }
   93  
   94  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_linear_motion_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_linear_motion_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/linear_motion_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/linear_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | LinearMotionResult | Statement / continuation | Contributes LinearMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | MockLinearMotionController::execute( | Call, signature or argument list | Uses MockLinearMotionController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockLinearMotionController::execute |
| 10 | const LinearMotionRequest& request) const | Statement / continuation | Contributes const LinearMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | LinearMotionResult result; | Statement / continuation | Contributes LinearMotionResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | result.direction = | Statement / continuation | Contributes result.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request.direction; | Statement / continuation | Contributes request.direction; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | result.requested_speed_mps = | Statement / continuation | Contributes result.requested_speed_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | request.speed_mps; | Statement / continuation | Contributes request.speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.duration_ms = | Statement / continuation | Contributes result.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | request.duration_ms; | Statement / continuation | Contributes request.duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | "MockLinearMotionController"; | Statement / continuation | Contributes "MockLinearMotionController"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | LinearMotionValidator validator; | Statement / continuation | Contributes LinearMotionValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | validator.validate(request); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | LinearMotionStatus::INVALID_REQUEST; | Statement / continuation | Contributes LinearMotionStatus::INVALID_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | validation.message; | Statement / continuation | Contributes validation.message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | LinearMotionGate gate; | Statement / continuation | Contributes LinearMotionGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | result.command_authorized = | Statement / continuation | Contributes result.command_authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | gate.authorized(request); | Call, signature or argument list | Uses gate.authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.authorized |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | if (!result.command_authorized) | Branch, loop or handler | Controls the following block with if (!result.command_authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | LinearMotionStatus::BLOCKED; | Statement / continuation | Contributes LinearMotionStatus::BLOCKED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "Linear motion command blocked"; | Statement / continuation | Contributes "Linear motion command blocked"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | LinearMotionDirection::FORWARD) | Statement / continuation | Contributes LinearMotionDirection::FORWARD) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | result.commanded_vx_mps = | Statement / continuation | Contributes result.commanded_vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | request.speed_mps; | Statement / continuation | Contributes request.speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 66 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | LinearMotionDirection::BACKWARD) | Statement / continuation | Contributes LinearMotionDirection::BACKWARD) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | result.commanded_vx_mps = | Statement / continuation | Contributes result.commanded_vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | -request.speed_mps; | Statement / continuation | Contributes -request.speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | result.commanded_vx_mps = | Statement / continuation | Contributes result.commanded_vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | 0.0F; | Statement / continuation | Contributes 0.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | result.walking_mode_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.walking_mode_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | result.move_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.move_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | result.stop_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.stop_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | result.command_sent = true; | Assignment / declaration | Sets or initializes state with result.command_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | result.stop_sent = true; | Assignment / declaration | Sets or initializes state with result.stop_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | LinearMotionStatus::SUCCESS; | Statement / continuation | Contributes LinearMotionStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | "Synthetic linear locomotion completed"; | Statement / continuation | Contributes "Synthetic linear locomotion completed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a11ab5a1732179"></a>

#### 10.1066 Booster_T2/src/core/mock_low_level_state_source.cpp

- Package and format — · cpp · mode depends on caller. 77 lines.
- Role mock low level state source — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_low_level_state_source.hpp](part_075.md#f-a603a55558b738).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_low_level_state_source.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  LowLevelStateSnapshot
    6  MockLowLevelStateSource::read()
    7  {
    8      LowLevelStateSnapshot state;
    9  
   10      state.connected = true;
   11  
   12      state.valid = true;
   13  
   14      state.timestamp_ns =
   15          1000000000ULL;
   16  
   17      state.sequence = 1;
   18  
   19      state.source =
   20          backendName();
   21  
   22      state.message =
   23          "Synthetic LowState for offline testing";
   24  
   25      state.imu.valid = true;
   26  
   27      state.imu.rpy =
   28      {
   29          0.01,
   30          -0.02,
   31          0.03
   32      };
   33  
   34      state.imu.gyro =
   35      {
   36          0.10,
   37          0.20,
   38          0.30
   39      };
   40  
   41      state.imu.acc =
   42      {
   43          0.0,
   44          0.0,
   45          9.81
   46      };
   47  
   48      /*
   49       * Synthetic counts only.
   50       *
   51       * These are NOT claims about actual Booster T2
   52       * serial/parallel motor counts.
   53       */
   54  
   55      state.serial_motors =
   56      {
   57          {0.10, 0.01, 1.1, true},
   58          {0.20, 0.02, 1.2, true},
   59          {0.30, 0.03, 1.3, true}
   60      };
   61  
   62      state.parallel_motors =
   63      {
   64          {0.40, 0.04, 2.1, true},
   65          {0.50, 0.05, 2.2, true}
   66      };
   67  
   68      return state;
   69  }
   70  
   71  const char*
   72  MockLowLevelStateSource::backendName() const
   73  {
   74      return "MockLowLevelStateSource";
   75  }
   76  
   77  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_low_level_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_low_level_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | LowLevelStateSnapshot | Statement / continuation | Contributes LowLevelStateSnapshot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | MockLowLevelStateSource::read() | Call, signature or argument list | Uses MockLowLevelStateSource::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockLowLevelStateSource::read |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | LowLevelStateSnapshot state; | Statement / continuation | Contributes LowLevelStateSnapshot state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | state.connected = true; | Assignment / declaration | Sets or initializes state with state.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | state.valid = true; | Assignment / declaration | Sets or initializes state with state.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | state.timestamp_ns = | Statement / continuation | Contributes state.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | state.sequence = 1; | Assignment / declaration | Sets or initializes state with state.sequence = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | state.source = | Statement / continuation | Contributes state.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | backendName(); | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | state.message = | Statement / continuation | Contributes state.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | "Synthetic LowState for offline testing"; | Statement / continuation | Contributes "Synthetic LowState for offline testing"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | state.imu.valid = true; | Assignment / declaration | Sets or initializes state with state.imu.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | state.imu.rpy = | Statement / continuation | Contributes state.imu.rpy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | 0.01, | Statement / continuation | Contributes 0.01, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | -0.02, | Statement / continuation | Contributes -0.02, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | 0.03 | Statement / continuation | Contributes 0.03 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | state.imu.gyro = | Statement / continuation | Contributes state.imu.gyro = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | 0.10, | Statement / continuation | Contributes 0.10, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | 0.20, | Statement / continuation | Contributes 0.20, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | 0.30 | Statement / continuation | Contributes 0.30 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | state.imu.acc = | Statement / continuation | Contributes state.imu.acc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | 9.81 | Statement / continuation | Contributes 9.81 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | * Synthetic counts only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | * These are NOT claims about actual Booster T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | * serial/parallel motor counts. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | state.serial_motors = | Statement / continuation | Contributes state.serial_motors = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | {0.10, 0.01, 1.1, true}, | Statement / continuation | Contributes {0.10, 0.01, 1.1, true}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | {0.20, 0.02, 1.2, true}, | Statement / continuation | Contributes {0.20, 0.02, 1.2, true}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | {0.30, 0.03, 1.3, true} | Statement / continuation | Contributes {0.30, 0.03, 1.3, true} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | state.parallel_motors = | Statement / continuation | Contributes state.parallel_motors = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | {0.40, 0.04, 2.1, true}, | Statement / continuation | Contributes {0.40, 0.04, 2.1, true}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | {0.50, 0.05, 2.2, true} | Statement / continuation | Contributes {0.50, 0.05, 2.2, true} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return state; | Control transfer | Executes return state; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | MockLowLevelStateSource::backendName() const | Call, signature or argument list | Uses MockLowLevelStateSource::backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockLowLevelStateSource::backendName |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | return "MockLowLevelStateSource"; | Control transfer | Executes return "MockLowLevelStateSource"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a576fc88215c9f"></a>

#### 10.1067 Booster_T2/src/core/mock_mode_status_provider.cpp

- Package and format — · cpp · mode depends on caller. 50 lines.
- Role mock mode status provider — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_mode_status_provider.hpp](part_076.md#f-68a1e048b333d1).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_mode_status_provider.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  RobotModeStatus MockModeStatusProvider::query()
    6  {
    7      RobotModeStatus result;
    8  
    9      result.query_state =
   10          ModeStatusQueryState::OK;
   11  
   12      /*
   13       * Mock values are synthetic application-test values.
   14       *
   15       * They must not be treated as measured physical T2 state.
   16       */
   17  
   18      result.current_mode = 2;
   19  
   20      result.current_body_control = 0;
   21  
   22      result.current_actions =
   23      {
   24          0
   25      };
   26  
   27      result.mode_valid = true;
   28  
   29      result.status_valid = true;
   30  
   31      result.connected = true;
   32  
   33      result.timestamp_ns =
   34          1000000000ULL;
   35  
   36      result.source =
   37          backendName();
   38  
   39      result.message =
   40          "Mock robot mode/status";
   41  
   42      return result;
   43  }
   44  
   45  const char* MockModeStatusProvider::backendName() const
   46  {
   47      return "MockModeStatusProvider";
   48  }
   49  
   50  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_mode_status_provider.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_mode_status_provider.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | RobotModeStatus MockModeStatusProvider::query() | Call, signature or argument list | Uses MockModeStatusProvider::query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockModeStatusProvider::query |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | RobotModeStatus result; | Statement / continuation | Contributes RobotModeStatus result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | result.query_state = | Statement / continuation | Contributes result.query_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ModeStatusQueryState::OK; | Statement / continuation | Contributes ModeStatusQueryState::OK; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * Mock values are synthetic application-test values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | * They must not be treated as measured physical T2 state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | result.current_mode = 2; | Assignment / declaration | Sets or initializes state with result.current_mode = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.current_body_control = 0; | Assignment / declaration | Sets or initializes state with result.current_body_control = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | result.current_actions = | Statement / continuation | Contributes result.current_actions = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | 0 | Statement / continuation | Contributes 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | result.mode_valid = true; | Assignment / declaration | Sets or initializes state with result.mode_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | result.status_valid = true; | Assignment / declaration | Sets or initializes state with result.status_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | result.connected = true; | Assignment / declaration | Sets or initializes state with result.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | result.timestamp_ns = | Statement / continuation | Contributes result.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | result.source = | Statement / continuation | Contributes result.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | backendName(); | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "Mock robot mode/status"; | Statement / continuation | Contributes "Mock robot mode/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | const char* MockModeStatusProvider::backendName() const | Call, signature or argument list | Uses MockModeStatusProvider::backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockModeStatusProvider::backendName |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | return "MockModeStatusProvider"; | Control transfer | Executes return "MockModeStatusProvider"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c9100b6cf8d968"></a>

#### 10.1068 Booster_T2/src/core/mock_odometry_source.cpp

- Package and format — · cpp · mode depends on caller. 39 lines.
- Role mock odometry source — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_odometry_source.hpp](part_076.md#f-fd08337e33358b).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_odometry_source.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  OdometrySample MockOdometrySource::read()
    6  {
    7      OdometrySample sample;
    8  
    9      sample.x = 1.25;
   10  
   11      sample.y = -0.50;
   12  
   13      sample.theta = 0.35;
   14  
   15      sample.valid = true;
   16  
   17      sample.connected = true;
   18  
   19      sample.timestamp_ns =
   20          1000000000ULL;
   21  
   22      sample.sequence = 1;
   23  
   24      sample.source =
   25          backendName();
   26  
   27      sample.message =
   28          "Synthetic odometry sample for offline testing";
   29  
   30      return sample;
   31  }
   32  
   33  const char*
   34  MockOdometrySource::backendName() const
   35  {
   36      return "MockOdometrySource";
   37  }
   38  
   39  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_odometry_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_odometry_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | OdometrySample MockOdometrySource::read() | Call, signature or argument list | Uses MockOdometrySource::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockOdometrySource::read |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | OdometrySample sample; | Statement / continuation | Contributes OdometrySample sample; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | sample.x = 1.25; | Assignment / declaration | Sets or initializes state with sample.x = 1.25;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | sample.y = -0.50; | Assignment / declaration | Sets or initializes state with sample.y = -0.50;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | sample.theta = 0.35; | Assignment / declaration | Sets or initializes state with sample.theta = 0.35;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | sample.valid = true; | Assignment / declaration | Sets or initializes state with sample.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | sample.connected = true; | Assignment / declaration | Sets or initializes state with sample.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | sample.timestamp_ns = | Statement / continuation | Contributes sample.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | sample.sequence = 1; | Assignment / declaration | Sets or initializes state with sample.sequence = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | backendName(); | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | "Synthetic odometry sample for offline testing"; | Statement / continuation | Contributes "Synthetic odometry sample for offline testing"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | MockOdometrySource::backendName() const | Call, signature or argument list | Uses MockOdometrySource::backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockOdometrySource::backendName |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | return "MockOdometrySource"; | Control transfer | Executes return "MockOdometrySource"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-341448b4c17ae3"></a>

#### 10.1069 Booster_T2/src/core/mock_omni_motion_controller.cpp

- Package and format — · cpp · mode depends on caller. 87 lines.
- Role mock omni motion controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_omni_motion_controller.hpp](part_076.md#f-b59e37944893d5), [Booster_T2/include/booster_t2/omni_motion_gate.hpp](part_076.md#f-e934d4511f5cad), [Booster_T2/include/booster_t2/omni_motion_validator.hpp](part_076.md#f-cfc0fe5b6d0681).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_omni_motion_controller.hpp"
    2  
    3  #include "booster_t2/omni_motion_gate.hpp"
    4  #include "booster_t2/omni_motion_validator.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  OmniMotionResult
    9  MockOmniMotionController::execute(
   10      const OmniMotionRequest& request) const
   11  {
   12      OmniMotionResult result;
   13  
   14      result.requested_vx_mps =
   15          request.vx_mps;
   16  
   17      result.requested_vy_mps =
   18          request.vy_mps;
   19  
   20      result.requested_vyaw_rad_s =
   21          request.vyaw_rad_s;
   22  
   23      result.duration_ms =
   24          request.duration_ms;
   25  
   26      result.backend =
   27          "MockOmniMotionController";
   28  
   29      OmniMotionValidator validator;
   30  
   31      const auto validation =
   32          validator.validate(request);
   33  
   34      if (!validation.overall_valid)
   35      {
   36          result.status =
   37              OmniMotionStatus::INVALID_REQUEST;
   38  
   39          result.message =
   40              validation.message;
   41  
   42          return result;
   43      }
   44  
   45      OmniMotionGate gate;
   46  
   47      result.command_authorized =
   48          gate.authorized(request);
   49  
   50      if (!result.command_authorized)
   51      {
   52          result.status =
   53              OmniMotionStatus::BLOCKED;
   54  
   55          result.message =
   56              "Omnidirectional command blocked";
   57  
   58          return result;
   59      }
   60  
   61      result.commanded_vx_mps =
   62          request.vx_mps;
   63  
   64      result.commanded_vy_mps =
   65          request.vy_mps;
   66  
   67      result.commanded_vyaw_rad_s =
   68          request.vyaw_rad_s;
   69  
   70      result.walking_mode_rpc_code = 0;
   71      result.move_rpc_code = 0;
   72      result.stop_rpc_code = 0;
   73      result.prepare_mode_rpc_code = 0;
   74  
   75      result.command_sent = true;
   76      result.stop_sent = true;
   77  
   78      result.status =
   79          OmniMotionStatus::SUCCESS;
   80  
   81      result.message =
   82          "Synthetic omnidirectional motion completed";
   83  
   84      return result;
   85  }
   86  
   87  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_omni_motion_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_omni_motion_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/omni_motion_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/omni_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | OmniMotionResult | Statement / continuation | Contributes OmniMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | MockOmniMotionController::execute( | Call, signature or argument list | Uses MockOmniMotionController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockOmniMotionController::execute |
| 10 | const OmniMotionRequest& request) const | Statement / continuation | Contributes const OmniMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | OmniMotionResult result; | Statement / continuation | Contributes OmniMotionResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | result.requested_vx_mps = | Statement / continuation | Contributes result.requested_vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request.vx_mps; | Statement / continuation | Contributes request.vx_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | result.requested_vy_mps = | Statement / continuation | Contributes result.requested_vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | request.vy_mps; | Statement / continuation | Contributes request.vy_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.requested_vyaw_rad_s = | Statement / continuation | Contributes result.requested_vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | request.vyaw_rad_s; | Statement / continuation | Contributes request.vyaw_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | result.duration_ms = | Statement / continuation | Contributes result.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | request.duration_ms; | Statement / continuation | Contributes request.duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | "MockOmniMotionController"; | Statement / continuation | Contributes "MockOmniMotionController"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | OmniMotionValidator validator; | Statement / continuation | Contributes OmniMotionValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | validator.validate(request); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | OmniMotionStatus::INVALID_REQUEST; | Statement / continuation | Contributes OmniMotionStatus::INVALID_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | validation.message; | Statement / continuation | Contributes validation.message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | OmniMotionGate gate; | Statement / continuation | Contributes OmniMotionGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | result.command_authorized = | Statement / continuation | Contributes result.command_authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | gate.authorized(request); | Call, signature or argument list | Uses gate.authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.authorized |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | if (!result.command_authorized) | Branch, loop or handler | Controls the following block with if (!result.command_authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | OmniMotionStatus::BLOCKED; | Statement / continuation | Contributes OmniMotionStatus::BLOCKED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "Omnidirectional command blocked"; | Statement / continuation | Contributes "Omnidirectional command blocked"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | result.commanded_vx_mps = | Statement / continuation | Contributes result.commanded_vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | request.vx_mps; | Statement / continuation | Contributes request.vx_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | result.commanded_vy_mps = | Statement / continuation | Contributes result.commanded_vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | request.vy_mps; | Statement / continuation | Contributes request.vy_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | result.commanded_vyaw_rad_s = | Statement / continuation | Contributes result.commanded_vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | request.vyaw_rad_s; | Statement / continuation | Contributes request.vyaw_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | result.walking_mode_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.walking_mode_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | result.move_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.move_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | result.stop_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.stop_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | result.prepare_mode_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.prepare_mode_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | result.command_sent = true; | Assignment / declaration | Sets or initializes state with result.command_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | result.stop_sent = true; | Assignment / declaration | Sets or initializes state with result.stop_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | OmniMotionStatus::SUCCESS; | Statement / continuation | Contributes OmniMotionStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | "Synthetic omnidirectional motion completed"; | Statement / continuation | Contributes "Synthetic omnidirectional motion completed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1ae75348318b4a"></a>

#### 10.1070 Booster_T2/src/core/mock_posture_controller.cpp

- Package and format — · cpp · mode depends on caller. 71 lines.
- Role mock posture controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_posture_controller.hpp](part_076.md#f-a7d7472c1731f4), [Booster_T2/include/booster_t2/posture_gate.hpp](part_076.md#f-e5f5c22601e879).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_posture_controller.hpp"
    2  
    3  #include "booster_t2/posture_gate.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  PostureCommandResult
    8  MockPostureController::execute(
    9      const PostureCommandRequest& request) const
   10  {
   11      PostureCommandResult result;
   12  
   13      result.command =
   14          request.command;
   15  
   16      result.backend =
   17          "MockPostureController";
   18  
   19      PostureGate gate;
   20  
   21      result.command_authorized =
   22          gate.authorized(request);
   23  
   24      if (!result.command_authorized)
   25      {
   26          result.status =
   27              PostureCommandStatus::BLOCKED;
   28  
   29          result.command_sent = false;
   30  
   31          result.message =
   32              "Posture command blocked by command gate";
   33  
   34          return result;
   35      }
   36  
   37      result.command_sent = true;
   38  
   39      result.rpc_code = 0;
   40  
   41      if (
   42          request.command ==
   43          PostureCommand::ENTER_PREPARE)
   44      {
   45          result.mode_before = 2;
   46          result.mode_after = 1;
   47  
   48          result.body_control_before = 3;
   49          result.body_control_after = 2;
   50      }
   51      else if (
   52          request.command ==
   53          PostureCommand::GET_UP)
   54      {
   55          result.mode_before = 1;
   56          result.mode_after = 1;
   57  
   58          result.body_control_before = 7;
   59          result.body_control_after = 2;
   60      }
   61  
   62      result.status =
   63          PostureCommandStatus::SUCCESS;
   64  
   65      result.message =
   66          "Synthetic posture command completed";
   67  
   68      return result;
   69  }
   70  
   71  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_posture_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_posture_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/posture_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | PostureCommandResult | Statement / continuation | Contributes PostureCommandResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | MockPostureController::execute( | Call, signature or argument list | Uses MockPostureController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockPostureController::execute |
| 9 | const PostureCommandRequest& request) const | Statement / continuation | Contributes const PostureCommandRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | PostureCommandResult result; | Statement / continuation | Contributes PostureCommandResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | result.command = | Statement / continuation | Contributes result.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | request.command; | Statement / continuation | Contributes request.command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | "MockPostureController"; | Statement / continuation | Contributes "MockPostureController"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | PostureGate gate; | Statement / continuation | Contributes PostureGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | result.command_authorized = | Statement / continuation | Contributes result.command_authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | gate.authorized(request); | Call, signature or argument list | Uses gate.authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.authorized |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | if (!result.command_authorized) | Branch, loop or handler | Controls the following block with if (!result.command_authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | PostureCommandStatus::BLOCKED; | Statement / continuation | Contributes PostureCommandStatus::BLOCKED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | result.command_sent = false; | Assignment / declaration | Sets or initializes state with result.command_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | "Posture command blocked by command gate"; | Statement / continuation | Contributes "Posture command blocked by command gate"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | result.command_sent = true; | Assignment / declaration | Sets or initializes state with result.command_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | result.rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | request.command == | Statement / continuation | Contributes request.command == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | PostureCommand::ENTER_PREPARE) | Statement / continuation | Contributes PostureCommand::ENTER_PREPARE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | result.mode_before = 2; | Assignment / declaration | Sets or initializes state with result.mode_before = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | result.mode_after = 1; | Assignment / declaration | Sets or initializes state with result.mode_after = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | result.body_control_before = 3; | Assignment / declaration | Sets or initializes state with result.body_control_before = 3;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | result.body_control_after = 2; | Assignment / declaration | Sets or initializes state with result.body_control_after = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | request.command == | Statement / continuation | Contributes request.command == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | PostureCommand::GET_UP) | Statement / continuation | Contributes PostureCommand::GET_UP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | result.mode_before = 1; | Assignment / declaration | Sets or initializes state with result.mode_before = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | result.mode_after = 1; | Assignment / declaration | Sets or initializes state with result.mode_after = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | result.body_control_before = 7; | Assignment / declaration | Sets or initializes state with result.body_control_before = 7;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | result.body_control_after = 2; | Assignment / declaration | Sets or initializes state with result.body_control_after = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | PostureCommandStatus::SUCCESS; | Statement / continuation | Contributes PostureCommandStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "Synthetic posture command completed"; | Statement / continuation | Contributes "Synthetic posture command completed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1d04d0421b46db"></a>

#### 10.1071 Booster_T2/src/core/mock_remote_controller_source.cpp

- Package and format — · cpp · mode depends on caller. 42 lines.
- Role mock remote controller source — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_remote_controller_source.hpp](part_076.md#f-96938009bcc5c0).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_remote_controller_source.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  RemoteControllerSample
    6  MockRemoteControllerSource::read()
    7  {
    8      RemoteControllerSample sample;
    9  
   10      sample.event = 0x600;
   11  
   12      sample.lx = 0.25F;
   13      sample.ly = -0.50F;
   14      sample.rx = -0.20F;
   15      sample.ry = 0.10F;
   16  
   17      sample.a = true;
   18  
   19      sample.connected = true;
   20      sample.valid = true;
   21  
   22      sample.timestamp_ns =
   23          1000000000ULL;
   24  
   25      sample.sequence = 1;
   26  
   27      sample.source =
   28          backendName();
   29  
   30      sample.message =
   31          "Synthetic remote-controller state";
   32  
   33      return sample;
   34  }
   35  
   36  const char*
   37  MockRemoteControllerSource::backendName() const
   38  {
   39      return "MockRemoteControllerSource";
   40  }
   41  
   42  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_remote_controller_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_remote_controller_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | RemoteControllerSample | Statement / continuation | Contributes RemoteControllerSample to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | MockRemoteControllerSource::read() | Call, signature or argument list | Uses MockRemoteControllerSource::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRemoteControllerSource::read |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | RemoteControllerSample sample; | Statement / continuation | Contributes RemoteControllerSample sample; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | sample.event = 0x600; | Assignment / declaration | Sets or initializes state with sample.event = 0x600;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | sample.lx = 0.25F; | Assignment / declaration | Sets or initializes state with sample.lx = 0.25F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | sample.ly = -0.50F; | Assignment / declaration | Sets or initializes state with sample.ly = -0.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | sample.rx = -0.20F; | Assignment / declaration | Sets or initializes state with sample.rx = -0.20F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | sample.ry = 0.10F; | Assignment / declaration | Sets or initializes state with sample.ry = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | sample.a = true; | Assignment / declaration | Sets or initializes state with sample.a = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | sample.connected = true; | Assignment / declaration | Sets or initializes state with sample.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | sample.valid = true; | Assignment / declaration | Sets or initializes state with sample.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | sample.timestamp_ns = | Statement / continuation | Contributes sample.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | sample.sequence = 1; | Assignment / declaration | Sets or initializes state with sample.sequence = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | backendName(); | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "Synthetic remote-controller state"; | Statement / continuation | Contributes "Synthetic remote-controller state"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | MockRemoteControllerSource::backendName() const | Call, signature or argument list | Uses MockRemoteControllerSource::backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRemoteControllerSource::backendName |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | return "MockRemoteControllerSource"; | Control transfer | Executes return "MockRemoteControllerSource"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b081f70531b0f3"></a>

#### 10.1072 Booster_T2/src/core/mock_robot.cpp

- Package and format — · cpp · mode depends on caller. 77 lines.
- Role mock robot — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_robot.hpp](part_076.md#f-4cd4ad8c36087e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_robot.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool MockRobot::initialize(const RobotConfig& config)
    6  {
    7      config_ = config;
    8  
    9      state_.connected = true;
   10      state_.mode = "MOCK";
   11      state_.status = "READY";
   12  
   13      state_.imu.valid = true;
   14  
   15      state_.battery.valid = true;
   16      state_.battery.percentage = 100.0;
   17      state_.battery.voltage = 0.0;
   18      state_.battery.current = 0.0;
   19  
   20      state_.odom.valid = true;
   21  
   22      return true;
   23  }
   24  
   25  bool MockRobot::isConnected() const
   26  {
   27      return state_.connected;
   28  }
   29  
   30  RobotState MockRobot::getState() const
   31  {
   32      return state_;
   33  }
   34  
   35  void MockRobot::shutdown()
   36  {
   37      state_.connected = false;
   38      state_.status = "SHUTDOWN";
   39  }
   40  
   41  bool MockRobot::commandsEnabled() const
   42  {
   43      return config_.enable_commands;
   44  }
   45  
   46  bool MockRobot::stop()
   47  {
   48      if (!commandsEnabled())
   49      {
   50          return false;
   51      }
   52  
   53      state_.odom.vx = 0.0;
   54      state_.odom.vy = 0.0;
   55      state_.odom.vyaw = 0.0;
   56  
   57      return true;
   58  }
   59  
   60  bool MockRobot::move(
   61      double vx,
   62      double vy,
   63      double vyaw)
   64  {
   65      if (!commandsEnabled())
   66      {
   67          return false;
   68      }
   69  
   70      state_.odom.vx = vx;
   71      state_.odom.vy = vy;
   72      state_.odom.vyaw = vyaw;
   73  
   74      return true;
   75  }
   76  
   77  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_robot.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_robot.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool MockRobot::initialize(const RobotConfig& config) | Call, signature or argument list | Uses MockRobot::initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRobot::initialize |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | config_ = config; | Assignment / declaration | Sets or initializes state with config_ = config;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | state_.connected = true; | Assignment / declaration | Sets or initializes state with state_.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | state_.mode = "MOCK"; | Assignment / declaration | Sets or initializes state with state_.mode = "MOCK";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | state_.status = "READY"; | Assignment / declaration | Sets or initializes state with state_.status = "READY";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | state_.imu.valid = true; | Assignment / declaration | Sets or initializes state with state_.imu.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | state_.battery.valid = true; | Assignment / declaration | Sets or initializes state with state_.battery.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | state_.battery.percentage = 100.0; | Assignment / declaration | Sets or initializes state with state_.battery.percentage = 100.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | state_.battery.voltage = 0.0; | Assignment / declaration | Sets or initializes state with state_.battery.voltage = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | state_.battery.current = 0.0; | Assignment / declaration | Sets or initializes state with state_.battery.current = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | state_.odom.valid = true; | Assignment / declaration | Sets or initializes state with state_.odom.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | bool MockRobot::isConnected() const | Call, signature or argument list | Uses MockRobot::isConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRobot::isConnected |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | return state_.connected; | Control transfer | Executes return state_.connected; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | RobotState MockRobot::getState() const | Call, signature or argument list | Uses MockRobot::getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRobot::getState |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | return state_; | Control transfer | Executes return state_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | void MockRobot::shutdown() | Call, signature or argument list | Uses MockRobot::shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRobot::shutdown |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | state_.connected = false; | Assignment / declaration | Sets or initializes state with state_.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | state_.status = "SHUTDOWN"; | Assignment / declaration | Sets or initializes state with state_.status = "SHUTDOWN";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | bool MockRobot::commandsEnabled() const | Call, signature or argument list | Uses MockRobot::commandsEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRobot::commandsEnabled |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | return config_.enable_commands; | Control transfer | Executes return config_.enable_commands; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | bool MockRobot::stop() | Call, signature or argument list | Uses MockRobot::stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRobot::stop |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | if (!commandsEnabled()) | Branch, loop or handler | Controls the following block with if (!commandsEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | state_.odom.vx = 0.0; | Assignment / declaration | Sets or initializes state with state_.odom.vx = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | state_.odom.vy = 0.0; | Assignment / declaration | Sets or initializes state with state_.odom.vy = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | state_.odom.vyaw = 0.0; | Assignment / declaration | Sets or initializes state with state_.odom.vyaw = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | bool MockRobot::move( | Call, signature or argument list | Uses MockRobot::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRobot::move |
| 61 | double vx, | Statement / continuation | Contributes double vx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | double vy, | Statement / continuation | Contributes double vy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | double vyaw) | Statement / continuation | Contributes double vyaw) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | if (!commandsEnabled()) | Branch, loop or handler | Controls the following block with if (!commandsEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | state_.odom.vx = vx; | Assignment / declaration | Sets or initializes state with state_.odom.vx = vx;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | state_.odom.vy = vy; | Assignment / declaration | Sets or initializes state with state_.odom.vy = vy;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | state_.odom.vyaw = vyaw; | Assignment / declaration | Sets or initializes state with state_.odom.vyaw = vyaw;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-bec95dbeacb4ec"></a>

#### 10.1073 Booster_T2/src/core/mock_state_source.cpp

- Package and format — · cpp · mode depends on caller. 123 lines.
- Role mock state source — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_state_source.hpp](part_076.md#f-82c21391adc352).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_state_source.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  MockStateSource::MockStateSource(
    6      StateStore& store)
    7      : store_(store)
    8  {
    9  }
   10  
   11  void MockStateSource::publishTestState()
   12  {
   13      store_.setConnected(true);
   14  
   15      store_.setMode("MOCK");
   16  
   17      store_.setStatus("READY");
   18  
   19      ImuState imu;
   20  
   21      imu.roll = 0.01;
   22      imu.pitch = -0.02;
   23      imu.yaw = 0.10;
   24  
   25      imu.angular_velocity_x = 0.1;
   26      imu.angular_velocity_y = 0.2;
   27      imu.angular_velocity_z = 0.3;
   28  
   29      imu.linear_acceleration_x = 0.0;
   30      imu.linear_acceleration_y = 0.0;
   31      imu.linear_acceleration_z = 9.81;
   32  
   33      imu.timestamp_ns = 1000000000ULL;
   34  
   35      imu.valid = true;
   36  
   37      store_.updateImu(imu);
   38  
   39      BatteryState battery;
   40  
   41      battery.percentage = 85.0;
   42      battery.voltage = 48.0;
   43      battery.current = 2.5;
   44  
   45      battery.timestamp_ns = 1000000000ULL;
   46  
   47      battery.valid = true;
   48  
   49      store_.updateBattery(battery);
   50  
   51      OdomState odom;
   52  
   53      odom.x = 1.0;
   54      odom.y = 2.0;
   55      odom.z = 0.0;
   56  
   57      odom.yaw = 0.5;
   58  
   59      odom.vx = 0.2;
   60      odom.vy = 0.0;
   61      odom.vyaw = 0.1;
   62  
   63      odom.timestamp_ns = 1000000000ULL;
   64  
   65      odom.valid = true;
   66  
   67      store_.updateOdometry(odom);
   68  
   69      FallState fall;
   70  
   71      fall.fallen = false;
   72      fall.state = "STANDING";
   73  
   74      fall.timestamp_ns = 1000000000ULL;
   75  
   76      fall.valid = true;
   77  
   78      store_.updateFallState(fall);
   79  
   80      RemoteControllerState remote;
   81  
   82      remote.left_x = 0.0;
   83      remote.left_y = 0.5;
   84  
   85      remote.right_x = 0.1;
   86      remote.right_y = 0.0;
   87  
   88      remote.button_a = true;
   89  
   90      remote.timestamp_ns = 1000000000ULL;
   91  
   92      remote.valid = true;
   93  
   94      store_.updateRemoteController(remote);
   95  
   96      std::vector<JointState> joints;
   97  
   98      for (int i = 0; i < 31; ++i)
   99      {
  100          JointState joint;
  101  
  102          joint.name =
  103              "joint_" + std::to_string(i);
  104  
  105          joint.position =
  106              static_cast<double>(i) * 0.01;
  107  
  108          joint.velocity = 0.0;
  109          joint.effort = 0.0;
  110  
  111          joint.temperature = 35.0;
  112  
  113          joint.valid = true;
  114  
  115          joints.push_back(joint);
  116      }
  117  
  118      store_.updateJoints(
  119          joints,
  120          1000000000ULL);
  121  }
  122  
  123  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | MockStateSource::MockStateSource( | Call, signature or argument list | Uses MockStateSource::MockStateSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockStateSource::MockStateSource |
| 6 | StateStore& store) | Statement / continuation | Contributes StateStore& store) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | : store_(store) | Call, signature or argument list | Uses store_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_ |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | void MockStateSource::publishTestState() | Call, signature or argument list | Uses MockStateSource::publishTestState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockStateSource::publishTestState |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | store_.setConnected(true); | Call, signature or argument list | Uses store_.setConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.setConnected |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | store_.setMode("MOCK"); | Call, signature or argument list | Uses store_.setMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.setMode |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | store_.setStatus("READY"); | Call, signature or argument list | Uses store_.setStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.setStatus |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | ImuState imu; | Statement / continuation | Contributes ImuState imu; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | imu.roll = 0.01; | Assignment / declaration | Sets or initializes state with imu.roll = 0.01;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | imu.pitch = -0.02; | Assignment / declaration | Sets or initializes state with imu.pitch = -0.02;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | imu.yaw = 0.10; | Assignment / declaration | Sets or initializes state with imu.yaw = 0.10;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | imu.angular_velocity_x = 0.1; | Assignment / declaration | Sets or initializes state with imu.angular_velocity_x = 0.1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | imu.angular_velocity_y = 0.2; | Assignment / declaration | Sets or initializes state with imu.angular_velocity_y = 0.2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | imu.angular_velocity_z = 0.3; | Assignment / declaration | Sets or initializes state with imu.angular_velocity_z = 0.3;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | imu.linear_acceleration_x = 0.0; | Assignment / declaration | Sets or initializes state with imu.linear_acceleration_x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | imu.linear_acceleration_y = 0.0; | Assignment / declaration | Sets or initializes state with imu.linear_acceleration_y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | imu.linear_acceleration_z = 9.81; | Assignment / declaration | Sets or initializes state with imu.linear_acceleration_z = 9.81;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | imu.timestamp_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with imu.timestamp_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | imu.valid = true; | Assignment / declaration | Sets or initializes state with imu.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | store_.updateImu(imu); | Call, signature or argument list | Uses store_.updateImu in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.updateImu |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | BatteryState battery; | Statement / continuation | Contributes BatteryState battery; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | battery.percentage = 85.0; | Assignment / declaration | Sets or initializes state with battery.percentage = 85.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | battery.voltage = 48.0; | Assignment / declaration | Sets or initializes state with battery.voltage = 48.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | battery.current = 2.5; | Assignment / declaration | Sets or initializes state with battery.current = 2.5;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | battery.timestamp_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with battery.timestamp_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | battery.valid = true; | Assignment / declaration | Sets or initializes state with battery.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | store_.updateBattery(battery); | Call, signature or argument list | Uses store_.updateBattery in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.updateBattery |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | OdomState odom; | Statement / continuation | Contributes OdomState odom; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | odom.x = 1.0; | Assignment / declaration | Sets or initializes state with odom.x = 1.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | odom.y = 2.0; | Assignment / declaration | Sets or initializes state with odom.y = 2.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | odom.z = 0.0; | Assignment / declaration | Sets or initializes state with odom.z = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | odom.yaw = 0.5; | Assignment / declaration | Sets or initializes state with odom.yaw = 0.5;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | odom.vx = 0.2; | Assignment / declaration | Sets or initializes state with odom.vx = 0.2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | odom.vy = 0.0; | Assignment / declaration | Sets or initializes state with odom.vy = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | odom.vyaw = 0.1; | Assignment / declaration | Sets or initializes state with odom.vyaw = 0.1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | odom.timestamp_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with odom.timestamp_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | odom.valid = true; | Assignment / declaration | Sets or initializes state with odom.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | store_.updateOdometry(odom); | Call, signature or argument list | Uses store_.updateOdometry in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.updateOdometry |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | FallState fall; | Statement / continuation | Contributes FallState fall; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | fall.fallen = false; | Assignment / declaration | Sets or initializes state with fall.fallen = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | fall.state = "STANDING"; | Assignment / declaration | Sets or initializes state with fall.state = "STANDING";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | fall.timestamp_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with fall.timestamp_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | fall.valid = true; | Assignment / declaration | Sets or initializes state with fall.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | store_.updateFallState(fall); | Call, signature or argument list | Uses store_.updateFallState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.updateFallState |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | RemoteControllerState remote; | Statement / continuation | Contributes RemoteControllerState remote; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | remote.left_x = 0.0; | Assignment / declaration | Sets or initializes state with remote.left_x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | remote.left_y = 0.5; | Assignment / declaration | Sets or initializes state with remote.left_y = 0.5;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | remote.right_x = 0.1; | Assignment / declaration | Sets or initializes state with remote.right_x = 0.1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | remote.right_y = 0.0; | Assignment / declaration | Sets or initializes state with remote.right_y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | remote.button_a = true; | Assignment / declaration | Sets or initializes state with remote.button_a = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | remote.timestamp_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with remote.timestamp_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | remote.valid = true; | Assignment / declaration | Sets or initializes state with remote.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | store_.updateRemoteController(remote); | Call, signature or argument list | Uses store_.updateRemoteController in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.updateRemoteController |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | std::vector&lt;JointState&gt; joints; | Statement / continuation | Contributes std::vector&lt;JointState&gt; joints; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | for (int i = 0; i &lt; 31; ++i) | Branch, loop or handler | Controls the following block with for (int i = 0; i &lt; 31; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | JointState joint; | Statement / continuation | Contributes JointState joint; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | joint.name = | Statement / continuation | Contributes joint.name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | "joint_" + std::to_string(i); | Call, signature or argument list | Uses std::to_string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::to_string |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | joint.position = | Statement / continuation | Contributes joint.position = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | static_cast&lt;double&gt;(i) * 0.01; | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | joint.velocity = 0.0; | Assignment / declaration | Sets or initializes state with joint.velocity = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | joint.effort = 0.0; | Assignment / declaration | Sets or initializes state with joint.effort = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | joint.temperature = 35.0; | Assignment / declaration | Sets or initializes state with joint.temperature = 35.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | joint.valid = true; | Assignment / declaration | Sets or initializes state with joint.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | joints.push_back(joint); | Call, signature or argument list | Uses joints.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | joints.push_back |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | store_.updateJoints( | Call, signature or argument list | Uses store_.updateJoints in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store_.updateJoints |
| 119 | joints, | Statement / continuation | Contributes joints, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a353de67c8d6e1"></a>

#### 10.1074 Booster_T2/src/core/mock_trained_trajectory_backend.cpp

- Package and format — · cpp · mode depends on caller. 116 lines.
- Role mock trained trajectory backend — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_trained_trajectory_backend.hpp](part_076.md#f-73d7ed11f6fd4a).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_trained_trajectory_backend.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  int
    6  MockTrainedTrajectoryBackend::load(
    7      const TrainedTrajectoryArtifact&,
    8      std::string& trajectory_id)
    9  {
   10      ++load_count_;
   11  
   12      loaded_ = true;
   13      running_ = false;
   14  
   15      trajectory_id_ =
   16          "mock-trained-trajectory-001";
   17  
   18      trajectory_id =
   19          trajectory_id_;
   20  
   21      return 0;
   22  }
   23  
   24  int
   25  MockTrainedTrajectoryBackend::activate(
   26      const std::string& trajectory_id)
   27  {
   28      ++activate_count_;
   29  
   30      if (
   31          !loaded_ ||
   32          trajectory_id.empty() ||
   33          trajectory_id != trajectory_id_)
   34      {
   35          return -1;
   36      }
   37  
   38      running_ = true;
   39  
   40      return 0;
   41  }
   42  
   43  int
   44  MockTrainedTrajectoryBackend::unload(
   45      const std::string& trajectory_id)
   46  {
   47      ++unload_count_;
   48  
   49      if (
   50          !loaded_ ||
   51          trajectory_id.empty() ||
   52          trajectory_id != trajectory_id_)
   53      {
   54          return -1;
   55      }
   56  
   57      loaded_ = false;
   58      running_ = false;
   59      trajectory_id_.clear();
   60  
   61      return 0;
   62  }
   63  
   64  TrainedRuntimeStatus
   65  MockTrainedTrajectoryBackend::getStatus()
   66  {
   67      TrainedRuntimeStatus status;
   68  
   69      status.success = true;
   70      status.rpc_code = 0;
   71  
   72      if (running_)
   73      {
   74          status.state =
   75              TrainedRuntimeState::RUNNING;
   76  
   77          status.trajectory_id =
   78              trajectory_id_;
   79      }
   80      else
   81      {
   82          status.state =
   83              TrainedRuntimeState::IDLE;
   84  
   85          if (loaded_)
   86          {
   87              status.trajectory_id =
   88                  trajectory_id_;
   89          }
   90      }
   91  
   92      status.reason =
   93          "Mock trained trajectory status";
   94  
   95      return status;
   96  }
   97  
   98  std::size_t
   99  MockTrainedTrajectoryBackend::loadCount() const
  100  {
  101      return load_count_;
  102  }
  103  
  104  std::size_t
  105  MockTrainedTrajectoryBackend::activateCount() const
  106  {
  107      return activate_count_;
  108  }
  109  
  110  std::size_t
  111  MockTrainedTrajectoryBackend::unloadCount() const
  112  {
  113      return unload_count_;
  114  }
  115  
  116  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_trained_trajectory_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_trained_trajectory_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | int | Statement / continuation | Contributes int to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | MockTrainedTrajectoryBackend::load( | Call, signature or argument list | Uses MockTrainedTrajectoryBackend::load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockTrainedTrajectoryBackend::load |
| 7 | const TrainedTrajectoryArtifact&, | Statement / continuation | Contributes const TrainedTrajectoryArtifact&, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | std::string& trajectory_id) | Statement / continuation | Contributes std::string& trajectory_id) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | ++load_count_; | Statement / continuation | Contributes ++load_count_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | loaded_ = true; | Assignment / declaration | Sets or initializes state with loaded_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | running_ = false; | Assignment / declaration | Sets or initializes state with running_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | trajectory_id_ = | Statement / continuation | Contributes trajectory_id_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | "mock-trained-trajectory-001"; | Statement / continuation | Contributes "mock-trained-trajectory-001"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | trajectory_id = | Statement / continuation | Contributes trajectory_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | trajectory_id_; | Statement / continuation | Contributes trajectory_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | int | Statement / continuation | Contributes int to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | MockTrainedTrajectoryBackend::activate( | Call, signature or argument list | Uses MockTrainedTrajectoryBackend::activate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockTrainedTrajectoryBackend::activate |
| 26 | const std::string& trajectory_id) | Statement / continuation | Contributes const std::string& trajectory_id) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | ++activate_count_; | Statement / continuation | Contributes ++activate_count_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | !loaded_ \|\| | Statement / continuation | Contributes !loaded_ \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | trajectory_id.empty() \|\| | Call, signature or argument list | Uses trajectory_id.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trajectory_id.empty |
| 33 | trajectory_id != trajectory_id_) | Statement / continuation | Contributes trajectory_id != trajectory_id_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | return -1; | Control transfer | Executes return -1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | running_ = true; | Assignment / declaration | Sets or initializes state with running_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | int | Statement / continuation | Contributes int to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | MockTrainedTrajectoryBackend::unload( | Call, signature or argument list | Uses MockTrainedTrajectoryBackend::unload in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockTrainedTrajectoryBackend::unload |
| 45 | const std::string& trajectory_id) | Statement / continuation | Contributes const std::string& trajectory_id) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | ++unload_count_; | Statement / continuation | Contributes ++unload_count_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | !loaded_ \|\| | Statement / continuation | Contributes !loaded_ \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | trajectory_id.empty() \|\| | Call, signature or argument list | Uses trajectory_id.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trajectory_id.empty |
| 52 | trajectory_id != trajectory_id_) | Statement / continuation | Contributes trajectory_id != trajectory_id_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | return -1; | Control transfer | Executes return -1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | loaded_ = false; | Assignment / declaration | Sets or initializes state with loaded_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | running_ = false; | Assignment / declaration | Sets or initializes state with running_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | trajectory_id_.clear(); | Call, signature or argument list | Uses trajectory_id_.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trajectory_id_.clear |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | TrainedRuntimeStatus | Statement / continuation | Contributes TrainedRuntimeStatus to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | MockTrainedTrajectoryBackend::getStatus() | Call, signature or argument list | Uses MockTrainedTrajectoryBackend::getStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockTrainedTrajectoryBackend::getStatus |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | TrainedRuntimeStatus status; | Statement / continuation | Contributes TrainedRuntimeStatus status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | status.success = true; | Assignment / declaration | Sets or initializes state with status.success = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | status.rpc_code = 0; | Assignment / declaration | Sets or initializes state with status.rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | if (running_) | Branch, loop or handler | Controls the following block with if (running_). | Can change which calls and state updates execute. | Enclosing implementation |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | status.state = | Statement / continuation | Contributes status.state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | TrainedRuntimeState::RUNNING; | Statement / continuation | Contributes TrainedRuntimeState::RUNNING; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | status.trajectory_id = | Statement / continuation | Contributes status.trajectory_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | trajectory_id_; | Statement / continuation | Contributes trajectory_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | status.state = | Statement / continuation | Contributes status.state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | TrainedRuntimeState::IDLE; | Statement / continuation | Contributes TrainedRuntimeState::IDLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | if (loaded_) | Branch, loop or handler | Controls the following block with if (loaded_). | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | status.trajectory_id = | Statement / continuation | Contributes status.trajectory_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | trajectory_id_; | Statement / continuation | Contributes trajectory_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | status.reason = | Statement / continuation | Contributes status.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | "Mock trained trajectory status"; | Statement / continuation | Contributes "Mock trained trajectory status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | std::size_t | Statement / continuation | Contributes std::size_t to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | MockTrainedTrajectoryBackend::loadCount() const | Call, signature or argument list | Uses MockTrainedTrajectoryBackend::loadCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockTrainedTrajectoryBackend::loadCount |
| 100 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | return load_count_; | Control transfer | Executes return load_count_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | std::size_t | Statement / continuation | Contributes std::size_t to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | MockTrainedTrajectoryBackend::activateCount() const | Call, signature or argument list | Uses MockTrainedTrajectoryBackend::activateCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockTrainedTrajectoryBackend::activateCount |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | return activate_count_; | Control transfer | Executes return activate_count_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | std::size_t | Statement / continuation | Contributes std::size_t to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | MockTrainedTrajectoryBackend::unloadCount() const | Call, signature or argument list | Uses MockTrainedTrajectoryBackend::unloadCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockTrainedTrajectoryBackend::unloadCount |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | return unload_count_; | Control transfer | Executes return unload_count_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 114 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2586eeab4ebdb2"></a>

#### 10.1075 Booster_T2/src/core/mock_turning_motion_controller.cpp

- Package and format — · cpp · mode depends on caller. 103 lines.
- Role mock turning motion controller — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_turning_motion_controller.hpp](part_076.md#f-064b641d3534a4), [Booster_T2/include/booster_t2/turning_motion_gate.hpp](part_076.md#f-7d86f5cc113118), [Booster_T2/include/booster_t2/turning_motion_validator.hpp](part_076.md#f-d48d51a1c1b7e2).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mock_turning_motion_controller.hpp"
    2  
    3  #include "booster_t2/turning_motion_gate.hpp"
    4  #include "booster_t2/turning_motion_validator.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  TurningMotionResult
    9  MockTurningMotionController::execute(
   10      const TurningMotionRequest& request) const
   11  {
   12      TurningMotionResult result;
   13  
   14      result.direction =
   15          request.direction;
   16  
   17      result.requested_yaw_rate_rad_s =
   18          request.yaw_rate_rad_s;
   19  
   20      result.duration_ms =
   21          request.duration_ms;
   22  
   23      result.backend =
   24          "MockTurningMotionController";
   25  
   26      TurningMotionValidator validator;
   27  
   28      const auto validation =
   29          validator.validate(request);
   30  
   31      if (!validation.overall_valid)
   32      {
   33          result.status =
   34              TurningMotionStatus::INVALID_REQUEST;
   35  
   36          result.message =
   37              validation.message;
   38  
   39          return result;
   40      }
   41  
   42      TurningMotionGate gate;
   43  
   44      result.command_authorized =
   45          gate.authorized(request);
   46  
   47      if (!result.command_authorized)
   48      {
   49          result.status =
   50              TurningMotionStatus::BLOCKED;
   51  
   52          result.message =
   53              "Turning command blocked";
   54  
   55          return result;
   56      }
   57  
   58      /*
   59       * Development convention:
   60       *
   61       * +vyaw -> intended LEFT / CCW
   62       * -vyaw -> intended RIGHT / CW
   63       *
   64       * Physical T2 validation pending.
   65       */
   66      if (
   67          request.direction ==
   68          TurningDirection::LEFT)
   69      {
   70          result.commanded_vyaw_rad_s =
   71              request.yaw_rate_rad_s;
   72      }
   73      else if (
   74          request.direction ==
   75          TurningDirection::RIGHT)
   76      {
   77          result.commanded_vyaw_rad_s =
   78              -request.yaw_rate_rad_s;
   79      }
   80      else
   81      {
   82          result.commanded_vyaw_rad_s =
   83              0.0F;
   84      }
   85  
   86      result.walking_mode_rpc_code = 0;
   87      result.move_rpc_code = 0;
   88      result.stop_rpc_code = 0;
   89      result.prepare_mode_rpc_code = 0;
   90  
   91      result.command_sent = true;
   92      result.stop_sent = true;
   93  
   94      result.status =
   95          TurningMotionStatus::SUCCESS;
   96  
   97      result.message =
   98          "Synthetic turning motion completed";
   99  
  100      return result;
  101  }
  102  
  103  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mock_turning_motion_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_turning_motion_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/turning_motion_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/turning_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | TurningMotionResult | Statement / continuation | Contributes TurningMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | MockTurningMotionController::execute( | Call, signature or argument list | Uses MockTurningMotionController::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockTurningMotionController::execute |
| 10 | const TurningMotionRequest& request) const | Statement / continuation | Contributes const TurningMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | TurningMotionResult result; | Statement / continuation | Contributes TurningMotionResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | result.direction = | Statement / continuation | Contributes result.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request.direction; | Statement / continuation | Contributes request.direction; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | result.requested_yaw_rate_rad_s = | Statement / continuation | Contributes result.requested_yaw_rate_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | request.yaw_rate_rad_s; | Statement / continuation | Contributes request.yaw_rate_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.duration_ms = | Statement / continuation | Contributes result.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | request.duration_ms; | Statement / continuation | Contributes request.duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | result.backend = | Statement / continuation | Contributes result.backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | "MockTurningMotionController"; | Statement / continuation | Contributes "MockTurningMotionController"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | TurningMotionValidator validator; | Statement / continuation | Contributes TurningMotionValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | validator.validate(request); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | TurningMotionStatus::INVALID_REQUEST; | Statement / continuation | Contributes TurningMotionStatus::INVALID_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | validation.message; | Statement / continuation | Contributes validation.message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | TurningMotionGate gate; | Statement / continuation | Contributes TurningMotionGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | result.command_authorized = | Statement / continuation | Contributes result.command_authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | gate.authorized(request); | Call, signature or argument list | Uses gate.authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gate.authorized |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | if (!result.command_authorized) | Branch, loop or handler | Controls the following block with if (!result.command_authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | TurningMotionStatus::BLOCKED; | Statement / continuation | Contributes TurningMotionStatus::BLOCKED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "Turning command blocked"; | Statement / continuation | Contributes "Turning command blocked"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | * Development convention: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | * +vyaw -&gt; intended LEFT / CCW | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | * -vyaw -&gt; intended RIGHT / CW | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | * Physical T2 validation pending. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | TurningDirection::LEFT) | Statement / continuation | Contributes TurningDirection::LEFT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | result.commanded_vyaw_rad_s = | Statement / continuation | Contributes result.commanded_vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | request.yaw_rate_rad_s; | Statement / continuation | Contributes request.yaw_rate_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | TurningDirection::RIGHT) | Statement / continuation | Contributes TurningDirection::RIGHT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | result.commanded_vyaw_rad_s = | Statement / continuation | Contributes result.commanded_vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | -request.yaw_rate_rad_s; | Statement / continuation | Contributes -request.yaw_rate_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | result.commanded_vyaw_rad_s = | Statement / continuation | Contributes result.commanded_vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | 0.0F; | Statement / continuation | Contributes 0.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | result.walking_mode_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.walking_mode_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | result.move_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.move_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | result.stop_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.stop_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | result.prepare_mode_rpc_code = 0; | Assignment / declaration | Sets or initializes state with result.prepare_mode_rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | result.command_sent = true; | Assignment / declaration | Sets or initializes state with result.command_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | result.stop_sent = true; | Assignment / declaration | Sets or initializes state with result.stop_sent = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | TurningMotionStatus::SUCCESS; | Statement / continuation | Contributes TurningMotionStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | "Synthetic turning motion completed"; | Statement / continuation | Contributes "Synthetic turning motion completed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c1bb02424f0b31"></a>

#### 10.1076 Booster_T2/src/core/mode_status_formatter.cpp

- Package and format — · cpp · mode depends on caller. 116 lines.
- Role mode status formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mode_status_formatter.hpp](part_076.md#f-cf93045ef66ce7).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mode_status_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string ModeStatusFormatter::toText(
    8      const RobotModeStatus& s) const
    9  {
   10      std::ostringstream out;
   11  
   12      out
   13          << "query_state="
   14          << modeStatusQueryStateToString(
   15              s.query_state)
   16          << "\n"
   17  
   18          << "connected="
   19          << (s.connected ? "true" : "false")
   20          << "\n"
   21  
   22          << "mode_valid="
   23          << (s.mode_valid ? "true" : "false")
   24          << "\n"
   25  
   26          << "status_valid="
   27          << (s.status_valid ? "true" : "false")
   28          << "\n"
   29  
   30          << "current_mode="
   31          << s.current_mode
   32          << "\n"
   33  
   34          << "current_body_control="
   35          << s.current_body_control
   36          << "\n"
   37  
   38          << "action_count="
   39          << s.current_actions.size()
   40          << "\n"
   41  
   42          << "source="
   43          << s.source
   44          << "\n"
   45  
   46          << "message="
   47          << s.message
   48          << "\n";
   49  
   50      return out.str();
   51  }
   52  
   53  std::string ModeStatusFormatter::toJson(
   54      const RobotModeStatus& s) const
   55  {
   56      std::ostringstream out;
   57  
   58      out
   59          << "{"
   60  
   61          << "\"query_state\":\""
   62          << modeStatusQueryStateToString(
   63              s.query_state)
   64          << "\","
   65  
   66          << "\"connected\":"
   67          << (s.connected ? "true" : "false")
   68          << ","
   69  
   70          << "\"mode_valid\":"
   71          << (s.mode_valid ? "true" : "false")
   72          << ","
   73  
   74          << "\"status_valid\":"
   75          << (s.status_valid ? "true" : "false")
   76          << ","
   77  
   78          << "\"current_mode\":"
   79          << s.current_mode
   80          << ","
   81  
   82          << "\"current_body_control\":"
   83          << s.current_body_control
   84          << ","
   85  
   86          << "\"current_actions\":[";
   87  
   88      for (std::size_t i = 0;
   89           i < s.current_actions.size();
   90           ++i)
   91      {
   92          if (i != 0)
   93          {
   94              out << ",";
   95          }
   96  
   97          out << s.current_actions[i];
   98      }
   99  
  100      out
  101          << "],"
  102  
  103          << "\"source\":\""
  104          << s.source
  105          << "\","
  106  
  107          << "\"message\":\""
  108          << s.message
  109          << "\""
  110  
  111          << "}";
  112  
  113      return out.str();
  114  }
  115  
  116  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mode_status_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string ModeStatusFormatter::toText( | Call, signature or argument list | Uses ModeStatusFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ModeStatusFormatter::toText |
| 8 | const RobotModeStatus& s) const | Statement / continuation | Contributes const RobotModeStatus& s) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | &lt;&lt; "query_state=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "query_state=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | &lt;&lt; modeStatusQueryStateToString( | Call, signature or argument list | Uses modeStatusQueryStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | modeStatusQueryStateToString |
| 15 | s.query_state) | Statement / continuation | Contributes s.query_state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "connected=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "connected=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; (s.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "mode_valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mode_valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; (s.mode_valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.mode_valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "status_valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status_valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; (s.status_valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.status_valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; s.current_mode | JSX or markup | Contributes &lt;&lt; s.current_mode to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "current_body_control=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "current_body_control=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; s.current_body_control | JSX or markup | Contributes &lt;&lt; s.current_body_control to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "action_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "action_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; s.current_actions.size() | Call, signature or argument list | Uses s.current_actions.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | s.current_actions.size |
| 40 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;&lt; "source=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "source=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; s.message | JSX or markup | Contributes &lt;&lt; s.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | std::string ModeStatusFormatter::toJson( | Call, signature or argument list | Uses ModeStatusFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ModeStatusFormatter::toJson |
| 54 | const RobotModeStatus& s) const | Statement / continuation | Contributes const RobotModeStatus& s) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | &lt;&lt; "\\"query_state\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"query_state\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; modeStatusQueryStateToString( | Call, signature or argument list | Uses modeStatusQueryStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | modeStatusQueryStateToString |
| 63 | s.query_state) | Statement / continuation | Contributes s.query_state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | &lt;&lt; "\\"connected\\":" | JSX or markup | Contributes &lt;&lt; "\\"connected\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | &lt;&lt; (s.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | &lt;&lt; "\\"mode_valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"mode_valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;&lt; (s.mode_valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.mode_valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | &lt;&lt; "\\"status_valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"status_valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | &lt;&lt; (s.status_valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.status_valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | &lt;&lt; "\\"current_mode\\":" | JSX or markup | Contributes &lt;&lt; "\\"current_mode\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | &lt;&lt; s.current_mode | JSX or markup | Contributes &lt;&lt; s.current_mode to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | &lt;&lt; "\\"current_body_control\\":" | JSX or markup | Contributes &lt;&lt; "\\"current_body_control\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; s.current_body_control | JSX or markup | Contributes &lt;&lt; s.current_body_control to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | &lt;&lt; "\\"current_actions\\":["; | JSX or markup | Contributes &lt;&lt; "\\"current_actions\\":["; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | for (std::size_t i = 0; | Branch, loop or handler | Controls the following block with for (std::size_t i = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 89 | i &lt; s.current_actions.size(); | Call, signature or argument list | Uses s.current_actions.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | s.current_actions.size |
| 90 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | out &lt;&lt; s.current_actions[i]; | Statement / continuation | Contributes out &lt;&lt; s.current_actions[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | &lt;&lt; "\\"source\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | &lt;&lt; "\\"message\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"message\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; s.message | JSX or markup | Contributes &lt;&lt; s.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 114 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2519998ce525d5"></a>

#### 10.1077 Booster_T2/src/core/mode_status_service.cpp

- Package and format — · cpp · mode depends on caller. 68 lines.
- Role mode status service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_mode_status_provider.hpp](part_076.md#f-68a1e048b333d1), [Booster_T2/include/booster_t2/mode_status_service.hpp](part_076.md#f-dfda2c627109fe).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mode_status_service.hpp"
    2  
    3  #include "booster_t2/mock_mode_status_provider.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  std::unique_ptr<ModeStatusProvider>
    8  ModeStatusService::createProvider(
    9      StartupProfile profile) const
   10  {
   11      if (
   12          profile ==
   13          StartupProfile::MOCK)
   14      {
   15          return
   16              std::make_unique<
   17                  MockModeStatusProvider>();
   18      }
   19  
   20      /*
   21       * Real hardware mode/status uses the dedicated
   22       * B1LocoClient probe built later in this section.
   23       *
   24       * It is intentionally not invoked automatically here.
   25       */
   26  
   27      return nullptr;
   28  }
   29  
   30  RobotModeStatus ModeStatusService::query(
   31      StartupProfile profile) const
   32  {
   33      auto provider =
   34          createProvider(profile);
   35  
   36      if (provider)
   37      {
   38          return provider->query();
   39      }
   40  
   41      RobotModeStatus result;
   42  
   43      if (
   44          profile ==
   45          StartupProfile::REAL_READONLY)
   46      {
   47          result.query_state =
   48              ModeStatusQueryState::SERVICE_UNAVAILABLE;
   49  
   50          result.message =
   51              "Use booster_real_mode_status_probe with physical T2";
   52  
   53          result.source =
   54              "RealB1LocoClient";
   55  
   56          return result;
   57      }
   58  
   59      result.query_state =
   60          ModeStatusQueryState::ERROR;
   61  
   62      result.message =
   63          "Mode/status query not allowed for this profile";
   64  
   65      return result;
   66  }
   67  
   68  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mode_status_service.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_mode_status_provider.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_mode_status_provider.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::unique_ptr&lt;ModeStatusProvider&gt; | Statement / continuation | Contributes std::unique_ptr&lt;ModeStatusProvider&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ModeStatusService::createProvider( | Call, signature or argument list | Uses ModeStatusService::createProvider in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ModeStatusService::createProvider |
| 9 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | StartupProfile::MOCK) | Statement / continuation | Contributes StartupProfile::MOCK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | std::make_unique&lt; | Statement / continuation | Contributes std::make_unique&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | MockModeStatusProvider&gt;(); | Call, signature or argument list | Uses MockModeStatusProvider&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockModeStatusProvider&gt; |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * Real hardware mode/status uses the dedicated | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * B1LocoClient probe built later in this section. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | * It is intentionally not invoked automatically here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | RobotModeStatus ModeStatusService::query( | Call, signature or argument list | Uses ModeStatusService::query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ModeStatusService::query |
| 31 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | auto provider = | Statement / continuation | Contributes auto provider = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | createProvider(profile); | Call, signature or argument list | Uses createProvider in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createProvider |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | if (provider) | Branch, loop or handler | Controls the following block with if (provider). | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | return provider-&gt;query(); | Control transfer | Executes return provider-&gt;query(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | RobotModeStatus result; | Statement / continuation | Contributes RobotModeStatus result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | StartupProfile::REAL_READONLY) | Statement / continuation | Contributes StartupProfile::REAL_READONLY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | result.query_state = | Statement / continuation | Contributes result.query_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | ModeStatusQueryState::SERVICE_UNAVAILABLE; | Statement / continuation | Contributes ModeStatusQueryState::SERVICE_UNAVAILABLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "Use booster_real_mode_status_probe with physical T2"; | Statement / continuation | Contributes "Use booster_real_mode_status_probe with physical T2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | result.source = | Statement / continuation | Contributes result.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | "RealB1LocoClient"; | Statement / continuation | Contributes "RealB1LocoClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | result.query_state = | Statement / continuation | Contributes result.query_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ModeStatusQueryState::ERROR; | Statement / continuation | Contributes ModeStatusQueryState::ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | "Mode/status query not allowed for this profile"; | Statement / continuation | Contributes "Mode/status query not allowed for this profile"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cd3c8e3e8bbe1c"></a>

#### 10.1078 Booster_T2/src/core/mode_status_store.cpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role mode status store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mode_status_store.hpp](part_076.md#f-d07188e28d3df2).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/mode_status_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void ModeStatusStore::update(
    6      const RobotModeStatus& status)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      status_ = status;
   11  }
   12  
   13  RobotModeStatus ModeStatusStore::snapshot() const
   14  {
   15      std::lock_guard<std::mutex> lock(mutex_);
   16  
   17      return status_;
   18  }
   19  
   20  void ModeStatusStore::clear()
   21  {
   22      std::lock_guard<std::mutex> lock(mutex_);
   23  
   24      status_ =
   25          RobotModeStatus{};
   26  }
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/mode_status_store.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void ModeStatusStore::update( | Call, signature or argument list | Uses ModeStatusStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ModeStatusStore::update |
| 6 | const RobotModeStatus& status) | Statement / continuation | Contributes const RobotModeStatus& status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | status_ = status; | Assignment / declaration | Sets or initializes state with status_ = status;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | RobotModeStatus ModeStatusStore::snapshot() const | Call, signature or argument list | Uses ModeStatusStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ModeStatusStore::snapshot |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | return status_; | Control transfer | Executes return status_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | void ModeStatusStore::clear() | Call, signature or argument list | Uses ModeStatusStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ModeStatusStore::clear |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | status_ = | Statement / continuation | Contributes status_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | RobotModeStatus{}; | Statement / continuation | Contributes RobotModeStatus{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-3a73d076385a22"></a>

#### 10.1079 Booster_T2/src/core/odometry_continuity.cpp

- Package and format — · cpp · mode depends on caller. 56 lines.
- Role odometry continuity — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/odometry_continuity.hpp](part_076.md#f-ff569257e63c7c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/odometry_continuity.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  OdometryContinuityChecker::
    8  OdometryContinuityChecker(
    9      const OdometryContinuityLimits& limits)
   10      : limits_(limits)
   11  {
   12  }
   13  
   14  OdometryDelta
   15  OdometryContinuityChecker::compare(
   16      const OdometrySample& previous,
   17      const OdometrySample& current) const
   18  {
   19      OdometryDelta delta;
   20  
   21      if (
   22          !previous.valid ||
   23          !current.valid)
   24      {
   25          return delta;
   26      }
   27  
   28      delta.dx =
   29          current.x -
   30          previous.x;
   31  
   32      delta.dy =
   33          current.y -
   34          previous.y;
   35  
   36      delta.dtheta =
   37          current.theta -
   38          previous.theta;
   39  
   40      delta.distance =
   41          std::sqrt(
   42              delta.dx * delta.dx +
   43              delta.dy * delta.dy);
   44  
   45      delta.valid = true;
   46  
   47      delta.jump_detected =
   48          delta.distance >
   49              limits_.max_position_jump_m ||
   50          std::abs(delta.dtheta) >
   51              limits_.max_theta_jump;
   52  
   53      return delta;
   54  }
   55  
   56  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/odometry_continuity.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_continuity.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | OdometryContinuityChecker:: | Statement / continuation | Contributes OdometryContinuityChecker:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | OdometryContinuityChecker( | Call, signature or argument list | Uses OdometryContinuityChecker in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryContinuityChecker |
| 9 | const OdometryContinuityLimits& limits) | Statement / continuation | Contributes const OdometryContinuityLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | OdometryDelta | Statement / continuation | Contributes OdometryDelta to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | OdometryContinuityChecker::compare( | Call, signature or argument list | Uses OdometryContinuityChecker::compare in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryContinuityChecker::compare |
| 16 | const OdometrySample& previous, | Statement / continuation | Contributes const OdometrySample& previous, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | const OdometrySample& current) const | Statement / continuation | Contributes const OdometrySample& current) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | OdometryDelta delta; | Statement / continuation | Contributes OdometryDelta delta; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | !previous.valid \|\| | Statement / continuation | Contributes !previous.valid \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | !current.valid) | Statement / continuation | Contributes !current.valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | return delta; | Control transfer | Executes return delta; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | delta.dx = | Statement / continuation | Contributes delta.dx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | current.x - | Statement / continuation | Contributes current.x - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | previous.x; | Statement / continuation | Contributes previous.x; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | delta.dy = | Statement / continuation | Contributes delta.dy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | current.y - | Statement / continuation | Contributes current.y - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | previous.y; | Statement / continuation | Contributes previous.y; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | delta.dtheta = | Statement / continuation | Contributes delta.dtheta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | current.theta - | Statement / continuation | Contributes current.theta - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | previous.theta; | Statement / continuation | Contributes previous.theta; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | delta.distance = | Statement / continuation | Contributes delta.distance = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | std::sqrt( | Call, signature or argument list | Uses std::sqrt in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::sqrt |
| 42 | delta.dx * delta.dx + | Statement / continuation | Contributes delta.dx * delta.dx + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | delta.dy * delta.dy); | Statement / continuation | Contributes delta.dy * delta.dy); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | delta.valid = true; | Assignment / declaration | Sets or initializes state with delta.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | delta.jump_detected = | Statement / continuation | Contributes delta.jump_detected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | delta.distance &gt; | Statement / continuation | Contributes delta.distance &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | limits_.max_position_jump_m \|\| | Statement / continuation | Contributes limits_.max_position_jump_m \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | std::abs(delta.dtheta) &gt; | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 51 | limits_.max_theta_jump; | Statement / continuation | Contributes limits_.max_theta_jump; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | return delta; | Control transfer | Executes return delta; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cffea0079bcf04"></a>

#### 10.1080 Booster_T2/src/core/odometry_formatter.cpp

- Package and format — · cpp · mode depends on caller. 168 lines.
- Role odometry formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/odometry_formatter.hpp](part_076.md#f-4873a47821cf03).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/odometry_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string OdometryFormatter::toText(
    9      const OdometrySample& s,
   10      const OdometryStatus& h,
   11      const OdometryValidationResult& v) const
   12  {
   13      std::ostringstream out;
   14  
   15      out
   16          << std::fixed
   17          << std::setprecision(6)
   18  
   19          << "health="
   20          << odometryHealthToString(
   21              h.health)
   22          << "\n"
   23  
   24          << "connected="
   25          << (s.connected ? "true" : "false")
   26          << "\n"
   27  
   28          << "valid="
   29          << (s.valid ? "true" : "false")
   30          << "\n"
   31  
   32          << "timestamp_ns="
   33          << s.timestamp_ns
   34          << "\n"
   35  
   36          << "age_ns="
   37          << h.age_ns
   38          << "\n"
   39  
   40          << "x="
   41          << s.x
   42          << "\n"
   43  
   44          << "y="
   45          << s.y
   46          << "\n"
   47  
   48          << "theta="
   49          << s.theta
   50          << "\n"
   51  
   52          << "finite="
   53          << (v.finite ? "true" : "false")
   54          << "\n"
   55  
   56          << "position_plausible="
   57          << (
   58              v.position_plausible
   59                  ? "true"
   60                  : "false")
   61          << "\n"
   62  
   63          << "theta_plausible="
   64          << (
   65              v.theta_plausible
   66                  ? "true"
   67                  : "false")
   68          << "\n"
   69  
   70          << "validation="
   71          << (
   72              v.overall_valid
   73                  ? "PASS"
   74                  : "FAIL")
   75          << "\n"
   76  
   77          << "source="
   78          << s.source
   79          << "\n"
   80  
   81          << "message="
   82          << s.message
   83          << "\n";
   84  
   85      return out.str();
   86  }
   87  
   88  std::string OdometryFormatter::toJson(
   89      const OdometrySample& s,
   90      const OdometryStatus& h,
   91      const OdometryValidationResult& v) const
   92  {
   93      std::ostringstream out;
   94  
   95      out
   96          << std::fixed
   97          << std::setprecision(6)
   98  
   99          << "{"
  100  
  101          << "\"health\":\""
  102          << odometryHealthToString(
  103              h.health)
  104          << "\","
  105  
  106          << "\"connected\":"
  107          << (s.connected ? "true" : "false")
  108          << ","
  109  
  110          << "\"valid\":"
  111          << (s.valid ? "true" : "false")
  112          << ","
  113  
  114          << "\"timestamp_ns\":"
  115          << s.timestamp_ns
  116          << ","
  117  
  118          << "\"age_ns\":"
  119          << h.age_ns
  120          << ","
  121  
  122          << "\"x\":"
  123          << s.x
  124          << ","
  125  
  126          << "\"y\":"
  127          << s.y
  128          << ","
  129  
  130          << "\"theta\":"
  131          << s.theta
  132          << ","
  133  
  134          << "\"finite\":"
  135          << (v.finite ? "true" : "false")
  136          << ","
  137  
  138          << "\"position_plausible\":"
  139          << (
  140              v.position_plausible
  141                  ? "true"
  142                  : "false")
  143          << ","
  144  
  145          << "\"theta_plausible\":"
  146          << (
  147              v.theta_plausible
  148                  ? "true"
  149                  : "false")
  150          << ","
  151  
  152          << "\"validation_pass\":"
  153          << (
  154              v.overall_valid
  155                  ? "true"
  156                  : "false")
  157          << ","
  158  
  159          << "\"source\":\""
  160          << s.source
  161          << "\""
  162  
  163          << "}";
  164  
  165      return out.str();
  166  }
  167  
  168  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/odometry_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string OdometryFormatter::toText( | Call, signature or argument list | Uses OdometryFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryFormatter::toText |
| 9 | const OdometrySample& s, | Statement / continuation | Contributes const OdometrySample& s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | const OdometryStatus& h, | Statement / continuation | Contributes const OdometryStatus& h, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | const OdometryValidationResult& v) const | Statement / continuation | Contributes const OdometryValidationResult& v) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | &lt;&lt; "health=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "health=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | &lt;&lt; odometryHealthToString( | Call, signature or argument list | Uses odometryHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | odometryHealthToString |
| 21 | h.health) | Statement / continuation | Contributes h.health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | &lt;&lt; "connected=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "connected=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | &lt;&lt; (s.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | &lt;&lt; "valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | &lt;&lt; (s.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | &lt;&lt; "timestamp_ns=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "timestamp_ns=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;&lt; s.timestamp_ns | JSX or markup | Contributes &lt;&lt; s.timestamp_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | &lt;&lt; "age_ns=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "age_ns=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; h.age_ns | JSX or markup | Contributes &lt;&lt; h.age_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | &lt;&lt; "x=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "x=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; s.x | JSX or markup | Contributes &lt;&lt; s.x to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | &lt;&lt; "y=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "y=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | &lt;&lt; s.y | JSX or markup | Contributes &lt;&lt; s.y to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | &lt;&lt; "theta=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "theta=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | &lt;&lt; s.theta | JSX or markup | Contributes &lt;&lt; s.theta to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | &lt;&lt; "finite=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "finite=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | &lt;&lt; (v.finite ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.finite ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | &lt;&lt; "position_plausible=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "position_plausible=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | v.position_plausible | Statement / continuation | Contributes v.position_plausible to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | &lt;&lt; "theta_plausible=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "theta_plausible=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | v.theta_plausible | Statement / continuation | Contributes v.theta_plausible to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | &lt;&lt; "validation=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "validation=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | v.overall_valid | Statement / continuation | Contributes v.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | ? "PASS" | Statement / continuation | Contributes ? "PASS" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | : "FAIL") | Statement / continuation | Contributes : "FAIL") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | &lt;&lt; "source=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "source=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | &lt;&lt; s.message | JSX or markup | Contributes &lt;&lt; s.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | std::string OdometryFormatter::toJson( | Call, signature or argument list | Uses OdometryFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryFormatter::toJson |
| 89 | const OdometrySample& s, | Statement / continuation | Contributes const OdometrySample& s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | const OdometryStatus& h, | Statement / continuation | Contributes const OdometryStatus& h, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | const OdometryValidationResult& v) const | Statement / continuation | Contributes const OdometryValidationResult& v) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | &lt;&lt; "\\"health\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"health\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; odometryHealthToString( | Call, signature or argument list | Uses odometryHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | odometryHealthToString |
| 103 | h.health) | Statement / continuation | Contributes h.health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | &lt;&lt; "\\"connected\\":" | JSX or markup | Contributes &lt;&lt; "\\"connected\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; (s.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; (s.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | &lt;&lt; "\\"timestamp_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"timestamp_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; s.timestamp_ns | JSX or markup | Contributes &lt;&lt; s.timestamp_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | &lt;&lt; "\\"age_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"age_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; h.age_ns | JSX or markup | Contributes &lt;&lt; h.age_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | &lt;&lt; "\\"x\\":" | JSX or markup | Contributes &lt;&lt; "\\"x\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; s.x | JSX or markup | Contributes &lt;&lt; s.x to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | &lt;&lt; "\\"y\\":" | JSX or markup | Contributes &lt;&lt; "\\"y\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; s.y | JSX or markup | Contributes &lt;&lt; s.y to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | &lt;&lt; "\\"theta\\":" | JSX or markup | Contributes &lt;&lt; "\\"theta\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; s.theta | JSX or markup | Contributes &lt;&lt; s.theta to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | &lt;&lt; "\\"finite\\":" | JSX or markup | Contributes &lt;&lt; "\\"finite\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; (v.finite ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.finite ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | &lt;&lt; "\\"position_plausible\\":" | JSX or markup | Contributes &lt;&lt; "\\"position_plausible\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | v.position_plausible | Statement / continuation | Contributes v.position_plausible to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | &lt;&lt; "\\"theta_plausible\\":" | JSX or markup | Contributes &lt;&lt; "\\"theta_plausible\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | v.theta_plausible | Statement / continuation | Contributes v.theta_plausible to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | &lt;&lt; "\\"validation_pass\\":" | JSX or markup | Contributes &lt;&lt; "\\"validation_pass\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | v.overall_valid | Statement / continuation | Contributes v.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | &lt;&lt; "\\"source\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e605092e7b1545"></a>

#### 10.1081 Booster_T2/src/core/odometry_monitor.cpp

- Package and format — · cpp · mode depends on caller. 79 lines.
- Role odometry monitor — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/odometry_monitor.hpp](part_076.md#f-d5d90fd44deb3b).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/odometry_monitor.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  OdometryMonitor::OdometryMonitor(
    6      uint64_t stale_threshold_ns)
    7      : stale_threshold_ns_(
    8            stale_threshold_ns)
    9  {
   10  }
   11  
   12  OdometryStatus OdometryMonitor::evaluate(
   13      const OdometrySample& sample,
   14      uint64_t now_ns) const
   15  {
   16      OdometryStatus status;
   17  
   18      status.now_ns =
   19          now_ns;
   20  
   21      status.timestamp_ns =
   22          sample.timestamp_ns;
   23  
   24      status.stale_threshold_ns =
   25          stale_threshold_ns_;
   26  
   27      status.connected =
   28          sample.connected;
   29  
   30      status.valid =
   31          sample.valid;
   32  
   33      if (!sample.connected)
   34      {
   35          status.health =
   36              OdometryHealth::DISCONNECTED;
   37  
   38          return status;
   39      }
   40  
   41      if (!sample.valid)
   42      {
   43          status.health =
   44              OdometryHealth::INVALID;
   45  
   46          return status;
   47      }
   48  
   49      if (
   50          now_ns <
   51          sample.timestamp_ns)
   52      {
   53          status.health =
   54              OdometryHealth::ERROR;
   55  
   56          return status;
   57      }
   58  
   59      status.age_ns =
   60          now_ns -
   61          sample.timestamp_ns;
   62  
   63      if (
   64          status.age_ns >
   65          stale_threshold_ns_)
   66      {
   67          status.health =
   68              OdometryHealth::STALE;
   69  
   70          return status;
   71      }
   72  
   73      status.health =
   74          OdometryHealth::OK;
   75  
   76      return status;
   77  }
   78  
   79  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/odometry_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | OdometryMonitor::OdometryMonitor( | Call, signature or argument list | Uses OdometryMonitor::OdometryMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryMonitor::OdometryMonitor |
| 6 | uint64_t stale_threshold_ns) | Statement / continuation | Contributes uint64_t stale_threshold_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | : stale_threshold_ns_( | Call, signature or argument list | Uses stale_threshold_ns_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stale_threshold_ns_ |
| 8 | stale_threshold_ns) | Statement / continuation | Contributes stale_threshold_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | OdometryStatus OdometryMonitor::evaluate( | Call, signature or argument list | Uses OdometryMonitor::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryMonitor::evaluate |
| 13 | const OdometrySample& sample, | Statement / continuation | Contributes const OdometrySample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | uint64_t now_ns) const | Statement / continuation | Contributes uint64_t now_ns) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | OdometryStatus status; | Statement / continuation | Contributes OdometryStatus status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | status.now_ns = | Statement / continuation | Contributes status.now_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | now_ns; | Statement / continuation | Contributes now_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | status.timestamp_ns = | Statement / continuation | Contributes status.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | sample.timestamp_ns; | Statement / continuation | Contributes sample.timestamp_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | status.stale_threshold_ns = | Statement / continuation | Contributes status.stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | stale_threshold_ns_; | Statement / continuation | Contributes stale_threshold_ns_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | status.connected = | Statement / continuation | Contributes status.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | sample.connected; | Statement / continuation | Contributes sample.connected; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | status.valid = | Statement / continuation | Contributes status.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | sample.valid; | Statement / continuation | Contributes sample.valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | if (!sample.connected) | Branch, loop or handler | Controls the following block with if (!sample.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | OdometryHealth::DISCONNECTED; | Statement / continuation | Contributes OdometryHealth::DISCONNECTED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if (!sample.valid) | Branch, loop or handler | Controls the following block with if (!sample.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | OdometryHealth::INVALID; | Statement / continuation | Contributes OdometryHealth::INVALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | now_ns &lt; | Statement / continuation | Contributes now_ns &lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | sample.timestamp_ns) | Statement / continuation | Contributes sample.timestamp_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | OdometryHealth::ERROR; | Statement / continuation | Contributes OdometryHealth::ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | status.age_ns = | Statement / continuation | Contributes status.age_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | now_ns - | Statement / continuation | Contributes now_ns - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | sample.timestamp_ns; | Statement / continuation | Contributes sample.timestamp_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | status.age_ns &gt; | Statement / continuation | Contributes status.age_ns &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | stale_threshold_ns_) | Statement / continuation | Contributes stale_threshold_ns_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | OdometryHealth::STALE; | Statement / continuation | Contributes OdometryHealth::STALE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | OdometryHealth::OK; | Statement / continuation | Contributes OdometryHealth::OK; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-df294c0adff1c9"></a>

#### 10.1082 Booster_T2/src/core/odometry_service.cpp

- Package and format — · cpp · mode depends on caller. 62 lines.
- Role odometry service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_odometry_source.hpp](part_076.md#f-fd08337e33358b), [Booster_T2/include/booster_t2/odometry_service.hpp](part_076.md#f-41e81c2b19ad01).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/odometry_service.hpp"
    2  
    3  #include "booster_t2/mock_odometry_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  std::unique_ptr<OdometrySource>
    8  OdometryService::createSource(
    9      StartupProfile profile) const
   10  {
   11      if (
   12          profile ==
   13          StartupProfile::MOCK)
   14      {
   15          return std::make_unique<
   16              MockOdometrySource>();
   17      }
   18  
   19      return nullptr;
   20  }
   21  
   22  OdometrySample
   23  OdometryService::read(
   24      StartupProfile profile) const
   25  {
   26      auto source =
   27          createSource(profile);
   28  
   29      if (source)
   30      {
   31          return source->read();
   32      }
   33  
   34      OdometrySample sample;
   35  
   36      sample.valid = false;
   37  
   38      sample.connected = false;
   39  
   40      if (
   41          profile ==
   42          StartupProfile::REAL_READONLY)
   43      {
   44          sample.source =
   45              "RealOdometer";
   46  
   47          sample.message =
   48              "Use booster_real_odometry_probe with physical T2";
   49  
   50          return sample;
   51      }
   52  
   53      sample.source =
   54          "OdometryService";
   55  
   56      sample.message =
   57          "Odometry unavailable for this profile";
   58  
   59      return sample;
   60  }
   61  
   62  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/odometry_service.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_odometry_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_odometry_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::unique_ptr&lt;OdometrySource&gt; | Statement / continuation | Contributes std::unique_ptr&lt;OdometrySource&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | OdometryService::createSource( | Call, signature or argument list | Uses OdometryService::createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryService::createSource |
| 9 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | StartupProfile::MOCK) | Statement / continuation | Contributes StartupProfile::MOCK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return std::make_unique&lt; | Control transfer | Executes return std::make_unique&lt; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | MockOdometrySource&gt;(); | Call, signature or argument list | Uses MockOdometrySource&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockOdometrySource&gt; |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | OdometrySample | Statement / continuation | Contributes OdometrySample to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | OdometryService::read( | Call, signature or argument list | Uses OdometryService::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryService::read |
| 24 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | auto source = | Statement / continuation | Contributes auto source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | createSource(profile); | Call, signature or argument list | Uses createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createSource |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | if (source) | Branch, loop or handler | Controls the following block with if (source). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | return source-&gt;read(); | Control transfer | Executes return source-&gt;read(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | OdometrySample sample; | Statement / continuation | Contributes OdometrySample sample; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | sample.valid = false; | Assignment / declaration | Sets or initializes state with sample.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | sample.connected = false; | Assignment / declaration | Sets or initializes state with sample.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | StartupProfile::REAL_READONLY) | Statement / continuation | Contributes StartupProfile::REAL_READONLY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "RealOdometer"; | Statement / continuation | Contributes "RealOdometer"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "Use booster_real_odometry_probe with physical T2"; | Statement / continuation | Contributes "Use booster_real_odometry_probe with physical T2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | "OdometryService"; | Statement / continuation | Contributes "OdometryService"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "Odometry unavailable for this profile"; | Statement / continuation | Contributes "Odometry unavailable for this profile"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d8e2b706f02550"></a>

#### 10.1083 Booster_T2/src/core/odometry_state.cpp

- Package and format — · cpp · mode depends on caller. 32 lines.
- Role odometry state — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/odometry_state.hpp](part_076.md#f-2faa1c4be32c28).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/odometry_state.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* odometryHealthToString(
    6      OdometryHealth health)
    7  {
    8      switch (health)
    9      {
   10          case OdometryHealth::UNKNOWN:
   11              return "UNKNOWN";
   12  
   13          case OdometryHealth::OK:
   14              return "OK";
   15  
   16          case OdometryHealth::STALE:
   17              return "STALE";
   18  
   19          case OdometryHealth::DISCONNECTED:
   20              return "DISCONNECTED";
   21  
   22          case OdometryHealth::INVALID:
   23              return "INVALID";
   24  
   25          case OdometryHealth::ERROR:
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
| 1 | #include "booster_t2/odometry_state.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* odometryHealthToString( | Call, signature or argument list | Uses odometryHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | odometryHealthToString |
| 6 | OdometryHealth health) | Statement / continuation | Contributes OdometryHealth health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (health) | Branch, loop or handler | Controls the following block with switch (health). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case OdometryHealth::UNKNOWN: | Branch, loop or handler | Controls the following block with case OdometryHealth::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case OdometryHealth::OK: | Branch, loop or handler | Controls the following block with case OdometryHealth::OK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "OK"; | Control transfer | Executes return "OK"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case OdometryHealth::STALE: | Branch, loop or handler | Controls the following block with case OdometryHealth::STALE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "STALE"; | Control transfer | Executes return "STALE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case OdometryHealth::DISCONNECTED: | Branch, loop or handler | Controls the following block with case OdometryHealth::DISCONNECTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "DISCONNECTED"; | Control transfer | Executes return "DISCONNECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case OdometryHealth::INVALID: | Branch, loop or handler | Controls the following block with case OdometryHealth::INVALID:. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | return "INVALID"; | Control transfer | Executes return "INVALID"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | case OdometryHealth::ERROR: | Branch, loop or handler | Controls the following block with case OdometryHealth::ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | return "ERROR"; | Control transfer | Executes return "ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-13ddcd748c7a9b"></a>

#### 10.1084 Booster_T2/src/core/odometry_store.cpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role odometry store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/odometry_store.hpp](part_076.md#f-b912ab53c3a5da).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/odometry_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void OdometryStore::update(
    6      const OdometrySample& sample)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      sample_ = sample;
   11  }
   12  
   13  OdometrySample OdometryStore::snapshot() const
   14  {
   15      std::lock_guard<std::mutex> lock(mutex_);
   16  
   17      return sample_;
   18  }
   19  
   20  void OdometryStore::clear()
   21  {
   22      std::lock_guard<std::mutex> lock(mutex_);
   23  
   24      sample_ =
   25          OdometrySample{};
   26  }
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/odometry_store.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void OdometryStore::update( | Call, signature or argument list | Uses OdometryStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryStore::update |
| 6 | const OdometrySample& sample) | Statement / continuation | Contributes const OdometrySample& sample) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | sample_ = sample; | Assignment / declaration | Sets or initializes state with sample_ = sample;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | OdometrySample OdometryStore::snapshot() const | Call, signature or argument list | Uses OdometryStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryStore::snapshot |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | return sample_; | Control transfer | Executes return sample_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | void OdometryStore::clear() | Call, signature or argument list | Uses OdometryStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryStore::clear |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | sample_ = | Statement / continuation | Contributes sample_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | OdometrySample{}; | Statement / continuation | Contributes OdometrySample{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-96602ff1c5c9d8"></a>

#### 10.1085 Booster_T2/src/core/odometry_validator.cpp

- Package and format — · cpp · mode depends on caller. 61 lines.
- Role odometry validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/odometry_validator.hpp](part_076.md#f-7e56b06e5aca69).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/odometry_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  OdometryValidator::OdometryValidator(
    8      const OdometryValidationLimits& limits)
    9      : limits_(limits)
   10  {
   11  }
   12  
   13  OdometryValidationResult
   14  OdometryValidator::validate(
   15      const OdometrySample& sample) const
   16  {
   17      OdometryValidationResult result;
   18  
   19      result.finite =
   20          std::isfinite(sample.x) &&
   21          std::isfinite(sample.y) &&
   22          std::isfinite(sample.theta);
   23  
   24      if (!result.finite)
   25      {
   26          result.message =
   27              "Odometry contains non-finite values";
   28  
   29          return result;
   30      }
   31  
   32      result.position_plausible =
   33          std::abs(sample.x) <=
   34              limits_.max_abs_position_m &&
   35          std::abs(sample.y) <=
   36              limits_.max_abs_position_m;
   37  
   38      result.theta_plausible =
   39          std::abs(sample.theta) <=
   40          limits_.max_abs_theta;
   41  
   42      result.overall_valid =
   43          sample.valid &&
   44          result.position_plausible &&
   45          result.theta_plausible;
   46  
   47      if (result.overall_valid)
   48      {
   49          result.message =
   50              "Odometry passes development plausibility checks";
   51      }
   52      else
   53      {
   54          result.message =
   55              "Odometry failed development plausibility checks";
   56      }
   57  
   58      return result;
   59  }
   60  
   61  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/odometry_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | OdometryValidator::OdometryValidator( | Call, signature or argument list | Uses OdometryValidator::OdometryValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryValidator::OdometryValidator |
| 8 | const OdometryValidationLimits& limits) | Statement / continuation | Contributes const OdometryValidationLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | OdometryValidationResult | Statement / continuation | Contributes OdometryValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | OdometryValidator::validate( | Call, signature or argument list | Uses OdometryValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryValidator::validate |
| 15 | const OdometrySample& sample) const | Statement / continuation | Contributes const OdometrySample& sample) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | OdometryValidationResult result; | Statement / continuation | Contributes OdometryValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | result.finite = | Statement / continuation | Contributes result.finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | std::isfinite(sample.x) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 21 | std::isfinite(sample.y) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 22 | std::isfinite(sample.theta); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | if (!result.finite) | Branch, loop or handler | Controls the following block with if (!result.finite). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | "Odometry contains non-finite values"; | Statement / continuation | Contributes "Odometry contains non-finite values"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | result.position_plausible = | Statement / continuation | Contributes result.position_plausible = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | std::abs(sample.x) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 34 | limits_.max_abs_position_m && | Statement / continuation | Contributes limits_.max_abs_position_m && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | std::abs(sample.y) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 36 | limits_.max_abs_position_m; | Statement / continuation | Contributes limits_.max_abs_position_m; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | result.theta_plausible = | Statement / continuation | Contributes result.theta_plausible = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | std::abs(sample.theta) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 40 | limits_.max_abs_theta; | Statement / continuation | Contributes limits_.max_abs_theta; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | result.overall_valid = | Statement / continuation | Contributes result.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | sample.valid && | Statement / continuation | Contributes sample.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | result.position_plausible && | Statement / continuation | Contributes result.position_plausible && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | result.theta_plausible; | Statement / continuation | Contributes result.theta_plausible; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | if (result.overall_valid) | Branch, loop or handler | Controls the following block with if (result.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | "Odometry passes development plausibility checks"; | Statement / continuation | Contributes "Odometry passes development plausibility checks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "Odometry failed development plausibility checks"; | Statement / continuation | Contributes "Odometry failed development plausibility checks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-121e32d50bdc33"></a>

#### 10.1086 Booster_T2/src/core/omni_motion.cpp

- Package and format — · cpp · mode depends on caller. 35 lines.
- Role omni motion — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/omni_motion.hpp](part_076.md#f-536a243b374f39).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/omni_motion.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* omniMotionStatusToString(
    6      OmniMotionStatus status)
    7  {
    8      switch (status)
    9      {
   10          case OmniMotionStatus::UNKNOWN:
   11              return "UNKNOWN";
   12  
   13          case OmniMotionStatus::BLOCKED:
   14              return "BLOCKED";
   15  
   16          case OmniMotionStatus::SUCCESS:
   17              return "SUCCESS";
   18  
   19          case OmniMotionStatus::INVALID_REQUEST:
   20              return "INVALID_REQUEST";
   21  
   22          case OmniMotionStatus::SERVICE_UNAVAILABLE:
   23              return "SERVICE_UNAVAILABLE";
   24  
   25          case OmniMotionStatus::RPC_ERROR:
   26              return "RPC_ERROR";
   27  
   28          case OmniMotionStatus::HARDWARE_UNAVAILABLE:
   29              return "HARDWARE_UNAVAILABLE";
   30      }
   31  
   32      return "UNKNOWN";
   33  }
   34  
   35  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/omni_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* omniMotionStatusToString( | Call, signature or argument list | Uses omniMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | omniMotionStatusToString |
| 6 | OmniMotionStatus status) | Statement / continuation | Contributes OmniMotionStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case OmniMotionStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case OmniMotionStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case OmniMotionStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case OmniMotionStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case OmniMotionStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case OmniMotionStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case OmniMotionStatus::INVALID_REQUEST: | Branch, loop or handler | Controls the following block with case OmniMotionStatus::INVALID_REQUEST:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "INVALID_REQUEST"; | Control transfer | Executes return "INVALID_REQUEST"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case OmniMotionStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case OmniMotionStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | case OmniMotionStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case OmniMotionStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | case OmniMotionStatus::HARDWARE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case OmniMotionStatus::HARDWARE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | return "HARDWARE_UNAVAILABLE"; | Control transfer | Executes return "HARDWARE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-78fde5070ab685"></a>

#### 10.1087 Booster_T2/src/core/omni_motion_formatter.cpp

- Package and format — · cpp · mode depends on caller. 176 lines.
- Role omni motion formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/omni_motion_formatter.hpp](part_076.md#f-9b7ac2a5390a54).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/omni_motion_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  OmniMotionFormatter::toText(
   10      const OmniMotionResult& r) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << std::fixed
   16          << std::setprecision(4)
   17  
   18          << "status="
   19          << omniMotionStatusToString(r.status)
   20          << "\n"
   21  
   22          << "command_authorized="
   23          << (r.command_authorized ? "true" : "false")
   24          << "\n"
   25  
   26          << "command_sent="
   27          << (r.command_sent ? "true" : "false")
   28          << "\n"
   29  
   30          << "stop_sent="
   31          << (r.stop_sent ? "true" : "false")
   32          << "\n"
   33  
   34          << "requested_vx_mps="
   35          << r.requested_vx_mps
   36          << "\n"
   37  
   38          << "requested_vy_mps="
   39          << r.requested_vy_mps
   40          << "\n"
   41  
   42          << "requested_vyaw_rad_s="
   43          << r.requested_vyaw_rad_s
   44          << "\n"
   45  
   46          << "commanded_vx_mps="
   47          << r.commanded_vx_mps
   48          << "\n"
   49  
   50          << "commanded_vy_mps="
   51          << r.commanded_vy_mps
   52          << "\n"
   53  
   54          << "commanded_vyaw_rad_s="
   55          << r.commanded_vyaw_rad_s
   56          << "\n"
   57  
   58          << "duration_ms="
   59          << r.duration_ms
   60          << "\n"
   61  
   62          << "walking_mode_rpc_code="
   63          << r.walking_mode_rpc_code
   64          << "\n"
   65  
   66          << "move_rpc_code="
   67          << r.move_rpc_code
   68          << "\n"
   69  
   70          << "stop_rpc_code="
   71          << r.stop_rpc_code
   72          << "\n"
   73  
   74          << "prepare_mode_rpc_code="
   75          << r.prepare_mode_rpc_code
   76          << "\n"
   77  
   78          << "backend="
   79          << r.backend
   80          << "\n"
   81  
   82          << "message="
   83          << r.message
   84          << "\n";
   85  
   86      return out.str();
   87  }
   88  
   89  std::string
   90  OmniMotionFormatter::toJson(
   91      const OmniMotionResult& r) const
   92  {
   93      std::ostringstream out;
   94  
   95      out
   96          << std::fixed
   97          << std::setprecision(6)
   98  
   99          << "{"
  100  
  101          << "\"status\":\""
  102          << omniMotionStatusToString(r.status)
  103          << "\","
  104  
  105          << "\"command_authorized\":"
  106          << (r.command_authorized ? "true" : "false")
  107          << ","
  108  
  109          << "\"command_sent\":"
  110          << (r.command_sent ? "true" : "false")
  111          << ","
  112  
  113          << "\"stop_sent\":"
  114          << (r.stop_sent ? "true" : "false")
  115          << ","
  116  
  117          << "\"requested\":{"
  118  
  119          << "\"vx\":"
  120          << r.requested_vx_mps
  121          << ","
  122  
  123          << "\"vy\":"
  124          << r.requested_vy_mps
  125          << ","
  126  
  127          << "\"vyaw\":"
  128          << r.requested_vyaw_rad_s
  129  
  130          << "},"
  131  
  132          << "\"commanded\":{"
  133  
  134          << "\"vx\":"
  135          << r.commanded_vx_mps
  136          << ","
  137  
  138          << "\"vy\":"
  139          << r.commanded_vy_mps
  140          << ","
  141  
  142          << "\"vyaw\":"
  143          << r.commanded_vyaw_rad_s
  144  
  145          << "},"
  146  
  147          << "\"duration_ms\":"
  148          << r.duration_ms
  149          << ","
  150  
  151          << "\"walking_mode_rpc_code\":"
  152          << r.walking_mode_rpc_code
  153          << ","
  154  
  155          << "\"move_rpc_code\":"
  156          << r.move_rpc_code
  157          << ","
  158  
  159          << "\"stop_rpc_code\":"
  160          << r.stop_rpc_code
  161          << ","
  162  
  163          << "\"prepare_mode_rpc_code\":"
  164          << r.prepare_mode_rpc_code
  165          << ","
  166  
  167          << "\"backend\":\""
  168          << r.backend
  169          << "\""
  170  
  171          << "}";
  172  
  173      return out.str();
  174  }
  175  
  176  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/omni_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | OmniMotionFormatter::toText( | Call, signature or argument list | Uses OmniMotionFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionFormatter::toText |
| 10 | const OmniMotionResult& r) const | Statement / continuation | Contributes const OmniMotionResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; omniMotionStatusToString(r.status) | Call, signature or argument list | Uses omniMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | omniMotionStatusToString |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "command_authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "command_sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "stop_sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; (r.stop_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.stop_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "requested_vx_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "requested_vx_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; r.requested_vx_mps | JSX or markup | Contributes &lt;&lt; r.requested_vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "requested_vy_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "requested_vy_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; r.requested_vy_mps | JSX or markup | Contributes &lt;&lt; r.requested_vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;&lt; "requested_vyaw_rad_s=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "requested_vyaw_rad_s=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; r.requested_vyaw_rad_s | JSX or markup | Contributes &lt;&lt; r.requested_vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | &lt;&lt; "commanded_vx_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commanded_vx_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; r.commanded_vx_mps | JSX or markup | Contributes &lt;&lt; r.commanded_vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;&lt; "commanded_vy_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commanded_vy_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; r.commanded_vy_mps | JSX or markup | Contributes &lt;&lt; r.commanded_vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | &lt;&lt; "commanded_vyaw_rad_s=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commanded_vyaw_rad_s=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | &lt;&lt; r.commanded_vyaw_rad_s | JSX or markup | Contributes &lt;&lt; r.commanded_vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | &lt;&lt; "duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;&lt; r.duration_ms | JSX or markup | Contributes &lt;&lt; r.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | &lt;&lt; "walking_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "walking_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; r.walking_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.walking_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | &lt;&lt; "move_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "move_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | &lt;&lt; r.move_rpc_code | JSX or markup | Contributes &lt;&lt; r.move_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | &lt;&lt; "stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | &lt;&lt; r.stop_rpc_code | JSX or markup | Contributes &lt;&lt; r.stop_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | &lt;&lt; "prepare_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "prepare_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 | &lt;&lt; r.prepare_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.prepare_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | &lt;&lt; r.message | JSX or markup | Contributes &lt;&lt; r.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | OmniMotionFormatter::toJson( | Call, signature or argument list | Uses OmniMotionFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionFormatter::toJson |
| 91 | const OmniMotionResult& r) const | Statement / continuation | Contributes const OmniMotionResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; omniMotionStatusToString(r.status) | Call, signature or argument list | Uses omniMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | omniMotionStatusToString |
| 103 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | &lt;&lt; "\\"command_authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | &lt;&lt; "\\"command_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | &lt;&lt; "\\"stop_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; (r.stop_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.stop_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | &lt;&lt; "\\"requested\\":{" | JSX or markup | Contributes &lt;&lt; "\\"requested\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | &lt;&lt; "\\"vx\\":" | JSX or markup | Contributes &lt;&lt; "\\"vx\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; r.requested_vx_mps | JSX or markup | Contributes &lt;&lt; r.requested_vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | &lt;&lt; "\\"vy\\":" | JSX or markup | Contributes &lt;&lt; "\\"vy\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; r.requested_vy_mps | JSX or markup | Contributes &lt;&lt; r.requested_vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | &lt;&lt; "\\"vyaw\\":" | JSX or markup | Contributes &lt;&lt; "\\"vyaw\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; r.requested_vyaw_rad_s | JSX or markup | Contributes &lt;&lt; r.requested_vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | &lt;&lt; "\\"commanded\\":{" | JSX or markup | Contributes &lt;&lt; "\\"commanded\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | &lt;&lt; "\\"vx\\":" | JSX or markup | Contributes &lt;&lt; "\\"vx\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; r.commanded_vx_mps | JSX or markup | Contributes &lt;&lt; r.commanded_vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | &lt;&lt; "\\"vy\\":" | JSX or markup | Contributes &lt;&lt; "\\"vy\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; r.commanded_vy_mps | JSX or markup | Contributes &lt;&lt; r.commanded_vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | &lt;&lt; "\\"vyaw\\":" | JSX or markup | Contributes &lt;&lt; "\\"vyaw\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; r.commanded_vyaw_rad_s | JSX or markup | Contributes &lt;&lt; r.commanded_vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | &lt;&lt; "\\"duration_ms\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ms\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; r.duration_ms | JSX or markup | Contributes &lt;&lt; r.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | &lt;&lt; "\\"walking_mode_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"walking_mode_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; r.walking_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.walking_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | &lt;&lt; "\\"move_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"move_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 | &lt;&lt; r.move_rpc_code | JSX or markup | Contributes &lt;&lt; r.move_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | &lt;&lt; "\\"stop_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; r.stop_rpc_code | JSX or markup | Contributes &lt;&lt; r.stop_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | &lt;&lt; "\\"prepare_mode_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"prepare_mode_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 | &lt;&lt; r.prepare_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.prepare_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | &lt;&lt; "\\"backend\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4e717c8d4d629d"></a>

#### 10.1088 Booster_T2/src/core/omni_motion_gate.cpp

- Package and format — · cpp · mode depends on caller. 29 lines.
- Role omni motion gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/omni_motion_gate.hpp](part_076.md#f-e934d4511f5cad).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/omni_motion_gate.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool OmniMotionGate::authorized(
    6      const OmniMotionRequest& request) const
    7  {
    8      const bool nonzero_command =
    9          request.vx_mps != 0.0F ||
   10          request.vy_mps != 0.0F ||
   11          request.vyaw_rad_s != 0.0F;
   12  
   13      if (!nonzero_command)
   14      {
   15          return false;
   16      }
   17  
   18      if (request.duration_ms == 0)
   19      {
   20          return false;
   21      }
   22  
   23      return
   24          request.enable_hardware &&
   25          request.enable_commands &&
   26          request.explicit_execute;
   27  }
   28  
   29  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/omni_motion_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool OmniMotionGate::authorized( | Call, signature or argument list | Uses OmniMotionGate::authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionGate::authorized |
| 6 | const OmniMotionRequest& request) const | Statement / continuation | Contributes const OmniMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | const bool nonzero_command = | Statement / continuation | Contributes const bool nonzero_command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | request.vx_mps != 0.0F \|\| | Statement / continuation | Contributes request.vx_mps != 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | request.vy_mps != 0.0F \|\| | Statement / continuation | Contributes request.vy_mps != 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | request.vyaw_rad_s != 0.0F; | Statement / continuation | Contributes request.vyaw_rad_s != 0.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | if (!nonzero_command) | Branch, loop or handler | Controls the following block with if (!nonzero_command). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | if (request.duration_ms == 0) | Branch, loop or handler | Controls the following block with if (request.duration_ms == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | request.enable_hardware && | Statement / continuation | Contributes request.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | request.enable_commands && | Statement / continuation | Contributes request.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | request.explicit_execute; | Statement / continuation | Contributes request.explicit_execute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-943fbf921f224b"></a>

#### 10.1089 Booster_T2/src/core/omni_motion_service.cpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role omni motion service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_omni_motion_controller.hpp](part_076.md#f-b59e37944893d5), [Booster_T2/include/booster_t2/omni_motion_service.hpp](part_076.md#f-9f3586c95366b5).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/omni_motion_service.hpp"
    2  
    3  #include "booster_t2/mock_omni_motion_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  OmniMotionResult
    8  OmniMotionService::executeMock(
    9      const OmniMotionRequest& request) const
   10  {
   11      MockOmniMotionController controller;
   12  
   13      return controller.execute(request);
   14  }
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/omni_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_omni_motion_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_omni_motion_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | OmniMotionResult | Statement / continuation | Contributes OmniMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | OmniMotionService::executeMock( | Call, signature or argument list | Uses OmniMotionService::executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionService::executeMock |
| 9 | const OmniMotionRequest& request) const | Statement / continuation | Contributes const OmniMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | MockOmniMotionController controller; | Statement / continuation | Contributes MockOmniMotionController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b127d9a53e0889"></a>

#### 10.1090 Booster_T2/src/core/omni_motion_store.cpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role omni motion store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/omni_motion_store.hpp](part_076.md#f-c8ca714c0f3e03).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/omni_motion_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void OmniMotionStore::update(
    6      const OmniMotionResult& result)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      result_ = result;
   11  }
   12  
   13  OmniMotionResult
   14  OmniMotionStore::snapshot() const
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      return result_;
   19  }
   20  
   21  void OmniMotionStore::clear()
   22  {
   23      std::lock_guard<std::mutex> lock(mutex_);
   24  
   25      result_ = OmniMotionResult{};
   26  }
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/omni_motion_store.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void OmniMotionStore::update( | Call, signature or argument list | Uses OmniMotionStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionStore::update |
| 6 | const OmniMotionResult& result) | Statement / continuation | Contributes const OmniMotionResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | OmniMotionResult | Statement / continuation | Contributes OmniMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | OmniMotionStore::snapshot() const | Call, signature or argument list | Uses OmniMotionStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionStore::snapshot |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | void OmniMotionStore::clear() | Call, signature or argument list | Uses OmniMotionStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionStore::clear |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | result_ = OmniMotionResult{}; | Assignment / declaration | Sets or initializes state with result_ = OmniMotionResult{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-996563ead2fd78"></a>

#### 10.1091 Booster_T2/src/core/omni_motion_validator.cpp

- Package and format — · cpp · mode depends on caller. 63 lines.
- Role omni motion validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/omni_motion_validator.hpp](part_076.md#f-cfc0fe5b6d0681).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/omni_motion_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  OmniMotionValidator::
    8  OmniMotionValidator(
    9      const OmniMotionValidationLimits& limits)
   10      : limits_(limits)
   11  {
   12  }
   13  
   14  OmniMotionValidationResult
   15  OmniMotionValidator::validate(
   16      const OmniMotionRequest& request) const
   17  {
   18      OmniMotionValidationResult result;
   19  
   20      result.finite =
   21          std::isfinite(request.vx_mps) &&
   22          std::isfinite(request.vy_mps) &&
   23          std::isfinite(request.vyaw_rad_s);
   24  
   25      result.nonzero_command =
   26          request.vx_mps != 0.0F ||
   27          request.vy_mps != 0.0F ||
   28          request.vyaw_rad_s != 0.0F;
   29  
   30      result.vx_valid =
   31          std::fabs(request.vx_mps) <=
   32          limits_.max_abs_vx_mps;
   33  
   34      result.vy_valid =
   35          std::fabs(request.vy_mps) <=
   36          limits_.max_abs_vy_mps;
   37  
   38      result.vyaw_valid =
   39          std::fabs(request.vyaw_rad_s) <=
   40          limits_.max_abs_vyaw_rad_s;
   41  
   42      result.duration_valid =
   43          request.duration_ms > 0 &&
   44          request.duration_ms <=
   45              limits_.max_duration_ms;
   46  
   47      result.overall_valid =
   48          result.finite &&
   49          result.nonzero_command &&
   50          result.vx_valid &&
   51          result.vy_valid &&
   52          result.vyaw_valid &&
   53          result.duration_valid;
   54  
   55      result.message =
   56          result.overall_valid
   57              ? "Omnidirectional motion request valid"
   58              : "Omnidirectional motion request rejected";
   59  
   60      return result;
   61  }
   62  
   63  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/omni_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | OmniMotionValidator:: | Statement / continuation | Contributes OmniMotionValidator:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | OmniMotionValidator( | Call, signature or argument list | Uses OmniMotionValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionValidator |
| 9 | const OmniMotionValidationLimits& limits) | Statement / continuation | Contributes const OmniMotionValidationLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | OmniMotionValidationResult | Statement / continuation | Contributes OmniMotionValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | OmniMotionValidator::validate( | Call, signature or argument list | Uses OmniMotionValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionValidator::validate |
| 16 | const OmniMotionRequest& request) const | Statement / continuation | Contributes const OmniMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | OmniMotionValidationResult result; | Statement / continuation | Contributes OmniMotionValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.finite = | Statement / continuation | Contributes result.finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | std::isfinite(request.vx_mps) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 22 | std::isfinite(request.vy_mps) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 23 | std::isfinite(request.vyaw_rad_s); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | result.nonzero_command = | Statement / continuation | Contributes result.nonzero_command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | request.vx_mps != 0.0F \|\| | Statement / continuation | Contributes request.vx_mps != 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | request.vy_mps != 0.0F \|\| | Statement / continuation | Contributes request.vy_mps != 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | request.vyaw_rad_s != 0.0F; | Statement / continuation | Contributes request.vyaw_rad_s != 0.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | result.vx_valid = | Statement / continuation | Contributes result.vx_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | std::fabs(request.vx_mps) &lt;= | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 32 | limits_.max_abs_vx_mps; | Statement / continuation | Contributes limits_.max_abs_vx_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | result.vy_valid = | Statement / continuation | Contributes result.vy_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | std::fabs(request.vy_mps) &lt;= | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 36 | limits_.max_abs_vy_mps; | Statement / continuation | Contributes limits_.max_abs_vy_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | result.vyaw_valid = | Statement / continuation | Contributes result.vyaw_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | std::fabs(request.vyaw_rad_s) &lt;= | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 40 | limits_.max_abs_vyaw_rad_s; | Statement / continuation | Contributes limits_.max_abs_vyaw_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | result.duration_valid = | Statement / continuation | Contributes result.duration_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | request.duration_ms &gt; 0 && | Statement / continuation | Contributes request.duration_ms &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | request.duration_ms &lt;= | Statement / continuation | Contributes request.duration_ms &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | limits_.max_duration_ms; | Statement / continuation | Contributes limits_.max_duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | result.overall_valid = | Statement / continuation | Contributes result.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | result.finite && | Statement / continuation | Contributes result.finite && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | result.nonzero_command && | Statement / continuation | Contributes result.nonzero_command && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | result.vx_valid && | Statement / continuation | Contributes result.vx_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | result.vy_valid && | Statement / continuation | Contributes result.vy_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | result.vyaw_valid && | Statement / continuation | Contributes result.vyaw_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | result.duration_valid; | Statement / continuation | Contributes result.duration_valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | result.overall_valid | Statement / continuation | Contributes result.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | ? "Omnidirectional motion request valid" | Statement / continuation | Contributes ? "Omnidirectional motion request valid" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | : "Omnidirectional motion request rejected"; | Statement / continuation | Contributes : "Omnidirectional motion request rejected"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a4a05f63902c3b"></a>

#### 10.1092 Booster_T2/src/core/posture_control.cpp

- Package and format — · cpp · mode depends on caller. 53 lines.
- Role posture control — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/posture_control.hpp](part_076.md#f-839485d12e06cc).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/posture_control.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* postureCommandToString(
    6      PostureCommand command)
    7  {
    8      switch (command)
    9      {
   10          case PostureCommand::NONE:
   11              return "NONE";
   12  
   13          case PostureCommand::ENTER_PREPARE:
   14              return "ENTER_PREPARE";
   15  
   16          case PostureCommand::GET_UP:
   17              return "GET_UP";
   18      }
   19  
   20      return "UNKNOWN";
   21  }
   22  
   23  const char* postureCommandStatusToString(
   24      PostureCommandStatus status)
   25  {
   26      switch (status)
   27      {
   28          case PostureCommandStatus::UNKNOWN:
   29              return "UNKNOWN";
   30  
   31          case PostureCommandStatus::READY:
   32              return "READY";
   33  
   34          case PostureCommandStatus::BLOCKED:
   35              return "BLOCKED";
   36  
   37          case PostureCommandStatus::SUCCESS:
   38              return "SUCCESS";
   39  
   40          case PostureCommandStatus::SERVICE_UNAVAILABLE:
   41              return "SERVICE_UNAVAILABLE";
   42  
   43          case PostureCommandStatus::RPC_ERROR:
   44              return "RPC_ERROR";
   45  
   46          case PostureCommandStatus::HARDWARE_UNAVAILABLE:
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
| 1 | #include "booster_t2/posture_control.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* postureCommandToString( | Call, signature or argument list | Uses postureCommandToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postureCommandToString |
| 6 | PostureCommand command) | Statement / continuation | Contributes PostureCommand command) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (command) | Branch, loop or handler | Controls the following block with switch (command). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case PostureCommand::NONE: | Branch, loop or handler | Controls the following block with case PostureCommand::NONE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "NONE"; | Control transfer | Executes return "NONE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case PostureCommand::ENTER_PREPARE: | Branch, loop or handler | Controls the following block with case PostureCommand::ENTER_PREPARE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "ENTER_PREPARE"; | Control transfer | Executes return "ENTER_PREPARE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case PostureCommand::GET_UP: | Branch, loop or handler | Controls the following block with case PostureCommand::GET_UP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "GET_UP"; | Control transfer | Executes return "GET_UP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const char* postureCommandStatusToString( | Call, signature or argument list | Uses postureCommandStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postureCommandStatusToString |
| 24 | PostureCommandStatus status) | Statement / continuation | Contributes PostureCommandStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | case PostureCommandStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case PostureCommandStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | case PostureCommandStatus::READY: | Branch, loop or handler | Controls the following block with case PostureCommandStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | case PostureCommandStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case PostureCommandStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case PostureCommandStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case PostureCommandStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | case PostureCommandStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case PostureCommandStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | case PostureCommandStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case PostureCommandStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | case PostureCommandStatus::HARDWARE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case PostureCommandStatus::HARDWARE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | return "HARDWARE_UNAVAILABLE"; | Control transfer | Executes return "HARDWARE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-fb6677e4dee942"></a>

#### 10.1093 Booster_T2/src/core/posture_formatter.cpp

- Package and format — · cpp · mode depends on caller. 113 lines.
- Role posture formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/posture_formatter.hpp](part_076.md#f-b4a582a66abb83).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/posture_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string PostureFormatter::toText(
    8      const PostureCommandResult& r) const
    9  {
   10      std::ostringstream out;
   11  
   12      out
   13          << "command="
   14          << postureCommandToString(r.command)
   15          << "\n"
   16  
   17          << "status="
   18          << postureCommandStatusToString(r.status)
   19          << "\n"
   20  
   21          << "command_authorized="
   22          << (r.command_authorized ? "true" : "false")
   23          << "\n"
   24  
   25          << "command_sent="
   26          << (r.command_sent ? "true" : "false")
   27          << "\n"
   28  
   29          << "rpc_code="
   30          << r.rpc_code
   31          << "\n"
   32  
   33          << "mode_before="
   34          << r.mode_before
   35          << "\n"
   36  
   37          << "mode_after="
   38          << r.mode_after
   39          << "\n"
   40  
   41          << "body_control_before="
   42          << r.body_control_before
   43          << "\n"
   44  
   45          << "body_control_after="
   46          << r.body_control_after
   47          << "\n"
   48  
   49          << "backend="
   50          << r.backend
   51          << "\n"
   52  
   53          << "message="
   54          << r.message
   55          << "\n";
   56  
   57      return out.str();
   58  }
   59  
   60  std::string PostureFormatter::toJson(
   61      const PostureCommandResult& r) const
   62  {
   63      std::ostringstream out;
   64  
   65      out
   66          << "{"
   67  
   68          << "\"command\":\""
   69          << postureCommandToString(r.command)
   70          << "\","
   71  
   72          << "\"status\":\""
   73          << postureCommandStatusToString(r.status)
   74          << "\","
   75  
   76          << "\"command_authorized\":"
   77          << (r.command_authorized ? "true" : "false")
   78          << ","
   79  
   80          << "\"command_sent\":"
   81          << (r.command_sent ? "true" : "false")
   82          << ","
   83  
   84          << "\"rpc_code\":"
   85          << r.rpc_code
   86          << ","
   87  
   88          << "\"mode_before\":"
   89          << r.mode_before
   90          << ","
   91  
   92          << "\"mode_after\":"
   93          << r.mode_after
   94          << ","
   95  
   96          << "\"body_control_before\":"
   97          << r.body_control_before
   98          << ","
   99  
  100          << "\"body_control_after\":"
  101          << r.body_control_after
  102          << ","
  103  
  104          << "\"backend\":\""
  105          << r.backend
  106          << "\""
  107  
  108          << "}";
  109  
  110      return out.str();
  111  }
  112  
  113  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/posture_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string PostureFormatter::toText( | Call, signature or argument list | Uses PostureFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PostureFormatter::toText |
| 8 | const PostureCommandResult& r) const | Statement / continuation | Contributes const PostureCommandResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | &lt;&lt; "command=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | &lt;&lt; postureCommandToString(r.command) | Call, signature or argument list | Uses postureCommandToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postureCommandToString |
| 15 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | &lt;&lt; postureCommandStatusToString(r.status) | Call, signature or argument list | Uses postureCommandStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postureCommandStatusToString |
| 19 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | &lt;&lt; "command_authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | &lt;&lt; "command_sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | &lt;&lt; "rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | &lt;&lt; r.rpc_code | JSX or markup | Contributes &lt;&lt; r.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | &lt;&lt; "mode_before=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mode_before=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;&lt; r.mode_before | JSX or markup | Contributes &lt;&lt; r.mode_before to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | &lt;&lt; "mode_after=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mode_after=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | &lt;&lt; r.mode_after | JSX or markup | Contributes &lt;&lt; r.mode_after to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | &lt;&lt; "body_control_before=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "body_control_before=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | &lt;&lt; r.body_control_before | JSX or markup | Contributes &lt;&lt; r.body_control_before to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | &lt;&lt; "body_control_after=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "body_control_after=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; r.body_control_after | JSX or markup | Contributes &lt;&lt; r.body_control_after to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | &lt;&lt; r.message | JSX or markup | Contributes &lt;&lt; r.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | std::string PostureFormatter::toJson( | Call, signature or argument list | Uses PostureFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PostureFormatter::toJson |
| 61 | const PostureCommandResult& r) const | Statement / continuation | Contributes const PostureCommandResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | &lt;&lt; "\\"command\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"command\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; postureCommandToString(r.command) | Call, signature or argument list | Uses postureCommandToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postureCommandToString |
| 70 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | &lt;&lt; postureCommandStatusToString(r.status) | Call, signature or argument list | Uses postureCommandStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postureCommandStatusToString |
| 74 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | &lt;&lt; "\\"command_authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | &lt;&lt; "\\"command_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | &lt;&lt; "\\"rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; r.rpc_code | JSX or markup | Contributes &lt;&lt; r.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | &lt;&lt; "\\"mode_before\\":" | JSX or markup | Contributes &lt;&lt; "\\"mode_before\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; r.mode_before | JSX or markup | Contributes &lt;&lt; r.mode_before to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | &lt;&lt; "\\"mode_after\\":" | JSX or markup | Contributes &lt;&lt; "\\"mode_after\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; r.mode_after | JSX or markup | Contributes &lt;&lt; r.mode_after to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | &lt;&lt; "\\"body_control_before\\":" | JSX or markup | Contributes &lt;&lt; "\\"body_control_before\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; r.body_control_before | JSX or markup | Contributes &lt;&lt; r.body_control_before to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | &lt;&lt; "\\"body_control_after\\":" | JSX or markup | Contributes &lt;&lt; "\\"body_control_after\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;&lt; r.body_control_after | JSX or markup | Contributes &lt;&lt; r.body_control_after to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | &lt;&lt; "\\"backend\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8940c035697a74"></a>

#### 10.1094 Booster_T2/src/core/posture_gate.cpp

- Package and format — · cpp · mode depends on caller. 21 lines.
- Role posture gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/posture_gate.hpp](part_076.md#f-e5f5c22601e879).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/posture_gate.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool PostureGate::authorized(
    6      const PostureCommandRequest& request) const
    7  {
    8      if (
    9          request.command ==
   10          PostureCommand::NONE)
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
| 1 | #include "booster_t2/posture_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool PostureGate::authorized( | Call, signature or argument list | Uses PostureGate::authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PostureGate::authorized |
| 6 | const PostureCommandRequest& request) const | Statement / continuation | Contributes const PostureCommandRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | request.command == | Statement / continuation | Contributes request.command == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | PostureCommand::NONE) | Statement / continuation | Contributes PostureCommand::NONE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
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

<a id="f-639b98c75e320f"></a>

#### 10.1095 Booster_T2/src/core/posture_service.cpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role posture service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_posture_controller.hpp](part_076.md#f-a7d7472c1731f4), [Booster_T2/include/booster_t2/posture_service.hpp](part_076.md#f-bba6b949726bbb).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/posture_service.hpp"
    2  
    3  #include "booster_t2/mock_posture_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  PostureCommandResult
    8  PostureService::executeMock(
    9      const PostureCommandRequest& request) const
   10  {
   11      MockPostureController controller;
   12  
   13      return controller.execute(request);
   14  }
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/posture_service.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_posture_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_posture_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | PostureCommandResult | Statement / continuation | Contributes PostureCommandResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | PostureService::executeMock( | Call, signature or argument list | Uses PostureService::executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PostureService::executeMock |
| 9 | const PostureCommandRequest& request) const | Statement / continuation | Contributes const PostureCommandRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | MockPostureController controller; | Statement / continuation | Contributes MockPostureController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8dc144a7c20874"></a>

#### 10.1096 Booster_T2/src/core/posture_store.cpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role posture store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/posture_store.hpp](part_076.md#f-f95f0bd127a443).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/posture_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void PostureStore::update(
    6      const PostureCommandResult& result)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9      result_ = result;
   10  }
   11  
   12  PostureCommandResult
   13  PostureStore::snapshot() const
   14  {
   15      std::lock_guard<std::mutex> lock(mutex_);
   16      return result_;
   17  }
   18  
   19  void PostureStore::clear()
   20  {
   21      std::lock_guard<std::mutex> lock(mutex_);
   22      result_ = PostureCommandResult{};
   23  }
   24  
   25  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/posture_store.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void PostureStore::update( | Call, signature or argument list | Uses PostureStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PostureStore::update |
| 6 | const PostureCommandResult& result) | Statement / continuation | Contributes const PostureCommandResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | PostureCommandResult | Statement / continuation | Contributes PostureCommandResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | PostureStore::snapshot() const | Call, signature or argument list | Uses PostureStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PostureStore::snapshot |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 16 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | void PostureStore::clear() | Call, signature or argument list | Uses PostureStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PostureStore::clear |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 22 | result_ = PostureCommandResult{}; | Assignment / declaration | Sets or initializes state with result_ = PostureCommandResult{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-89731adcc6f858"></a>

#### 10.1097 Booster_T2/src/core/profile.cpp

- Package and format — · cpp · mode depends on caller. 47 lines.
- Role profile — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/profile.hpp](part_076.md#f-b47343b10b66b1).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/profile.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* toString(
    6      StartupProfile profile)
    7  {
    8      switch (profile)
    9      {
   10          case StartupProfile::MOCK:
   11              return "mock";
   12  
   13          case StartupProfile::REAL_READONLY:
   14              return "real-readonly";
   15  
   16          case StartupProfile::REAL_COMMAND:
   17              return "real-command";
   18  
   19          case StartupProfile::UNKNOWN:
   20              return "unknown";
   21      }
   22  
   23      return "unknown";
   24  }
   25  
   26  StartupProfile profileFromString(
   27      const std::string& value)
   28  {
   29      if (value == "mock")
   30      {
   31          return StartupProfile::MOCK;
   32      }
   33  
   34      if (value == "real-readonly")
   35      {
   36          return StartupProfile::REAL_READONLY;
   37      }
   38  
   39      if (value == "real-command")
   40      {
   41          return StartupProfile::REAL_COMMAND;
   42      }
   43  
   44      return StartupProfile::UNKNOWN;
   45  }
   46  
   47  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* toString( | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 6 | StartupProfile profile) | Statement / continuation | Contributes StartupProfile profile) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (profile) | Branch, loop or handler | Controls the following block with switch (profile). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case StartupProfile::MOCK: | Branch, loop or handler | Controls the following block with case StartupProfile::MOCK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "mock"; | Control transfer | Executes return "mock"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case StartupProfile::REAL_READONLY: | Branch, loop or handler | Controls the following block with case StartupProfile::REAL_READONLY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "real-readonly"; | Control transfer | Executes return "real-readonly"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case StartupProfile::REAL_COMMAND: | Branch, loop or handler | Controls the following block with case StartupProfile::REAL_COMMAND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "real-command"; | Control transfer | Executes return "real-command"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case StartupProfile::UNKNOWN: | Branch, loop or handler | Controls the following block with case StartupProfile::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "unknown"; | Control transfer | Executes return "unknown"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | return "unknown"; | Control transfer | Executes return "unknown"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | StartupProfile profileFromString( | Call, signature or argument list | Uses profileFromString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | profileFromString |
| 27 | const std::string& value) | Statement / continuation | Contributes const std::string& value) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | if (value == "mock") | Branch, loop or handler | Controls the following block with if (value == "mock"). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | return StartupProfile::MOCK; | Control transfer | Executes return StartupProfile::MOCK; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | if (value == "real-readonly") | Branch, loop or handler | Controls the following block with if (value == "real-readonly"). | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | return StartupProfile::REAL_READONLY; | Control transfer | Executes return StartupProfile::REAL_READONLY; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | if (value == "real-command") | Branch, loop or handler | Controls the following block with if (value == "real-command"). | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | return StartupProfile::REAL_COMMAND; | Control transfer | Executes return StartupProfile::REAL_COMMAND; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | return StartupProfile::UNKNOWN; | Control transfer | Executes return StartupProfile::UNKNOWN; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

