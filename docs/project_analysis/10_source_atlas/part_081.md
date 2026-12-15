# Source atlas · Part 81

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_080.md) · [Next part](part_082.md)

<a id="f-c6173f9d776cb5"></a>

#### 10.1098 Booster_T2/src/core/remote_controller_formatter.cpp

- Package and format — · cpp · mode depends on caller. 180 lines.
- Role remote controller formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/remote_controller_formatter.hpp](part_076.md#f-12cbd10ea6350f).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/remote_controller_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  RemoteControllerFormatter::toText(
   10      const RemoteControllerSample& s,
   11      const RemoteControllerStatus& h,
   12      const RemoteControllerValidationResult& v) const
   13  {
   14      std::ostringstream out;
   15  
   16      out
   17          << std::fixed
   18          << std::setprecision(4)
   19  
   20          << "health="
   21          << remoteControllerHealthToString(h.health)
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
   32          << "event="
   33          << s.event
   34          << "\n"
   35  
   36          << "event_name="
   37          << remoteControllerEventToString(s.event)
   38          << "\n"
   39  
   40          << "lx=" << s.lx << "\n"
   41          << "ly=" << s.ly << "\n"
   42          << "rx=" << s.rx << "\n"
   43          << "ry=" << s.ry << "\n"
   44  
   45          << "a=" << s.a << "\n"
   46          << "b=" << s.b << "\n"
   47          << "x=" << s.x << "\n"
   48          << "y=" << s.y << "\n"
   49  
   50          << "lb=" << s.lb << "\n"
   51          << "rb=" << s.rb << "\n"
   52          << "lt=" << s.lt << "\n"
   53          << "rt=" << s.rt << "\n"
   54  
   55          << "ls=" << s.ls << "\n"
   56          << "rs=" << s.rs << "\n"
   57  
   58          << "back=" << s.back << "\n"
   59          << "start=" << s.start << "\n"
   60  
   61          << "hat_c=" << s.hat_c << "\n"
   62          << "hat_u=" << s.hat_u << "\n"
   63          << "hat_d=" << s.hat_d << "\n"
   64          << "hat_l=" << s.hat_l << "\n"
   65          << "hat_r=" << s.hat_r << "\n"
   66  
   67          << "hat_lu=" << s.hat_lu << "\n"
   68          << "hat_ld=" << s.hat_ld << "\n"
   69          << "hat_ru=" << s.hat_ru << "\n"
   70          << "hat_rd=" << s.hat_rd << "\n"
   71  
   72          << "reserved="
   73          << static_cast<unsigned int>(s.reserved)
   74          << "\n"
   75  
   76          << "axes_in_range="
   77          << (v.axes_in_range ? "true" : "false")
   78          << "\n"
   79  
   80          << "validation="
   81          << (v.overall_valid ? "PASS" : "FAIL")
   82          << "\n"
   83  
   84          << "source="
   85          << s.source
   86          << "\n";
   87  
   88      return out.str();
   89  }
   90  
   91  std::string
   92  RemoteControllerFormatter::toJson(
   93      const RemoteControllerSample& s,
   94      const RemoteControllerStatus& h,
   95      const RemoteControllerValidationResult& v) const
   96  {
   97      std::ostringstream out;
   98  
   99      out
  100          << std::fixed
  101          << std::setprecision(6)
  102  
  103          << "{"
  104  
  105          << "\"health\":\""
  106          << remoteControllerHealthToString(h.health)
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
  117          << "\"event\":"
  118          << s.event
  119          << ","
  120  
  121          << "\"event_name\":\""
  122          << remoteControllerEventToString(s.event)
  123          << "\","
  124  
  125          << "\"axes\":{"
  126          << "\"lx\":" << s.lx << ","
  127          << "\"ly\":" << s.ly << ","
  128          << "\"rx\":" << s.rx << ","
  129          << "\"ry\":" << s.ry
  130          << "},"
  131  
  132          << "\"buttons\":{"
  133          << "\"a\":" << (s.a ? "true" : "false") << ","
  134          << "\"b\":" << (s.b ? "true" : "false") << ","
  135          << "\"x\":" << (s.x ? "true" : "false") << ","
  136          << "\"y\":" << (s.y ? "true" : "false") << ","
  137          << "\"lb\":" << (s.lb ? "true" : "false") << ","
  138          << "\"rb\":" << (s.rb ? "true" : "false") << ","
  139          << "\"lt\":" << (s.lt ? "true" : "false") << ","
  140          << "\"rt\":" << (s.rt ? "true" : "false") << ","
  141          << "\"ls\":" << (s.ls ? "true" : "false") << ","
  142          << "\"rs\":" << (s.rs ? "true" : "false") << ","
  143          << "\"back\":" << (s.back ? "true" : "false") << ","
  144          << "\"start\":" << (s.start ? "true" : "false")
  145          << "},"
  146  
  147          << "\"hat\":{"
  148          << "\"c\":" << (s.hat_c ? "true" : "false") << ","
  149          << "\"u\":" << (s.hat_u ? "true" : "false") << ","
  150          << "\"d\":" << (s.hat_d ? "true" : "false") << ","
  151          << "\"l\":" << (s.hat_l ? "true" : "false") << ","
  152          << "\"r\":" << (s.hat_r ? "true" : "false") << ","
  153          << "\"lu\":" << (s.hat_lu ? "true" : "false") << ","
  154          << "\"ld\":" << (s.hat_ld ? "true" : "false") << ","
  155          << "\"ru\":" << (s.hat_ru ? "true" : "false") << ","
  156          << "\"rd\":" << (s.hat_rd ? "true" : "false")
  157          << "},"
  158  
  159          << "\"reserved\":"
  160          << static_cast<unsigned int>(s.reserved)
  161          << ","
  162  
  163          << "\"axes_in_range\":"
  164          << (v.axes_in_range ? "true" : "false")
  165          << ","
  166  
  167          << "\"validation_pass\":"
  168          << (v.overall_valid ? "true" : "false")
  169          << ","
  170  
  171          << "\"source\":\""
  172          << s.source
  173          << "\""
  174  
  175          << "}";
  176  
  177      return out.str();
  178  }
  179  
  180  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/remote_controller_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | RemoteControllerFormatter::toText( | Call, signature or argument list | Uses RemoteControllerFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerFormatter::toText |
| 10 | const RemoteControllerSample& s, | Statement / continuation | Contributes const RemoteControllerSample& s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | const RemoteControllerStatus& h, | Statement / continuation | Contributes const RemoteControllerStatus& h, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | const RemoteControllerValidationResult& v) const | Statement / continuation | Contributes const RemoteControllerValidationResult& v) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | &lt;&lt; "health=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "health=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | &lt;&lt; remoteControllerHealthToString(h.health) | Call, signature or argument list | Uses remoteControllerHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remoteControllerHealthToString |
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
| 32 | &lt;&lt; "event=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "event=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;&lt; s.event | JSX or markup | Contributes &lt;&lt; s.event to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | &lt;&lt; "event_name=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "event_name=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; remoteControllerEventToString(s.event) | Call, signature or argument list | Uses remoteControllerEventToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remoteControllerEventToString |
| 38 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | &lt;&lt; "lx=" &lt;&lt; s.lx &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "lx=" &lt;&lt; s.lx &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; "ly=" &lt;&lt; s.ly &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ly=" &lt;&lt; s.ly &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | &lt;&lt; "rx=" &lt;&lt; s.rx &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rx=" &lt;&lt; s.rx &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; "ry=" &lt;&lt; s.ry &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ry=" &lt;&lt; s.ry &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | &lt;&lt; "a=" &lt;&lt; s.a &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "a=" &lt;&lt; s.a &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; "b=" &lt;&lt; s.b &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "b=" &lt;&lt; s.b &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; "x=" &lt;&lt; s.x &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "x=" &lt;&lt; s.x &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;&lt; "y=" &lt;&lt; s.y &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "y=" &lt;&lt; s.y &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;&lt; "lb=" &lt;&lt; s.lb &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "lb=" &lt;&lt; s.lb &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; "rb=" &lt;&lt; s.rb &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rb=" &lt;&lt; s.rb &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | &lt;&lt; "lt=" &lt;&lt; s.lt &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "lt=" &lt;&lt; s.lt &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | &lt;&lt; "rt=" &lt;&lt; s.rt &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rt=" &lt;&lt; s.rt &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | &lt;&lt; "ls=" &lt;&lt; s.ls &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ls=" &lt;&lt; s.ls &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | &lt;&lt; "rs=" &lt;&lt; s.rs &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rs=" &lt;&lt; s.rs &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | &lt;&lt; "back=" &lt;&lt; s.back &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "back=" &lt;&lt; s.back &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;&lt; "start=" &lt;&lt; s.start &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "start=" &lt;&lt; s.start &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | &lt;&lt; "hat_c=" &lt;&lt; s.hat_c &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_c=" &lt;&lt; s.hat_c &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | &lt;&lt; "hat_u=" &lt;&lt; s.hat_u &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_u=" &lt;&lt; s.hat_u &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; "hat_d=" &lt;&lt; s.hat_d &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_d=" &lt;&lt; s.hat_d &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | &lt;&lt; "hat_l=" &lt;&lt; s.hat_l &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_l=" &lt;&lt; s.hat_l &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | &lt;&lt; "hat_r=" &lt;&lt; s.hat_r &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_r=" &lt;&lt; s.hat_r &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | &lt;&lt; "hat_lu=" &lt;&lt; s.hat_lu &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_lu=" &lt;&lt; s.hat_lu &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | &lt;&lt; "hat_ld=" &lt;&lt; s.hat_ld &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_ld=" &lt;&lt; s.hat_ld &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | &lt;&lt; "hat_ru=" &lt;&lt; s.hat_ru &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_ru=" &lt;&lt; s.hat_ru &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | &lt;&lt; "hat_rd=" &lt;&lt; s.hat_rd &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hat_rd=" &lt;&lt; s.hat_rd &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | &lt;&lt; "reserved=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reserved=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; static_cast&lt;unsigned int&gt;(s.reserved) | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 74 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | &lt;&lt; "axes_in_range=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "axes_in_range=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | &lt;&lt; (v.axes_in_range ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.axes_in_range ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | &lt;&lt; "validation=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "validation=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | &lt;&lt; (v.overall_valid ? "PASS" : "FAIL") | JSX or markup | Contributes &lt;&lt; (v.overall_valid ? "PASS" : "FAIL") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | &lt;&lt; "source=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "source=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | RemoteControllerFormatter::toJson( | Call, signature or argument list | Uses RemoteControllerFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerFormatter::toJson |
| 93 | const RemoteControllerSample& s, | Statement / continuation | Contributes const RemoteControllerSample& s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | const RemoteControllerStatus& h, | Statement / continuation | Contributes const RemoteControllerStatus& h, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | const RemoteControllerValidationResult& v) const | Statement / continuation | Contributes const RemoteControllerValidationResult& v) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | &lt;&lt; "\\"health\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"health\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; remoteControllerHealthToString(h.health) | Call, signature or argument list | Uses remoteControllerHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remoteControllerHealthToString |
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
| 117 | &lt;&lt; "\\"event\\":" | JSX or markup | Contributes &lt;&lt; "\\"event\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; s.event | JSX or markup | Contributes &lt;&lt; s.event to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | &lt;&lt; "\\"event_name\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"event_name\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; remoteControllerEventToString(s.event) | Call, signature or argument list | Uses remoteControllerEventToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remoteControllerEventToString |
| 123 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | &lt;&lt; "\\"axes\\":{" | JSX or markup | Contributes &lt;&lt; "\\"axes\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; "\\"lx\\":" &lt;&lt; s.lx &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"lx\\":" &lt;&lt; s.lx &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "\\"ly\\":" &lt;&lt; s.ly &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"ly\\":" &lt;&lt; s.ly &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; "\\"rx\\":" &lt;&lt; s.rx &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"rx\\":" &lt;&lt; s.rx &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | &lt;&lt; "\\"ry\\":" &lt;&lt; s.ry | JSX or markup | Contributes &lt;&lt; "\\"ry\\":" &lt;&lt; s.ry to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | &lt;&lt; "\\"buttons\\":{" | JSX or markup | Contributes &lt;&lt; "\\"buttons\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; "\\"a\\":" &lt;&lt; (s.a ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"a\\":" &lt;&lt; (s.a ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | &lt;&lt; "\\"b\\":" &lt;&lt; (s.b ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"b\\":" &lt;&lt; (s.b ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; "\\"x\\":" &lt;&lt; (s.x ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"x\\":" &lt;&lt; (s.x ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; "\\"y\\":" &lt;&lt; (s.y ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"y\\":" &lt;&lt; (s.y ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 | &lt;&lt; "\\"lb\\":" &lt;&lt; (s.lb ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"lb\\":" &lt;&lt; (s.lb ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; "\\"rb\\":" &lt;&lt; (s.rb ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"rb\\":" &lt;&lt; (s.rb ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; "\\"lt\\":" &lt;&lt; (s.lt ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"lt\\":" &lt;&lt; (s.lt ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | &lt;&lt; "\\"rt\\":" &lt;&lt; (s.rt ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"rt\\":" &lt;&lt; (s.rt ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | &lt;&lt; "\\"ls\\":" &lt;&lt; (s.ls ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"ls\\":" &lt;&lt; (s.ls ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; "\\"rs\\":" &lt;&lt; (s.rs ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"rs\\":" &lt;&lt; (s.rs ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; "\\"back\\":" &lt;&lt; (s.back ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"back\\":" &lt;&lt; (s.back ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; "\\"start\\":" &lt;&lt; (s.start ? "true" : "false") | JSX or markup | Contributes &lt;&lt; "\\"start\\":" &lt;&lt; (s.start ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | &lt;&lt; "\\"hat\\":{" | JSX or markup | Contributes &lt;&lt; "\\"hat\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; "\\"c\\":" &lt;&lt; (s.hat_c ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"c\\":" &lt;&lt; (s.hat_c ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | &lt;&lt; "\\"u\\":" &lt;&lt; (s.hat_u ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"u\\":" &lt;&lt; (s.hat_u ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 | &lt;&lt; "\\"d\\":" &lt;&lt; (s.hat_d ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"d\\":" &lt;&lt; (s.hat_d ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; "\\"l\\":" &lt;&lt; (s.hat_l ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"l\\":" &lt;&lt; (s.hat_l ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; "\\"r\\":" &lt;&lt; (s.hat_r ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"r\\":" &lt;&lt; (s.hat_r ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; "\\"lu\\":" &lt;&lt; (s.hat_lu ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"lu\\":" &lt;&lt; (s.hat_lu ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; "\\"ld\\":" &lt;&lt; (s.hat_ld ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"ld\\":" &lt;&lt; (s.hat_ld ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | &lt;&lt; "\\"ru\\":" &lt;&lt; (s.hat_ru ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"ru\\":" &lt;&lt; (s.hat_ru ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 | &lt;&lt; "\\"rd\\":" &lt;&lt; (s.hat_rd ? "true" : "false") | JSX or markup | Contributes &lt;&lt; "\\"rd\\":" &lt;&lt; (s.hat_rd ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | &lt;&lt; "\\"reserved\\":" | JSX or markup | Contributes &lt;&lt; "\\"reserved\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; static_cast&lt;unsigned int&gt;(s.reserved) | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 161 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | &lt;&lt; "\\"axes_in_range\\":" | JSX or markup | Contributes &lt;&lt; "\\"axes_in_range\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 | &lt;&lt; (v.axes_in_range ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.axes_in_range ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | &lt;&lt; "\\"validation_pass\\":" | JSX or markup | Contributes &lt;&lt; "\\"validation_pass\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 | &lt;&lt; (v.overall_valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.overall_valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | &lt;&lt; "\\"source\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 178 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d24f54e3faa61e"></a>

#### 10.1099 Booster_T2/src/core/remote_controller_monitor.cpp

- Package and format — · cpp · mode depends on caller. 68 lines.
- Role remote controller monitor — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/remote_controller_monitor.hpp](part_076.md#f-1f43e5aba84256).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/remote_controller_monitor.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  RemoteControllerMonitor::
    6  RemoteControllerMonitor(
    7      uint64_t stale_threshold_ns)
    8      : stale_threshold_ns_(
    9            stale_threshold_ns)
   10  {
   11  }
   12  
   13  RemoteControllerStatus
   14  RemoteControllerMonitor::evaluate(
   15      const RemoteControllerSample& sample,
   16      uint64_t now_ns) const
   17  {
   18      RemoteControllerStatus status;
   19  
   20      status.now_ns = now_ns;
   21      status.timestamp_ns = sample.timestamp_ns;
   22      status.stale_threshold_ns =
   23          stale_threshold_ns_;
   24  
   25      status.connected =
   26          sample.connected;
   27  
   28      status.valid =
   29          sample.valid;
   30  
   31      if (!sample.connected)
   32      {
   33          status.health =
   34              RemoteControllerHealth::DISCONNECTED;
   35          return status;
   36      }
   37  
   38      if (!sample.valid)
   39      {
   40          status.health =
   41              RemoteControllerHealth::INVALID;
   42          return status;
   43      }
   44  
   45      if (now_ns < sample.timestamp_ns)
   46      {
   47          status.health =
   48              RemoteControllerHealth::ERROR;
   49          return status;
   50      }
   51  
   52      status.age_ns =
   53          now_ns - sample.timestamp_ns;
   54  
   55      if (status.age_ns > stale_threshold_ns_)
   56      {
   57          status.health =
   58              RemoteControllerHealth::STALE;
   59          return status;
   60      }
   61  
   62      status.health =
   63          RemoteControllerHealth::OK;
   64  
   65      return status;
   66  }
   67  
   68  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/remote_controller_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | RemoteControllerMonitor:: | Statement / continuation | Contributes RemoteControllerMonitor:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | RemoteControllerMonitor( | Call, signature or argument list | Uses RemoteControllerMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerMonitor |
| 7 | uint64_t stale_threshold_ns) | Statement / continuation | Contributes uint64_t stale_threshold_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | : stale_threshold_ns_( | Call, signature or argument list | Uses stale_threshold_ns_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stale_threshold_ns_ |
| 9 | stale_threshold_ns) | Statement / continuation | Contributes stale_threshold_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | RemoteControllerStatus | Statement / continuation | Contributes RemoteControllerStatus to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | RemoteControllerMonitor::evaluate( | Call, signature or argument list | Uses RemoteControllerMonitor::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerMonitor::evaluate |
| 15 | const RemoteControllerSample& sample, | Statement / continuation | Contributes const RemoteControllerSample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | uint64_t now_ns) const | Statement / continuation | Contributes uint64_t now_ns) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | RemoteControllerStatus status; | Statement / continuation | Contributes RemoteControllerStatus status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | status.now_ns = now_ns; | Assignment / declaration | Sets or initializes state with status.now_ns = now_ns;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | status.timestamp_ns = sample.timestamp_ns; | Assignment / declaration | Sets or initializes state with status.timestamp_ns = sample.timestamp_ns;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | status.stale_threshold_ns = | Statement / continuation | Contributes status.stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | stale_threshold_ns_; | Statement / continuation | Contributes stale_threshold_ns_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | status.connected = | Statement / continuation | Contributes status.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | sample.connected; | Statement / continuation | Contributes sample.connected; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | status.valid = | Statement / continuation | Contributes status.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | sample.valid; | Statement / continuation | Contributes sample.valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | if (!sample.connected) | Branch, loop or handler | Controls the following block with if (!sample.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | RemoteControllerHealth::DISCONNECTED; | Statement / continuation | Contributes RemoteControllerHealth::DISCONNECTED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if (!sample.valid) | Branch, loop or handler | Controls the following block with if (!sample.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | RemoteControllerHealth::INVALID; | Statement / continuation | Contributes RemoteControllerHealth::INVALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | if (now_ns &lt; sample.timestamp_ns) | Branch, loop or handler | Controls the following block with if (now_ns &lt; sample.timestamp_ns). | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | RemoteControllerHealth::ERROR; | Statement / continuation | Contributes RemoteControllerHealth::ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | status.age_ns = | Statement / continuation | Contributes status.age_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | now_ns - sample.timestamp_ns; | Statement / continuation | Contributes now_ns - sample.timestamp_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if (status.age_ns &gt; stale_threshold_ns_) | Branch, loop or handler | Controls the following block with if (status.age_ns &gt; stale_threshold_ns_). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | RemoteControllerHealth::STALE; | Statement / continuation | Contributes RemoteControllerHealth::STALE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | RemoteControllerHealth::OK; | Statement / continuation | Contributes RemoteControllerHealth::OK; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ff3b8d00cd8489"></a>

#### 10.1100 Booster_T2/src/core/remote_controller_service.cpp

- Package and format — · cpp · mode depends on caller. 57 lines.
- Role remote controller service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_remote_controller_source.hpp](part_076.md#f-96938009bcc5c0), [Booster_T2/include/booster_t2/remote_controller_service.hpp](part_076.md#f-9e09f21f89e48f).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/remote_controller_service.hpp"
    2  
    3  #include "booster_t2/mock_remote_controller_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  std::unique_ptr<RemoteControllerSource>
    8  RemoteControllerService::createSource(
    9      StartupProfile profile) const
   10  {
   11      if (profile == StartupProfile::MOCK)
   12      {
   13          return std::make_unique<
   14              MockRemoteControllerSource>();
   15      }
   16  
   17      return nullptr;
   18  }
   19  
   20  RemoteControllerSample
   21  RemoteControllerService::read(
   22      StartupProfile profile) const
   23  {
   24      auto source =
   25          createSource(profile);
   26  
   27      if (source)
   28      {
   29          return source->read();
   30      }
   31  
   32      RemoteControllerSample sample;
   33  
   34      sample.connected = false;
   35      sample.valid = false;
   36  
   37      if (profile == StartupProfile::REAL_READONLY)
   38      {
   39          sample.source =
   40              "RealRemoteController";
   41  
   42          sample.message =
   43              "Use booster_real_remote_controller_probe";
   44  
   45          return sample;
   46      }
   47  
   48      sample.source =
   49          "RemoteControllerService";
   50  
   51      sample.message =
   52          "Remote-controller state unavailable";
   53  
   54      return sample;
   55  }
   56  
   57  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/remote_controller_service.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_remote_controller_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_remote_controller_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::unique_ptr&lt;RemoteControllerSource&gt; | Statement / continuation | Contributes std::unique_ptr&lt;RemoteControllerSource&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | RemoteControllerService::createSource( | Call, signature or argument list | Uses RemoteControllerService::createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerService::createSource |
| 9 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if (profile == StartupProfile::MOCK) | Branch, loop or handler | Controls the following block with if (profile == StartupProfile::MOCK). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | return std::make_unique&lt; | Control transfer | Executes return std::make_unique&lt; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | MockRemoteControllerSource&gt;(); | Call, signature or argument list | Uses MockRemoteControllerSource&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockRemoteControllerSource&gt; |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | RemoteControllerSample | Statement / continuation | Contributes RemoteControllerSample to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | RemoteControllerService::read( | Call, signature or argument list | Uses RemoteControllerService::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerService::read |
| 22 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | auto source = | Statement / continuation | Contributes auto source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | createSource(profile); | Call, signature or argument list | Uses createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createSource |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | if (source) | Branch, loop or handler | Controls the following block with if (source). | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | return source-&gt;read(); | Control transfer | Executes return source-&gt;read(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | RemoteControllerSample sample; | Statement / continuation | Contributes RemoteControllerSample sample; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | sample.connected = false; | Assignment / declaration | Sets or initializes state with sample.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | sample.valid = false; | Assignment / declaration | Sets or initializes state with sample.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | if (profile == StartupProfile::REAL_READONLY) | Branch, loop or handler | Controls the following block with if (profile == StartupProfile::REAL_READONLY). | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "RealRemoteController"; | Statement / continuation | Contributes "RealRemoteController"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "Use booster_real_remote_controller_probe"; | Statement / continuation | Contributes "Use booster_real_remote_controller_probe"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | "RemoteControllerService"; | Statement / continuation | Contributes "RemoteControllerService"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "Remote-controller state unavailable"; | Statement / continuation | Contributes "Remote-controller state unavailable"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6b1973271c8fb3"></a>

#### 10.1101 Booster_T2/src/core/remote_controller_state.cpp

- Package and format — · cpp · mode depends on caller. 49 lines.
- Role remote controller state — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/remote_controller_state.hpp](part_076.md#f-cfc5ac04271a12).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/remote_controller_state.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* remoteControllerHealthToString(
    6      RemoteControllerHealth health)
    7  {
    8      switch (health)
    9      {
   10          case RemoteControllerHealth::UNKNOWN:
   11              return "UNKNOWN";
   12          case RemoteControllerHealth::OK:
   13              return "OK";
   14          case RemoteControllerHealth::STALE:
   15              return "STALE";
   16          case RemoteControllerHealth::DISCONNECTED:
   17              return "DISCONNECTED";
   18          case RemoteControllerHealth::INVALID:
   19              return "INVALID";
   20          case RemoteControllerHealth::ERROR:
   21              return "ERROR";
   22      }
   23  
   24      return "UNKNOWN";
   25  }
   26  
   27  const char* remoteControllerEventToString(
   28      uint32_t event)
   29  {
   30      switch (event)
   31      {
   32          case 0:
   33              return "NONE";
   34          case 0x600:
   35              return "AXIS";
   36          case 0x602:
   37              return "HAT";
   38          case 0x603:
   39              return "BUTTON_DOWN";
   40          case 0x604:
   41              return "BUTTON_UP";
   42          case 0x606:
   43              return "REMOVE";
   44          default:
   45              return "UNKNOWN_EVENT";
   46      }
   47  }
   48  
   49  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/remote_controller_state.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* remoteControllerHealthToString( | Call, signature or argument list | Uses remoteControllerHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remoteControllerHealthToString |
| 6 | RemoteControllerHealth health) | Statement / continuation | Contributes RemoteControllerHealth health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (health) | Branch, loop or handler | Controls the following block with switch (health). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case RemoteControllerHealth::UNKNOWN: | Branch, loop or handler | Controls the following block with case RemoteControllerHealth::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 | case RemoteControllerHealth::OK: | Branch, loop or handler | Controls the following block with case RemoteControllerHealth::OK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | return "OK"; | Control transfer | Executes return "OK"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | case RemoteControllerHealth::STALE: | Branch, loop or handler | Controls the following block with case RemoteControllerHealth::STALE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "STALE"; | Control transfer | Executes return "STALE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | case RemoteControllerHealth::DISCONNECTED: | Branch, loop or handler | Controls the following block with case RemoteControllerHealth::DISCONNECTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "DISCONNECTED"; | Control transfer | Executes return "DISCONNECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | case RemoteControllerHealth::INVALID: | Branch, loop or handler | Controls the following block with case RemoteControllerHealth::INVALID:. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | return "INVALID"; | Control transfer | Executes return "INVALID"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | case RemoteControllerHealth::ERROR: | Branch, loop or handler | Controls the following block with case RemoteControllerHealth::ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | return "ERROR"; | Control transfer | Executes return "ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | const char* remoteControllerEventToString( | Call, signature or argument list | Uses remoteControllerEventToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remoteControllerEventToString |
| 28 | uint32_t event) | Statement / continuation | Contributes uint32_t event) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | switch (event) | Branch, loop or handler | Controls the following block with switch (event). | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | case 0: | Branch, loop or handler | Controls the following block with case 0:. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | return "NONE"; | Control transfer | Executes return "NONE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | case 0x600: | Branch, loop or handler | Controls the following block with case 0x600:. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | return "AXIS"; | Control transfer | Executes return "AXIS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 | case 0x602: | Branch, loop or handler | Controls the following block with case 0x602:. | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | return "HAT"; | Control transfer | Executes return "HAT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | case 0x603: | Branch, loop or handler | Controls the following block with case 0x603:. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | return "BUTTON_DOWN"; | Control transfer | Executes return "BUTTON_DOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | case 0x604: | Branch, loop or handler | Controls the following block with case 0x604:. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | return "BUTTON_UP"; | Control transfer | Executes return "BUTTON_UP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | case 0x606: | Branch, loop or handler | Controls the following block with case 0x606:. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | return "REMOVE"; | Control transfer | Executes return "REMOVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | return "UNKNOWN_EVENT"; | Control transfer | Executes return "UNKNOWN_EVENT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d151038dd7d781"></a>

#### 10.1102 Booster_T2/src/core/remote_controller_store.cpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role remote controller store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/remote_controller_store.hpp](part_076.md#f-60ff87f556f31f).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/remote_controller_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void RemoteControllerStore::update(
    6      const RemoteControllerSample& sample)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9      sample_ = sample;
   10  }
   11  
   12  RemoteControllerSample
   13  RemoteControllerStore::snapshot() const
   14  {
   15      std::lock_guard<std::mutex> lock(mutex_);
   16      return sample_;
   17  }
   18  
   19  void RemoteControllerStore::clear()
   20  {
   21      std::lock_guard<std::mutex> lock(mutex_);
   22      sample_ = RemoteControllerSample{};
   23  }
   24  
   25  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/remote_controller_store.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void RemoteControllerStore::update( | Call, signature or argument list | Uses RemoteControllerStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerStore::update |
| 6 | const RemoteControllerSample& sample) | Statement / continuation | Contributes const RemoteControllerSample& sample) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 | sample_ = sample; | Assignment / declaration | Sets or initializes state with sample_ = sample;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | RemoteControllerSample | Statement / continuation | Contributes RemoteControllerSample to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | RemoteControllerStore::snapshot() const | Call, signature or argument list | Uses RemoteControllerStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerStore::snapshot |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 16 | return sample_; | Control transfer | Executes return sample_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | void RemoteControllerStore::clear() | Call, signature or argument list | Uses RemoteControllerStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerStore::clear |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 22 | sample_ = RemoteControllerSample{}; | Assignment / declaration | Sets or initializes state with sample_ = RemoteControllerSample{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4847310be9fe47"></a>

#### 10.1103 Booster_T2/src/core/remote_controller_validator.cpp

- Package and format — · cpp · mode depends on caller. 65 lines.
- Role remote controller validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/remote_controller_validator.hpp](part_076.md#f-07de86e391abf5).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/remote_controller_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  RemoteControllerValidator::
    8  RemoteControllerValidator(
    9      const RemoteControllerValidationLimits& limits)
   10      : limits_(limits)
   11  {
   12  }
   13  
   14  RemoteControllerValidationResult
   15  RemoteControllerValidator::validate(
   16      const RemoteControllerSample& sample) const
   17  {
   18      RemoteControllerValidationResult result;
   19  
   20      result.finite =
   21          std::isfinite(sample.lx) &&
   22          std::isfinite(sample.ly) &&
   23          std::isfinite(sample.rx) &&
   24          std::isfinite(sample.ry);
   25  
   26      if (!result.finite)
   27      {
   28          result.message =
   29              "Non-finite controller axis";
   30  
   31          return result;
   32      }
   33  
   34      const auto inRange =
   35          [this](float value)
   36          {
   37              return
   38                  value >= limits_.minimum_axis &&
   39                  value <= limits_.maximum_axis;
   40          };
   41  
   42      result.lx_in_range = inRange(sample.lx);
   43      result.ly_in_range = inRange(sample.ly);
   44      result.rx_in_range = inRange(sample.rx);
   45      result.ry_in_range = inRange(sample.ry);
   46  
   47      result.axes_in_range =
   48          result.lx_in_range &&
   49          result.ly_in_range &&
   50          result.rx_in_range &&
   51          result.ry_in_range;
   52  
   53      result.overall_valid =
   54          sample.valid &&
   55          result.axes_in_range;
   56  
   57      result.message =
   58          result.overall_valid
   59              ? "Controller state valid"
   60              : "Controller state validation failed";
   61  
   62      return result;
   63  }
   64  
   65  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/remote_controller_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | RemoteControllerValidator:: | Statement / continuation | Contributes RemoteControllerValidator:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | RemoteControllerValidator( | Call, signature or argument list | Uses RemoteControllerValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerValidator |
| 9 | const RemoteControllerValidationLimits& limits) | Statement / continuation | Contributes const RemoteControllerValidationLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | RemoteControllerValidationResult | Statement / continuation | Contributes RemoteControllerValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | RemoteControllerValidator::validate( | Call, signature or argument list | Uses RemoteControllerValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerValidator::validate |
| 16 | const RemoteControllerSample& sample) const | Statement / continuation | Contributes const RemoteControllerSample& sample) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | RemoteControllerValidationResult result; | Statement / continuation | Contributes RemoteControllerValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.finite = | Statement / continuation | Contributes result.finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | std::isfinite(sample.lx) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 22 | std::isfinite(sample.ly) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 23 | std::isfinite(sample.rx) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 24 | std::isfinite(sample.ry); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | if (!result.finite) | Branch, loop or handler | Controls the following block with if (!result.finite). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | "Non-finite controller axis"; | Statement / continuation | Contributes "Non-finite controller axis"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | const auto inRange = | Statement / continuation | Contributes const auto inRange = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | [this](float value) | Statement / continuation | Contributes [this](float value) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | value &gt;= limits_.minimum_axis && | Statement / continuation | Contributes value &gt;= limits_.minimum_axis && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | value &lt;= limits_.maximum_axis; | Statement / continuation | Contributes value &lt;= limits_.maximum_axis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | result.lx_in_range = inRange(sample.lx); | Assignment / declaration | Sets or initializes state with result.lx_in_range = inRange(sample.lx);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | result.ly_in_range = inRange(sample.ly); | Assignment / declaration | Sets or initializes state with result.ly_in_range = inRange(sample.ly);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | result.rx_in_range = inRange(sample.rx); | Assignment / declaration | Sets or initializes state with result.rx_in_range = inRange(sample.rx);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | result.ry_in_range = inRange(sample.ry); | Assignment / declaration | Sets or initializes state with result.ry_in_range = inRange(sample.ry);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | result.axes_in_range = | Statement / continuation | Contributes result.axes_in_range = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | result.lx_in_range && | Statement / continuation | Contributes result.lx_in_range && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | result.ly_in_range && | Statement / continuation | Contributes result.ly_in_range && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | result.rx_in_range && | Statement / continuation | Contributes result.rx_in_range && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | result.ry_in_range; | Statement / continuation | Contributes result.ry_in_range; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | result.overall_valid = | Statement / continuation | Contributes result.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | sample.valid && | Statement / continuation | Contributes sample.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | result.axes_in_range; | Statement / continuation | Contributes result.axes_in_range; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | result.overall_valid | Statement / continuation | Contributes result.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ? "Controller state valid" | Statement / continuation | Contributes ? "Controller state valid" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | : "Controller state validation failed"; | Statement / continuation | Contributes : "Controller state validation failed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-73f6910ad90619"></a>

#### 10.1104 Booster_T2/src/core/replay_data.cpp

- Package and format — · cpp · mode depends on caller. 128 lines.
- Role replay data — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/replay_data.hpp](part_076.md#f-5caef54e77f72b).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/replay_data.hpp"
    2  
    3  
    4  namespace booster_t2
    5  {
    6  
    7  
    8  const char*
    9  ReplayChannelName(
   10      ReplayChannel channel
   11  )
   12  {
   13      switch(channel)
   14      {
   15          case ReplayChannel::IMU:
   16              return "IMU";
   17  
   18          case ReplayChannel::ODOMETRY:
   19              return "ODOMETRY";
   20  
   21          case ReplayChannel::LOW_LEVEL_STATE:
   22              return "LOW_LEVEL_STATE";
   23  
   24          case ReplayChannel::REMOTE_CONTROLLER:
   25              return "REMOTE_CONTROLLER";
   26  
   27          case ReplayChannel::POSTURE_STATE:
   28              return "POSTURE_STATE";
   29  
   30          case ReplayChannel::ARM_STATE:
   31              return "ARM_STATE";
   32  
   33          case ReplayChannel::HEAD_STATE:
   34              return "HEAD_STATE";
   35  
   36          case ReplayChannel::BATTERY_STATE:
   37              return "BATTERY_STATE";
   38  
   39          case ReplayChannel::SYSTEM_HEALTH:
   40              return "SYSTEM_HEALTH";
   41  
   42          case ReplayChannel::MODE_STATUS:
   43              return "MODE_STATUS";
   44  
   45          case ReplayChannel::KEYBOARD_TELEOP:
   46              return "KEYBOARD_TELEOP";
   47  
   48          case ReplayChannel::GAMEPAD_TELEOP:
   49              return "GAMEPAD_TELEOP";
   50  
   51          case ReplayChannel::LOCOMOTION_SUPERVISOR:
   52              return "LOCOMOTION_SUPERVISOR";
   53  
   54          case ReplayChannel::ACTION_VALIDATION:
   55              return "ACTION_VALIDATION";
   56  
   57          case ReplayChannel::ACTION_SEQUENCE:
   58              return "ACTION_SEQUENCE";
   59  
   60          case ReplayChannel::TRAINED_TRAJECTORY:
   61              return "TRAINED_TRAJECTORY";
   62  
   63          case ReplayChannel::GENERIC:
   64              return "GENERIC";
   65      }
   66  
   67      return "UNKNOWN";
   68  }
   69  
   70  
   71  ReplayChannel
   72  ReplayChannelFromSource(
   73      const std::string& source
   74  )
   75  {
   76      if(source == "imu")
   77          return ReplayChannel::IMU;
   78  
   79      if(source == "odometry")
   80          return ReplayChannel::ODOMETRY;
   81  
   82      if(source == "low_level_state")
   83          return ReplayChannel::LOW_LEVEL_STATE;
   84  
   85      if(source == "remote_controller")
   86          return ReplayChannel::REMOTE_CONTROLLER;
   87  
   88      if(source == "posture_state")
   89          return ReplayChannel::POSTURE_STATE;
   90  
   91      if(source == "arm_state")
   92          return ReplayChannel::ARM_STATE;
   93  
   94      if(source == "head_state")
   95          return ReplayChannel::HEAD_STATE;
   96  
   97      if(source == "battery_state")
   98          return ReplayChannel::BATTERY_STATE;
   99  
  100      if(source == "system_health")
  101          return ReplayChannel::SYSTEM_HEALTH;
  102  
  103      if(source == "mode_status")
  104          return ReplayChannel::MODE_STATUS;
  105  
  106      if(source == "keyboard_teleop")
  107          return ReplayChannel::KEYBOARD_TELEOP;
  108  
  109      if(source == "gamepad_teleop")
  110          return ReplayChannel::GAMEPAD_TELEOP;
  111  
  112      if(source == "locomotion_supervisor")
  113          return ReplayChannel::LOCOMOTION_SUPERVISOR;
  114  
  115      if(source == "action_validation")
  116          return ReplayChannel::ACTION_VALIDATION;
  117  
  118      if(source == "action_sequence")
  119          return ReplayChannel::ACTION_SEQUENCE;
  120  
  121      if(source == "trained_trajectory")
  122          return ReplayChannel::TRAINED_TRAJECTORY;
  123  
  124      return ReplayChannel::GENERIC;
  125  }
  126  
  127  
  128  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/replay_data.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_data.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ReplayChannelName( | Call, signature or argument list | Uses ReplayChannelName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayChannelName |
| 10 | ReplayChannel channel | Statement / continuation | Contributes ReplayChannel channel to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | switch(channel) | Branch, loop or handler | Controls the following block with switch(channel). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | case ReplayChannel::IMU: | Branch, loop or handler | Controls the following block with case ReplayChannel::IMU:. | Can change which calls and state updates execute. | Enclosing implementation |
| 16 | return "IMU"; | Control transfer | Executes return "IMU"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | case ReplayChannel::ODOMETRY: | Branch, loop or handler | Controls the following block with case ReplayChannel::ODOMETRY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | return "ODOMETRY"; | Control transfer | Executes return "ODOMETRY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | case ReplayChannel::LOW_LEVEL_STATE: | Branch, loop or handler | Controls the following block with case ReplayChannel::LOW_LEVEL_STATE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | return "LOW_LEVEL_STATE"; | Control transfer | Executes return "LOW_LEVEL_STATE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | case ReplayChannel::REMOTE_CONTROLLER: | Branch, loop or handler | Controls the following block with case ReplayChannel::REMOTE_CONTROLLER:. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | return "REMOTE_CONTROLLER"; | Control transfer | Executes return "REMOTE_CONTROLLER"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | case ReplayChannel::POSTURE_STATE: | Branch, loop or handler | Controls the following block with case ReplayChannel::POSTURE_STATE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | return "POSTURE_STATE"; | Control transfer | Executes return "POSTURE_STATE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | case ReplayChannel::ARM_STATE: | Branch, loop or handler | Controls the following block with case ReplayChannel::ARM_STATE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | return "ARM_STATE"; | Control transfer | Executes return "ARM_STATE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | case ReplayChannel::HEAD_STATE: | Branch, loop or handler | Controls the following block with case ReplayChannel::HEAD_STATE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | return "HEAD_STATE"; | Control transfer | Executes return "HEAD_STATE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | case ReplayChannel::BATTERY_STATE: | Branch, loop or handler | Controls the following block with case ReplayChannel::BATTERY_STATE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | return "BATTERY_STATE"; | Control transfer | Executes return "BATTERY_STATE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | case ReplayChannel::SYSTEM_HEALTH: | Branch, loop or handler | Controls the following block with case ReplayChannel::SYSTEM_HEALTH:. | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | return "SYSTEM_HEALTH"; | Control transfer | Executes return "SYSTEM_HEALTH"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | case ReplayChannel::MODE_STATUS: | Branch, loop or handler | Controls the following block with case ReplayChannel::MODE_STATUS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | return "MODE_STATUS"; | Control transfer | Executes return "MODE_STATUS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | case ReplayChannel::KEYBOARD_TELEOP: | Branch, loop or handler | Controls the following block with case ReplayChannel::KEYBOARD_TELEOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | return "KEYBOARD_TELEOP"; | Control transfer | Executes return "KEYBOARD_TELEOP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | case ReplayChannel::GAMEPAD_TELEOP: | Branch, loop or handler | Controls the following block with case ReplayChannel::GAMEPAD_TELEOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | return "GAMEPAD_TELEOP"; | Control transfer | Executes return "GAMEPAD_TELEOP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | case ReplayChannel::LOCOMOTION_SUPERVISOR: | Branch, loop or handler | Controls the following block with case ReplayChannel::LOCOMOTION_SUPERVISOR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | return "LOCOMOTION_SUPERVISOR"; | Control transfer | Executes return "LOCOMOTION_SUPERVISOR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | case ReplayChannel::ACTION_VALIDATION: | Branch, loop or handler | Controls the following block with case ReplayChannel::ACTION_VALIDATION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | return "ACTION_VALIDATION"; | Control transfer | Executes return "ACTION_VALIDATION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | case ReplayChannel::ACTION_SEQUENCE: | Branch, loop or handler | Controls the following block with case ReplayChannel::ACTION_SEQUENCE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | return "ACTION_SEQUENCE"; | Control transfer | Executes return "ACTION_SEQUENCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | case ReplayChannel::TRAINED_TRAJECTORY: | Branch, loop or handler | Controls the following block with case ReplayChannel::TRAINED_TRAJECTORY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | return "TRAINED_TRAJECTORY"; | Control transfer | Executes return "TRAINED_TRAJECTORY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | case ReplayChannel::GENERIC: | Branch, loop or handler | Controls the following block with case ReplayChannel::GENERIC:. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | return "GENERIC"; | Control transfer | Executes return "GENERIC"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | ReplayChannel | Statement / continuation | Contributes ReplayChannel to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | ReplayChannelFromSource( | Call, signature or argument list | Uses ReplayChannelFromSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayChannelFromSource |
| 73 | const std::string& source | Statement / continuation | Contributes const std::string& source to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | if(source == "imu") | Branch, loop or handler | Controls the following block with if(source == "imu"). | Can change which calls and state updates execute. | Enclosing implementation |
| 77 | return ReplayChannel::IMU; | Control transfer | Executes return ReplayChannel::IMU; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | if(source == "odometry") | Branch, loop or handler | Controls the following block with if(source == "odometry"). | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | return ReplayChannel::ODOMETRY; | Control transfer | Executes return ReplayChannel::ODOMETRY; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | if(source == "low_level_state") | Branch, loop or handler | Controls the following block with if(source == "low_level_state"). | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | return ReplayChannel::LOW_LEVEL_STATE; | Control transfer | Executes return ReplayChannel::LOW_LEVEL_STATE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | if(source == "remote_controller") | Branch, loop or handler | Controls the following block with if(source == "remote_controller"). | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | return ReplayChannel::REMOTE_CONTROLLER; | Control transfer | Executes return ReplayChannel::REMOTE_CONTROLLER; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | if(source == "posture_state") | Branch, loop or handler | Controls the following block with if(source == "posture_state"). | Can change which calls and state updates execute. | Enclosing implementation |
| 89 | return ReplayChannel::POSTURE_STATE; | Control transfer | Executes return ReplayChannel::POSTURE_STATE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | if(source == "arm_state") | Branch, loop or handler | Controls the following block with if(source == "arm_state"). | Can change which calls and state updates execute. | Enclosing implementation |
| 92 | return ReplayChannel::ARM_STATE; | Control transfer | Executes return ReplayChannel::ARM_STATE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | if(source == "head_state") | Branch, loop or handler | Controls the following block with if(source == "head_state"). | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | return ReplayChannel::HEAD_STATE; | Control transfer | Executes return ReplayChannel::HEAD_STATE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | if(source == "battery_state") | Branch, loop or handler | Controls the following block with if(source == "battery_state"). | Can change which calls and state updates execute. | Enclosing implementation |
| 98 | return ReplayChannel::BATTERY_STATE; | Control transfer | Executes return ReplayChannel::BATTERY_STATE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | if(source == "system_health") | Branch, loop or handler | Controls the following block with if(source == "system_health"). | Can change which calls and state updates execute. | Enclosing implementation |
| 101 | return ReplayChannel::SYSTEM_HEALTH; | Control transfer | Executes return ReplayChannel::SYSTEM_HEALTH; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | if(source == "mode_status") | Branch, loop or handler | Controls the following block with if(source == "mode_status"). | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | return ReplayChannel::MODE_STATUS; | Control transfer | Executes return ReplayChannel::MODE_STATUS; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | if(source == "keyboard_teleop") | Branch, loop or handler | Controls the following block with if(source == "keyboard_teleop"). | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | return ReplayChannel::KEYBOARD_TELEOP; | Control transfer | Executes return ReplayChannel::KEYBOARD_TELEOP; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | if(source == "gamepad_teleop") | Branch, loop or handler | Controls the following block with if(source == "gamepad_teleop"). | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | return ReplayChannel::GAMEPAD_TELEOP; | Control transfer | Executes return ReplayChannel::GAMEPAD_TELEOP; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | if(source == "locomotion_supervisor") | Branch, loop or handler | Controls the following block with if(source == "locomotion_supervisor"). | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | return ReplayChannel::LOCOMOTION_SUPERVISOR; | Control transfer | Executes return ReplayChannel::LOCOMOTION_SUPERVISOR; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | if(source == "action_validation") | Branch, loop or handler | Controls the following block with if(source == "action_validation"). | Can change which calls and state updates execute. | Enclosing implementation |
| 116 | return ReplayChannel::ACTION_VALIDATION; | Control transfer | Executes return ReplayChannel::ACTION_VALIDATION; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | if(source == "action_sequence") | Branch, loop or handler | Controls the following block with if(source == "action_sequence"). | Can change which calls and state updates execute. | Enclosing implementation |
| 119 | return ReplayChannel::ACTION_SEQUENCE; | Control transfer | Executes return ReplayChannel::ACTION_SEQUENCE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | if(source == "trained_trajectory") | Branch, loop or handler | Controls the following block with if(source == "trained_trajectory"). | Can change which calls and state updates execute. | Enclosing implementation |
| 122 | return ReplayChannel::TRAINED_TRAJECTORY; | Control transfer | Executes return ReplayChannel::TRAINED_TRAJECTORY; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | return ReplayChannel::GENERIC; | Control transfer | Executes return ReplayChannel::GENERIC; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-27e8701c5caa2b"></a>

#### 10.1105 Booster_T2/src/core/replay_engine.cpp

- Package and format — · cpp · mode depends on caller. 119 lines.
- Role replay engine — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/replay_engine.hpp](part_076.md#f-c8b1ff1acc8aa5).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/replay_engine.hpp"
    2  
    3  
    4  namespace booster_t2
    5  {
    6  
    7  
    8  bool ReplayEngine::Load(
    9      const std::vector<ReplayFrame>& frames
   10  )
   11  {
   12  
   13      if(frames.empty())
   14      {
   15          return false;
   16      }
   17  
   18  
   19      frames_ = frames;
   20  
   21      current_index_ = 0;
   22  
   23      state_ = ReplayRuntimeState::IDLE;
   24  
   25  
   26      return true;
   27  
   28  }
   29  
   30  
   31  
   32  bool ReplayEngine::Start()
   33  {
   34  
   35      if(frames_.empty())
   36      {
   37          return false;
   38      }
   39  
   40  
   41      state_ =
   42          ReplayRuntimeState::RUNNING;
   43  
   44  
   45      return true;
   46  
   47  }
   48  
   49  
   50  
   51  bool ReplayEngine::Stop()
   52  {
   53  
   54      state_ =
   55          ReplayRuntimeState::IDLE;
   56  
   57  
   58      return true;
   59  
   60  }
   61  
   62  
   63  
   64  bool ReplayEngine::Step()
   65  {
   66  
   67      if(state_ != ReplayRuntimeState::RUNNING)
   68      {
   69          return false;
   70      }
   71  
   72  
   73      if(current_index_ + 1 >= frames_.size())
   74      {
   75          state_ =
   76              ReplayRuntimeState::FINISHED;
   77  
   78          return true;
   79      }
   80  
   81  
   82      current_index_++;
   83  
   84      return true;
   85  
   86  }
   87  
   88  
   89  
   90  const ReplayFrame*
   91  ReplayEngine::CurrentFrame() const
   92  {
   93  
   94      if(frames_.empty())
   95      {
   96          return nullptr;
   97      }
   98  
   99  
  100      return &frames_[current_index_];
  101  
  102  }
  103  
  104  
  105  
  106  ReplayRuntimeState ReplayEngine::State() const
  107  {
  108      return state_;
  109  }
  110  
  111  
  112  
  113  size_t ReplayEngine::CurrentIndex() const
  114  {
  115      return current_index_;
  116  }
  117  
  118  
  119  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/replay_engine.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_engine.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | bool ReplayEngine::Load( | Call, signature or argument list | Uses ReplayEngine::Load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayEngine::Load |
| 9 | const std::vector&lt;ReplayFrame&gt;& frames | Statement / continuation | Contributes const std::vector&lt;ReplayFrame&gt;& frames to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | if(frames.empty()) | Branch, loop or handler | Controls the following block with if(frames.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | frames_ = frames; | Assignment / declaration | Sets or initializes state with frames_ = frames;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | current_index_ = 0; | Assignment / declaration | Sets or initializes state with current_index_ = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | state_ = ReplayRuntimeState::IDLE; | Assignment / declaration | Sets or initializes state with state_ = ReplayRuntimeState::IDLE;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | bool ReplayEngine::Start() | Call, signature or argument list | Uses ReplayEngine::Start in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayEngine::Start |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | if(frames_.empty()) | Branch, loop or handler | Controls the following block with if(frames_.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | state_ = | Statement / continuation | Contributes state_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ReplayRuntimeState::RUNNING; | Statement / continuation | Contributes ReplayRuntimeState::RUNNING; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | bool ReplayEngine::Stop() | Call, signature or argument list | Uses ReplayEngine::Stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayEngine::Stop |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | state_ = | Statement / continuation | Contributes state_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | ReplayRuntimeState::IDLE; | Statement / continuation | Contributes ReplayRuntimeState::IDLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | bool ReplayEngine::Step() | Call, signature or argument list | Uses ReplayEngine::Step in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayEngine::Step |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | if(state_ != ReplayRuntimeState::RUNNING) | Branch, loop or handler | Controls the following block with if(state_ != ReplayRuntimeState::RUNNING). | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | if(current_index_ + 1 &gt;= frames_.size()) | Branch, loop or handler | Controls the following block with if(current_index_ + 1 &gt;= frames_.size()). | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | state_ = | Statement / continuation | Contributes state_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | ReplayRuntimeState::FINISHED; | Statement / continuation | Contributes ReplayRuntimeState::FINISHED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | current_index_++; | Statement / continuation | Contributes current_index_++; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | const ReplayFrame* | Statement / continuation | Contributes const ReplayFrame* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | ReplayEngine::CurrentFrame() const | Call, signature or argument list | Uses ReplayEngine::CurrentFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayEngine::CurrentFrame |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | if(frames_.empty()) | Branch, loop or handler | Controls the following block with if(frames_.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | return &frames_[current_index_]; | Control transfer | Executes return &frames_[current_index_]; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | ReplayRuntimeState ReplayEngine::State() const | Call, signature or argument list | Uses ReplayEngine::State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayEngine::State |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | return state_; | Control transfer | Executes return state_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 109 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | size_t ReplayEngine::CurrentIndex() const | Call, signature or argument list | Uses ReplayEngine::CurrentIndex in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayEngine::CurrentIndex |
| 114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | return current_index_; | Control transfer | Executes return current_index_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-5fdcd5e7027781"></a>

#### 10.1106 Booster_T2/src/core/replay_formatter.cpp

- Package and format — · cpp · mode depends on caller. 87 lines.
- Role replay formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/replay_formatter.hpp](part_076.md#f-7ba2e92b1dd4f7).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/replay_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  
    6  namespace booster_t2
    7  {
    8  
    9  
   10  std::string
   11  ReplayFormatter::FormatArtifact(
   12      const ReplayArtifact& artifact
   13  )
   14  {
   15      std::ostringstream out;
   16  
   17      out
   18          << "{"
   19          << "\"file\":\""
   20          << artifact.replay_file_path
   21          << "\","
   22          << "\"frames\":"
   23          << artifact.frame_count
   24          << ","
   25          << "\"timestamp_start\":"
   26          << artifact.timestamp_start
   27          << ","
   28          << "\"timestamp_end\":"
   29          << artifact.timestamp_end
   30          << "}";
   31  
   32      return out.str();
   33  }
   34  
   35  
   36  std::string
   37  ReplayFormatter::FormatFrame(
   38      const ReplayFrame& frame
   39  )
   40  {
   41      std::ostringstream out;
   42  
   43      out
   44          << "{"
   45          << "\"sequence\":"
   46          << frame.sequence
   47          << ","
   48          << "\"timestamp_ns\":"
   49          << frame.timestamp
   50          << ","
   51          << "\"source\":\""
   52          << frame.source
   53          << "\","
   54          << "\"channel\":\""
   55          << ReplayChannelName(
   56                 frame.channel)
   57          << "\","
   58          << "\"payload\":"
   59          << frame.payload
   60          << "}";
   61  
   62      return out.str();
   63  }
   64  
   65  
   66  std::string
   67  ReplayFormatter::FormatState(
   68      ReplayRuntimeState state
   69  )
   70  {
   71      switch(state)
   72      {
   73          case ReplayRuntimeState::IDLE:
   74              return "IDLE";
   75  
   76          case ReplayRuntimeState::RUNNING:
   77              return "RUNNING";
   78  
   79          case ReplayRuntimeState::FINISHED:
   80              return "FINISHED";
   81      }
   82  
   83      return "UNKNOWN";
   84  }
   85  
   86  
   87  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/replay_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ReplayFormatter::FormatArtifact( | Call, signature or argument list | Uses ReplayFormatter::FormatArtifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayFormatter::FormatArtifact |
| 12 | const ReplayArtifact& artifact | Statement / continuation | Contributes const ReplayArtifact& artifact to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 | &lt;&lt; "\\"file\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"file\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; artifact.replay_file_path | JSX or markup | Contributes &lt;&lt; artifact.replay_file_path to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; "\\"frames\\":" | JSX or markup | Contributes &lt;&lt; "\\"frames\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; artifact.frame_count | JSX or markup | Contributes &lt;&lt; artifact.frame_count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "\\"timestamp_start\\":" | JSX or markup | Contributes &lt;&lt; "\\"timestamp_start\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; artifact.timestamp_start | JSX or markup | Contributes &lt;&lt; artifact.timestamp_start to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\"timestamp_end\\":" | JSX or markup | Contributes &lt;&lt; "\\"timestamp_end\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; artifact.timestamp_end | JSX or markup | Contributes &lt;&lt; artifact.timestamp_end to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ReplayFormatter::FormatFrame( | Call, signature or argument list | Uses ReplayFormatter::FormatFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayFormatter::FormatFrame |
| 38 | const ReplayFrame& frame | Statement / continuation | Contributes const ReplayFrame& frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; "\\"sequence\\":" | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; frame.sequence | JSX or markup | Contributes &lt;&lt; frame.sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\"timestamp_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"timestamp_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; frame.timestamp | JSX or markup | Contributes &lt;&lt; frame.timestamp to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; "\\"source\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; frame.source | JSX or markup | Contributes &lt;&lt; frame.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; "\\"channel\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"channel\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;&lt; ReplayChannelName( | Call, signature or argument list | Uses ReplayChannelName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayChannelName |
| 56 | frame.channel) | Statement / continuation | Contributes frame.channel) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;&lt; "\\"payload\\":" | JSX or markup | Contributes &lt;&lt; "\\"payload\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; frame.payload | JSX or markup | Contributes &lt;&lt; frame.payload to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | ReplayFormatter::FormatState( | Call, signature or argument list | Uses ReplayFormatter::FormatState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayFormatter::FormatState |
| 68 | ReplayRuntimeState state | Statement / continuation | Contributes ReplayRuntimeState state to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | switch(state) | Branch, loop or handler | Controls the following block with switch(state). | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | case ReplayRuntimeState::IDLE: | Branch, loop or handler | Controls the following block with case ReplayRuntimeState::IDLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | return "IDLE"; | Control transfer | Executes return "IDLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | case ReplayRuntimeState::RUNNING: | Branch, loop or handler | Controls the following block with case ReplayRuntimeState::RUNNING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 77 | return "RUNNING"; | Control transfer | Executes return "RUNNING"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | case ReplayRuntimeState::FINISHED: | Branch, loop or handler | Controls the following block with case ReplayRuntimeState::FINISHED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | return "FINISHED"; | Control transfer | Executes return "FINISHED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-424089144ec3d9"></a>

#### 10.1107 Booster_T2/src/core/replay_loader.cpp

- Package and format — · cpp · mode depends on caller. 427 lines.
- Role replay loader — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/replay_loader.hpp](part_076.md#f-eef388a89a1254).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/replay_loader.hpp"
    2  
    3  #include <cctype>
    4  #include <fstream>
    5  #include <limits>
    6  #include <set>
    7  
    8  
    9  namespace booster_t2
   10  {
   11  
   12  namespace
   13  {
   14  
   15  
   16  bool ExtractUnsigned(
   17      const std::string& line,
   18      const std::string& key,
   19      std::uint64_t& value
   20  )
   21  {
   22      const std::string token =
   23          "\"" + key + "\":";
   24  
   25      const auto pos =
   26          line.find(token);
   27  
   28      if(pos == std::string::npos)
   29      {
   30          return false;
   31      }
   32  
   33      std::size_t i =
   34          pos + token.size();
   35  
   36      while(
   37          i < line.size() &&
   38          std::isspace(
   39              static_cast<unsigned char>(
   40                  line[i])))
   41      {
   42          ++i;
   43      }
   44  
   45      if(
   46          i >= line.size() ||
   47          !std::isdigit(
   48              static_cast<unsigned char>(
   49                  line[i])))
   50      {
   51          return false;
   52      }
   53  
   54      std::uint64_t result = 0;
   55  
   56      while(
   57          i < line.size() &&
   58          std::isdigit(
   59              static_cast<unsigned char>(
   60                  line[i])))
   61      {
   62          const unsigned digit =
   63              static_cast<unsigned>(
   64                  line[i] - '0');
   65  
   66          if(
   67              result >
   68              (
   69                  std::numeric_limits<
   70                      std::uint64_t>::max() -
   71                  digit
   72              ) / 10ULL)
   73          {
   74              return false;
   75          }
   76  
   77          result =
   78              result * 10ULL +
   79              digit;
   80  
   81          ++i;
   82      }
   83  
   84      value = result;
   85  
   86      return true;
   87  }
   88  
   89  
   90  bool ExtractString(
   91      const std::string& line,
   92      const std::string& key,
   93      std::string& value
   94  )
   95  {
   96      const std::string token =
   97          "\"" + key + "\":\"";
   98  
   99      const auto pos =
  100          line.find(token);
  101  
  102      if(pos == std::string::npos)
  103      {
  104          return false;
  105      }
  106  
  107      std::size_t i =
  108          pos + token.size();
  109  
  110      std::string out;
  111  
  112      bool escaped = false;
  113  
  114      for(; i < line.size(); ++i)
  115      {
  116          const char c =
  117              line[i];
  118  
  119          if(escaped)
  120          {
  121              switch(c)
  122              {
  123                  case '"':
  124                      out.push_back('"');
  125                      break;
  126  
  127                  case '\\':
  128                      out.push_back('\\');
  129                      break;
  130  
  131                  case 'n':
  132                      out.push_back('\n');
  133                      break;
  134  
  135                  case 'r':
  136                      out.push_back('\r');
  137                      break;
  138  
  139                  case 't':
  140                      out.push_back('\t');
  141                      break;
  142  
  143                  default:
  144                      out.push_back(c);
  145                      break;
  146              }
  147  
  148              escaped = false;
  149  
  150              continue;
  151          }
  152  
  153          if(c == '\\')
  154          {
  155              escaped = true;
  156  
  157              continue;
  158          }
  159  
  160          if(c == '"')
  161          {
  162              value = out;
  163  
  164              return true;
  165          }
  166  
  167          out.push_back(c);
  168      }
  169  
  170      return false;
  171  }
  172  
  173  
  174  bool ExtractPayloadObject(
  175      const std::string& line,
  176      std::string& payload
  177  )
  178  {
  179      const std::string token =
  180          "\"payload\":";
  181  
  182      const auto pos =
  183          line.find(token);
  184  
  185      if(pos == std::string::npos)
  186      {
  187          return false;
  188      }
  189  
  190      std::size_t i =
  191          pos + token.size();
  192  
  193      while(
  194          i < line.size() &&
  195          std::isspace(
  196              static_cast<unsigned char>(
  197                  line[i])))
  198      {
  199          ++i;
  200      }
  201  
  202      if(
  203          i >= line.size() ||
  204          line[i] != '{')
  205      {
  206          return false;
  207      }
  208  
  209      const std::size_t begin = i;
  210  
  211      int depth = 0;
  212  
  213      bool in_string = false;
  214      bool escaped = false;
  215  
  216      for(; i < line.size(); ++i)
  217      {
  218          const char c =
  219              line[i];
  220  
  221          if(in_string)
  222          {
  223              if(escaped)
  224              {
  225                  escaped = false;
  226  
  227                  continue;
  228              }
  229  
  230              if(c == '\\')
  231              {
  232                  escaped = true;
  233  
  234                  continue;
  235              }
  236  
  237              if(c == '"')
  238              {
  239                  in_string = false;
  240              }
  241  
  242              continue;
  243          }
  244  
  245          if(c == '"')
  246          {
  247              in_string = true;
  248  
  249              continue;
  250          }
  251  
  252          if(c == '{')
  253          {
  254              ++depth;
  255          }
  256          else if(c == '}')
  257          {
  258              --depth;
  259  
  260              if(depth == 0)
  261              {
  262                  payload =
  263                      line.substr(
  264                          begin,
  265                          i - begin + 1);
  266  
  267                  return true;
  268              }
  269  
  270              if(depth < 0)
  271              {
  272                  return false;
  273              }
  274          }
  275      }
  276  
  277      return false;
  278  }
  279  
  280  
  281  }
  282  
  283  
  284  bool
  285  ReplayLoader::Load(
  286      const std::string& file_path
  287  )
  288  {
  289      loaded_ = false;
  290  
  291      artifact_ =
  292          ReplayArtifact{};
  293  
  294      frames_.clear();
  295  
  296      std::ifstream file(
  297          file_path);
  298  
  299      if(!file.is_open())
  300      {
  301          return false;
  302      }
  303  
  304      artifact_.replay_file_path =
  305          file_path;
  306  
  307      std::string line;
  308  
  309      std::set<ReplayChannel>
  310          observed_channels;
  311  
  312      bool first = true;
  313  
  314      while(std::getline(file, line))
  315      {
  316          if(line.empty())
  317          {
  318              continue;
  319          }
  320  
  321          ReplayFrame frame;
  322  
  323          if(
  324              !ExtractUnsigned(
  325                  line,
  326                  "timestamp_ns",
  327                  frame.timestamp))
  328          {
  329              frames_.clear();
  330  
  331              return false;
  332          }
  333  
  334          if(
  335              !ExtractUnsigned(
  336                  line,
  337                  "sequence",
  338                  frame.sequence))
  339          {
  340              frames_.clear();
  341  
  342              return false;
  343          }
  344  
  345          if(
  346              !ExtractString(
  347                  line,
  348                  "source",
  349                  frame.source))
  350          {
  351              frames_.clear();
  352  
  353              return false;
  354          }
  355  
  356          if(
  357              !ExtractPayloadObject(
  358                  line,
  359                  frame.payload))
  360          {
  361              frames_.clear();
  362  
  363              return false;
  364          }
  365  
  366          frame.channel =
  367              ReplayChannelFromSource(
  368                  frame.source);
  369  
  370          if(first)
  371          {
  372              artifact_.timestamp_start =
  373                  frame.timestamp;
  374  
  375              first = false;
  376          }
  377  
  378          artifact_.timestamp_end =
  379              frame.timestamp;
  380  
  381          observed_channels.insert(
  382              frame.channel);
  383  
  384          frames_.push_back(
  385              frame);
  386      }
  387  
  388      if(frames_.empty())
  389      {
  390          return false;
  391      }
  392  
  393      artifact_.frame_count =
  394          frames_.size();
  395  
  396      artifact_.channels.assign(
  397          observed_channels.begin(),
  398          observed_channels.end());
  399  
  400      loaded_ = true;
  401  
  402      return true;
  403  }
  404  
  405  
  406  bool
  407  ReplayLoader::IsLoaded() const
  408  {
  409      return loaded_;
  410  }
  411  
  412  
  413  const ReplayArtifact&
  414  ReplayLoader::Artifact() const
  415  {
  416      return artifact_;
  417  }
  418  
  419  
  420  const std::vector<ReplayFrame>&
  421  ReplayLoader::Frames() const
  422  {
  423      return frames_;
  424  }
  425  
  426  
  427  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/replay_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cctype&gt; | Preprocessor directive | Applies #include &lt;cctype&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;fstream&gt; | Preprocessor directive | Applies #include &lt;fstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;set&gt; | Preprocessor directive | Applies #include &lt;set&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | namespace | Statement / continuation | Contributes namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | bool ExtractUnsigned( | Call, signature or argument list | Uses ExtractUnsigned in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtractUnsigned |
| 17 | const std::string& line, | Statement / continuation | Contributes const std::string& line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | const std::string& key, | Statement / continuation | Contributes const std::string& key, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | std::uint64_t& value | Statement / continuation | Contributes std::uint64_t& value to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | const std::string token = | Statement / continuation | Contributes const std::string token = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | "\\"" + key + "\\":"; | Statement / continuation | Contributes "\\"" + key + "\\":"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | const auto pos = | Statement / continuation | Contributes const auto pos = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | line.find(token); | Call, signature or argument list | Uses line.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.find |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | if(pos == std::string::npos) | Branch, loop or handler | Controls the following block with if(pos == std::string::npos). | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | std::size_t i = | Statement / continuation | Contributes std::size_t i = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | pos + token.size(); | Call, signature or argument list | Uses token.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | token.size |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | while( | Branch, loop or handler | Controls the following block with while(. | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | i &lt; line.size() && | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 38 | std::isspace( | Call, signature or argument list | Uses std::isspace in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isspace |
| 39 | static_cast&lt;unsigned char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 40 | line[i]))) | Statement / continuation | Contributes line[i]))) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | ++i; | Statement / continuation | Contributes ++i; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | i &gt;= line.size() \|\| | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 47 | !std::isdigit( | Call, signature or argument list | Uses std::isdigit in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isdigit |
| 48 | static_cast&lt;unsigned char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 49 | line[i]))) | Statement / continuation | Contributes line[i]))) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | std::uint64_t result = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t result = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | while( | Branch, loop or handler | Controls the following block with while(. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | i &lt; line.size() && | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 58 | std::isdigit( | Call, signature or argument list | Uses std::isdigit in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isdigit |
| 59 | static_cast&lt;unsigned char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 60 | line[i]))) | Statement / continuation | Contributes line[i]))) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | const unsigned digit = | Statement / continuation | Contributes const unsigned digit = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | static_cast&lt;unsigned&gt;( | Call, signature or argument list | Uses unsigned&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | unsigned&gt; |
| 64 | line[i] - '0'); | Statement / continuation | Contributes line[i] - '0'); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | result &gt; | Statement / continuation | Contributes result &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | std::numeric_limits&lt; | Statement / continuation | Contributes std::numeric_limits&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | std::uint64_t&gt;::max() - | Call, signature or argument list | Uses std::uint64_t&gt;::max in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::uint64_t&gt;::max |
| 71 | digit | Statement / continuation | Contributes digit to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | ) / 10ULL) | Statement / continuation | Contributes ) / 10ULL) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | result * 10ULL + | Statement / continuation | Contributes result * 10ULL + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | digit; | Statement / continuation | Contributes digit; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | ++i; | Statement / continuation | Contributes ++i; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | value = result; | Assignment / declaration | Sets or initializes state with value = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | bool ExtractString( | Call, signature or argument list | Uses ExtractString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtractString |
| 91 | const std::string& line, | Statement / continuation | Contributes const std::string& line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | const std::string& key, | Statement / continuation | Contributes const std::string& key, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | std::string& value | Statement / continuation | Contributes std::string& value to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | const std::string token = | Statement / continuation | Contributes const std::string token = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | "\\"" + key + "\\":\\""; | Statement / continuation | Contributes "\\"" + key + "\\":\\""; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | const auto pos = | Statement / continuation | Contributes const auto pos = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | line.find(token); | Call, signature or argument list | Uses line.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.find |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | if(pos == std::string::npos) | Branch, loop or handler | Controls the following block with if(pos == std::string::npos). | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | std::size_t i = | Statement / continuation | Contributes std::size_t i = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | pos + token.size(); | Call, signature or argument list | Uses token.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | token.size |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | std::string out; | Statement / continuation | Contributes std::string out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | bool escaped = false; | Assignment / declaration | Sets or initializes state with bool escaped = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | for(; i &lt; line.size(); ++i) | Branch, loop or handler | Controls the following block with for(; i &lt; line.size(); ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | const char c = | Statement / continuation | Contributes const char c = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | line[i]; | Statement / continuation | Contributes line[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | if(escaped) | Branch, loop or handler | Controls the following block with if(escaped). | Can change which calls and state updates execute. | Enclosing implementation |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | switch(c) | Branch, loop or handler | Controls the following block with switch(c). | Can change which calls and state updates execute. | Enclosing implementation |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | case '"': | Branch, loop or handler | Controls the following block with case '"':. | Can change which calls and state updates execute. | Enclosing implementation |
| 124 | out.push_back('"'); | Call, signature or argument list | Uses out.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | out.push_back |
| 125 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | case '\\\\': | Branch, loop or handler | Controls the following block with case '\\\\':. | Can change which calls and state updates execute. | Enclosing implementation |
| 128 | out.push_back('\\\\'); | Call, signature or argument list | Uses out.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | out.push_back |
| 129 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | case 'n': | Branch, loop or handler | Controls the following block with case 'n':. | Can change which calls and state updates execute. | Enclosing implementation |
| 132 | out.push_back('\\n'); | Call, signature or argument list | Uses out.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | out.push_back |
| 133 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | case 'r': | Branch, loop or handler | Controls the following block with case 'r':. | Can change which calls and state updates execute. | Enclosing implementation |
| 136 | out.push_back('\\r'); | Call, signature or argument list | Uses out.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | out.push_back |
| 137 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | case 't': | Branch, loop or handler | Controls the following block with case 't':. | Can change which calls and state updates execute. | Enclosing implementation |
| 140 | out.push_back('\\t'); | Call, signature or argument list | Uses out.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | out.push_back |
| 141 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | out.push_back(c); | Call, signature or argument list | Uses out.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | out.push_back |
| 145 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | escaped = false; | Assignment / declaration | Sets or initializes state with escaped = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | if(c == '\\\\') | Branch, loop or handler | Controls the following block with if(c == '\\\\'). | Can change which calls and state updates execute. | Enclosing implementation |
| 154 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | escaped = true; | Assignment / declaration | Sets or initializes state with escaped = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 158 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | if(c == '"') | Branch, loop or handler | Controls the following block with if(c == '"'). | Can change which calls and state updates execute. | Enclosing implementation |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | value = out; | Assignment / declaration | Sets or initializes state with value = out;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | out.push_back(c); | Call, signature or argument list | Uses out.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | out.push_back |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | bool ExtractPayloadObject( | Call, signature or argument list | Uses ExtractPayloadObject in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtractPayloadObject |
| 175 | const std::string& line, | Statement / continuation | Contributes const std::string& line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | std::string& payload | Statement / continuation | Contributes std::string& payload to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | const std::string token = | Statement / continuation | Contributes const std::string token = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | "\\"payload\\":"; | Statement / continuation | Contributes "\\"payload\\":"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | const auto pos = | Statement / continuation | Contributes const auto pos = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | line.find(token); | Call, signature or argument list | Uses line.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.find |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | if(pos == std::string::npos) | Branch, loop or handler | Controls the following block with if(pos == std::string::npos). | Can change which calls and state updates execute. | Enclosing implementation |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 188 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | std::size_t i = | Statement / continuation | Contributes std::size_t i = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | pos + token.size(); | Call, signature or argument list | Uses token.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | token.size |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | while( | Branch, loop or handler | Controls the following block with while(. | Can change which calls and state updates execute. | Enclosing implementation |
| 194 | i &lt; line.size() && | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 195 | std::isspace( | Call, signature or argument list | Uses std::isspace in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isspace |
| 196 | static_cast&lt;unsigned char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 197 | line[i]))) | Statement / continuation | Contributes line[i]))) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | ++i; | Statement / continuation | Contributes ++i; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 203 | i &gt;= line.size() \|\| | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 204 | line[i] != '{') | Statement / continuation | Contributes line[i] != '{') to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 207 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | const std::size_t begin = i; | Assignment / declaration | Sets or initializes state with const std::size_t begin = i;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | int depth = 0; | Assignment / declaration | Sets or initializes state with int depth = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | bool in_string = false; | Assignment / declaration | Sets or initializes state with bool in_string = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 214 | bool escaped = false; | Assignment / declaration | Sets or initializes state with bool escaped = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | for(; i &lt; line.size(); ++i) | Branch, loop or handler | Controls the following block with for(; i &lt; line.size(); ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 217 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | const char c = | Statement / continuation | Contributes const char c = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | line[i]; | Statement / continuation | Contributes line[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | if(in_string) | Branch, loop or handler | Controls the following block with if(in_string). | Can change which calls and state updates execute. | Enclosing implementation |
| 222 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | if(escaped) | Branch, loop or handler | Controls the following block with if(escaped). | Can change which calls and state updates execute. | Enclosing implementation |
| 224 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | escaped = false; | Assignment / declaration | Sets or initializes state with escaped = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 228 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | if(c == '\\\\') | Branch, loop or handler | Controls the following block with if(c == '\\\\'). | Can change which calls and state updates execute. | Enclosing implementation |
| 231 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | escaped = true; | Assignment / declaration | Sets or initializes state with escaped = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 235 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | if(c == '"') | Branch, loop or handler | Controls the following block with if(c == '"'). | Can change which calls and state updates execute. | Enclosing implementation |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | in_string = false; | Assignment / declaration | Sets or initializes state with in_string = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 240 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 243 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | if(c == '"') | Branch, loop or handler | Controls the following block with if(c == '"'). | Can change which calls and state updates execute. | Enclosing implementation |
| 246 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | in_string = true; | Assignment / declaration | Sets or initializes state with in_string = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 250 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | if(c == '{') | Branch, loop or handler | Controls the following block with if(c == '{'). | Can change which calls and state updates execute. | Enclosing implementation |
| 253 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | ++depth; | Statement / continuation | Contributes ++depth; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | else if(c == '}') | Branch, loop or handler | Controls the following block with else if(c == '}'). | Can change which calls and state updates execute. | Enclosing implementation |
| 257 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | --depth; | Statement / continuation | Contributes --depth; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | if(depth == 0) | Branch, loop or handler | Controls the following block with if(depth == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 261 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | payload = | Statement / continuation | Contributes payload = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | line.substr( | Call, signature or argument list | Uses line.substr in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.substr |
| 264 | begin, | Statement / continuation | Contributes begin, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | i - begin + 1); | Statement / continuation | Contributes i - begin + 1); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 268 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | if(depth &lt; 0) | Branch, loop or handler | Controls the following block with if(depth &lt; 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 271 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 272 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 278 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | ReplayLoader::Load( | Call, signature or argument list | Uses ReplayLoader::Load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayLoader::Load |
| 286 | const std::string& file_path | Statement / continuation | Contributes const std::string& file_path to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 | loaded_ = false; | Assignment / declaration | Sets or initializes state with loaded_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | artifact_ = | Statement / continuation | Contributes artifact_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | ReplayArtifact{}; | Statement / continuation | Contributes ReplayArtifact{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | frames_.clear(); | Call, signature or argument list | Uses frames_.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames_.clear |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | std::ifstream file( | Call, signature or argument list | Uses file in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | file |
| 297 | file_path); | Statement / continuation | Contributes file_path); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | if(!file.is_open()) | Branch, loop or handler | Controls the following block with if(!file.is_open()). | Can change which calls and state updates execute. | Enclosing implementation |
| 300 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 301 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 302 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | artifact_.replay_file_path = | Statement / continuation | Contributes artifact_.replay_file_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | file_path; | Statement / continuation | Contributes file_path; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | std::string line; | Statement / continuation | Contributes std::string line; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | std::set&lt;ReplayChannel&gt; | Statement / continuation | Contributes std::set&lt;ReplayChannel&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | observed_channels; | Statement / continuation | Contributes observed_channels; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | bool first = true; | Assignment / declaration | Sets or initializes state with bool first = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | while(std::getline(file, line)) | Branch, loop or handler | Controls the following block with while(std::getline(file, line)). | Can change which calls and state updates execute. | Enclosing implementation |
| 315 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 | if(line.empty()) | Branch, loop or handler | Controls the following block with if(line.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 317 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 318 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 319 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | ReplayFrame frame; | Statement / continuation | Contributes ReplayFrame frame; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 324 | !ExtractUnsigned( | Call, signature or argument list | Uses ExtractUnsigned in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtractUnsigned |
| 325 | line, | Statement / continuation | Contributes line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | "timestamp_ns", | Statement / continuation | Contributes "timestamp_ns", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | frame.timestamp)) | Statement / continuation | Contributes frame.timestamp)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | frames_.clear(); | Call, signature or argument list | Uses frames_.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames_.clear |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 332 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 335 | !ExtractUnsigned( | Call, signature or argument list | Uses ExtractUnsigned in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtractUnsigned |
| 336 | line, | Statement / continuation | Contributes line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | "sequence", | Statement / continuation | Contributes "sequence", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | frame.sequence)) | Statement / continuation | Contributes frame.sequence)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | frames_.clear(); | Call, signature or argument list | Uses frames_.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames_.clear |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 343 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 346 | !ExtractString( | Call, signature or argument list | Uses ExtractString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtractString |
| 347 | line, | Statement / continuation | Contributes line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | "source", | Statement / continuation | Contributes "source", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | frame.source)) | Statement / continuation | Contributes frame.source)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | frames_.clear(); | Call, signature or argument list | Uses frames_.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames_.clear |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 354 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 357 | !ExtractPayloadObject( | Call, signature or argument list | Uses ExtractPayloadObject in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtractPayloadObject |
| 358 | line, | Statement / continuation | Contributes line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | frame.payload)) | Statement / continuation | Contributes frame.payload)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 361 | frames_.clear(); | Call, signature or argument list | Uses frames_.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames_.clear |
| 362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 363 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 364 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | frame.channel = | Statement / continuation | Contributes frame.channel = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | ReplayChannelFromSource( | Call, signature or argument list | Uses ReplayChannelFromSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayChannelFromSource |
| 368 | frame.source); | Statement / continuation | Contributes frame.source); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 | if(first) | Branch, loop or handler | Controls the following block with if(first). | Can change which calls and state updates execute. | Enclosing implementation |
| 371 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 | artifact_.timestamp_start = | Statement / continuation | Contributes artifact_.timestamp_start = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | frame.timestamp; | Statement / continuation | Contributes frame.timestamp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | first = false; | Assignment / declaration | Sets or initializes state with first = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 376 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 377 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 378 | artifact_.timestamp_end = | Statement / continuation | Contributes artifact_.timestamp_end = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | frame.timestamp; | Statement / continuation | Contributes frame.timestamp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 381 | observed_channels.insert( | Call, signature or argument list | Uses observed_channels.insert in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | observed_channels.insert |
| 382 | frame.channel); | Statement / continuation | Contributes frame.channel); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 384 | frames_.push_back( | Call, signature or argument list | Uses frames_.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames_.push_back |
| 385 | frame); | Statement / continuation | Contributes frame); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 387 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 388 | if(frames_.empty()) | Branch, loop or handler | Controls the following block with if(frames_.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 389 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 390 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 391 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | artifact_.frame_count = | Statement / continuation | Contributes artifact_.frame_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | frames_.size(); | Call, signature or argument list | Uses frames_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames_.size |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | artifact_.channels.assign( | Call, signature or argument list | Uses artifact_.channels.assign in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | artifact_.channels.assign |
| 397 | observed_channels.begin(), | Call, signature or argument list | Uses observed_channels.begin in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | observed_channels.begin |
| 398 | observed_channels.end()); | Call, signature or argument list | Uses observed_channels.end in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | observed_channels.end |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | loaded_ = true; | Assignment / declaration | Sets or initializes state with loaded_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 401 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 402 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 403 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 407 | ReplayLoader::IsLoaded() const | Call, signature or argument list | Uses ReplayLoader::IsLoaded in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayLoader::IsLoaded |
| 408 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 409 | return loaded_; | Control transfer | Executes return loaded_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 410 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | const ReplayArtifact& | Statement / continuation | Contributes const ReplayArtifact& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 414 | ReplayLoader::Artifact() const | Call, signature or argument list | Uses ReplayLoader::Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayLoader::Artifact |
| 415 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 416 | return artifact_; | Control transfer | Executes return artifact_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 417 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 420 | const std::vector&lt;ReplayFrame&gt;& | Statement / continuation | Contributes const std::vector&lt;ReplayFrame&gt;& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | ReplayLoader::Frames() const | Call, signature or argument list | Uses ReplayLoader::Frames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayLoader::Frames |
| 422 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 423 | return frames_; | Control transfer | Executes return frames_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 424 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 425 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 426 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 427 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-9df37be07dc28a"></a>

#### 10.1108 Booster_T2/src/core/replay_validator.cpp

- Package and format — · cpp · mode depends on caller. 154 lines.
- Role replay validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/replay_validator.hpp](part_076.md#f-0feb81e168fc16).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/replay_validator.hpp"
    2  
    3  
    4  namespace booster_t2
    5  {
    6  
    7  
    8  ReplayValidationResult
    9  ReplayValidator::Validate(
   10      const ReplayArtifact& artifact,
   11      const std::vector<ReplayFrame>& frames
   12  )
   13  {
   14      ReplayValidationResult result;
   15  
   16      if(
   17          !ValidateArtifact(
   18              artifact,
   19              result.reason))
   20      {
   21          return result;
   22      }
   23  
   24      if(
   25          !ValidateFrames(
   26              frames,
   27              result.reason))
   28      {
   29          return result;
   30      }
   31  
   32      result.valid = true;
   33  
   34      result.reason = "VALID";
   35  
   36      return result;
   37  }
   38  
   39  
   40  bool
   41  ReplayValidator::ValidateArtifact(
   42      const ReplayArtifact& artifact,
   43      std::string& reason
   44  )
   45  {
   46      if(
   47          artifact.timestamp_start >
   48          artifact.timestamp_end)
   49      {
   50          reason =
   51              "invalid timestamp range";
   52  
   53          return false;
   54      }
   55  
   56      /*
   57       * session_id and robot_id are optional because the
   58       * Section 30 JSONL schema does not contain them.
   59       */
   60  
   61      return true;
   62  }
   63  
   64  
   65  bool
   66  ReplayValidator::ValidateFrames(
   67      const std::vector<ReplayFrame>& frames,
   68      std::string& reason
   69  )
   70  {
   71      if(frames.empty())
   72      {
   73          reason =
   74              "empty replay";
   75  
   76          return false;
   77      }
   78  
   79      std::uint64_t previous_timestamp =
   80          frames.front().timestamp;
   81  
   82      std::uint64_t previous_sequence =
   83          frames.front().sequence;
   84  
   85      for(
   86          std::size_t i = 0;
   87          i < frames.size();
   88          ++i)
   89      {
   90          const auto& frame =
   91              frames[i];
   92  
   93          if(frame.timestamp == 0)
   94          {
   95              reason =
   96                  "zero timestamp";
   97  
   98              return false;
   99          }
  100  
  101          if(frame.source.empty())
  102          {
  103              reason =
  104                  "empty source";
  105  
  106              return false;
  107          }
  108  
  109          if(
  110              frame.payload.size() < 2 ||
  111              frame.payload.front() != '{' ||
  112              frame.payload.back() != '}')
  113          {
  114              reason =
  115                  "invalid payload object";
  116  
  117              return false;
  118          }
  119  
  120          if(i > 0)
  121          {
  122              if(
  123                  frame.timestamp <
  124                  previous_timestamp)
  125              {
  126                  reason =
  127                      "timestamp order error";
  128  
  129                  return false;
  130              }
  131  
  132              if(
  133                  frame.sequence <=
  134                  previous_sequence)
  135              {
  136                  reason =
  137                      "sequence order error";
  138  
  139                  return false;
  140              }
  141          }
  142  
  143          previous_timestamp =
  144              frame.timestamp;
  145  
  146          previous_sequence =
  147              frame.sequence;
  148      }
  149  
  150      return true;
  151  }
  152  
  153  
  154  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/replay_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | ReplayValidationResult | Statement / continuation | Contributes ReplayValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ReplayValidator::Validate( | Call, signature or argument list | Uses ReplayValidator::Validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayValidator::Validate |
| 10 | const ReplayArtifact& artifact, | Statement / continuation | Contributes const ReplayArtifact& artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | const std::vector&lt;ReplayFrame&gt;& frames | Statement / continuation | Contributes const std::vector&lt;ReplayFrame&gt;& frames to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | ReplayValidationResult result; | Statement / continuation | Contributes ReplayValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | !ValidateArtifact( | Call, signature or argument list | Uses ValidateArtifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ValidateArtifact |
| 18 | artifact, | Statement / continuation | Contributes artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | result.reason)) | Statement / continuation | Contributes result.reason)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | !ValidateFrames( | Call, signature or argument list | Uses ValidateFrames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ValidateFrames |
| 26 | frames, | Statement / continuation | Contributes frames, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | result.reason)) | Statement / continuation | Contributes result.reason)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | result.valid = true; | Assignment / declaration | Sets or initializes state with result.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | result.reason = "VALID"; | Assignment / declaration | Sets or initializes state with result.reason = "VALID";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ReplayValidator::ValidateArtifact( | Call, signature or argument list | Uses ReplayValidator::ValidateArtifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayValidator::ValidateArtifact |
| 42 | const ReplayArtifact& artifact, | Statement / continuation | Contributes const ReplayArtifact& artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | artifact.timestamp_start &gt; | Statement / continuation | Contributes artifact.timestamp_start &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | artifact.timestamp_end) | Statement / continuation | Contributes artifact.timestamp_end) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "invalid timestamp range"; | Statement / continuation | Contributes "invalid timestamp range"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * session_id and robot_id are optional because the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * Section 30 JSONL schema does not contain them. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | ReplayValidator::ValidateFrames( | Call, signature or argument list | Uses ReplayValidator::ValidateFrames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayValidator::ValidateFrames |
| 67 | const std::vector&lt;ReplayFrame&gt;& frames, | Statement / continuation | Contributes const std::vector&lt;ReplayFrame&gt;& frames, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | if(frames.empty()) | Branch, loop or handler | Controls the following block with if(frames.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "empty replay"; | Statement / continuation | Contributes "empty replay"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | std::uint64_t previous_timestamp = | Statement / continuation | Contributes std::uint64_t previous_timestamp = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | frames.front().timestamp; | Call, signature or argument list | Uses frames.front in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames.front |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | std::uint64_t previous_sequence = | Statement / continuation | Contributes std::uint64_t previous_sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | frames.front().sequence; | Call, signature or argument list | Uses frames.front in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames.front |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | for( | Branch, loop or handler | Controls the following block with for(. | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | std::size_t i = 0; | Assignment / declaration | Sets or initializes state with std::size_t i = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | i &lt; frames.size(); | Call, signature or argument list | Uses frames.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frames.size |
| 88 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | const auto& frame = | Statement / continuation | Contributes const auto& frame = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | frames[i]; | Statement / continuation | Contributes frames[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | if(frame.timestamp == 0) | Branch, loop or handler | Controls the following block with if(frame.timestamp == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | "zero timestamp"; | Statement / continuation | Contributes "zero timestamp"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 99 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | if(frame.source.empty()) | Branch, loop or handler | Controls the following block with if(frame.source.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 102 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | "empty source"; | Statement / continuation | Contributes "empty source"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | frame.payload.size() &lt; 2 \|\| | Call, signature or argument list | Uses frame.payload.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frame.payload.size |
| 111 | frame.payload.front() != '{' \|\| | Call, signature or argument list | Uses frame.payload.front in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frame.payload.front |
| 112 | frame.payload.back() != '}') | Call, signature or argument list | Uses frame.payload.back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frame.payload.back |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | "invalid payload object"; | Statement / continuation | Contributes "invalid payload object"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | if(i &gt; 0) | Branch, loop or handler | Controls the following block with if(i &gt; 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 123 | frame.timestamp &lt; | Statement / continuation | Contributes frame.timestamp &lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | previous_timestamp) | Statement / continuation | Contributes previous_timestamp) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | "timestamp order error"; | Statement / continuation | Contributes "timestamp order error"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 133 | frame.sequence &lt;= | Statement / continuation | Contributes frame.sequence &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | previous_sequence) | Statement / continuation | Contributes previous_sequence) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | "sequence order error"; | Statement / continuation | Contributes "sequence order error"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 140 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | previous_timestamp = | Statement / continuation | Contributes previous_timestamp = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | frame.timestamp; | Statement / continuation | Contributes frame.timestamp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | previous_sequence = | Statement / continuation | Contributes previous_sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | frame.sequence; | Statement / continuation | Contributes frame.sequence; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2c2355056f70e4"></a>

#### 10.1109 Booster_T2/src/core/robot_mode_status.cpp

- Package and format — · cpp · mode depends on caller. 32 lines.
- Role robot mode status — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/robot_mode_status.hpp](part_076.md#f-ad176d787fd30d).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/robot_mode_status.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* modeStatusQueryStateToString(
    6      ModeStatusQueryState state)
    7  {
    8      switch (state)
    9      {
   10          case ModeStatusQueryState::UNKNOWN:
   11              return "UNKNOWN";
   12  
   13          case ModeStatusQueryState::OK:
   14              return "OK";
   15  
   16          case ModeStatusQueryState::NOT_CONNECTED:
   17              return "NOT_CONNECTED";
   18  
   19          case ModeStatusQueryState::SERVICE_UNAVAILABLE:
   20              return "SERVICE_UNAVAILABLE";
   21  
   22          case ModeStatusQueryState::TIMEOUT:
   23              return "TIMEOUT";
   24  
   25          case ModeStatusQueryState::ERROR:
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
| 1 | #include "booster_t2/robot_mode_status.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_mode_status.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* modeStatusQueryStateToString( | Call, signature or argument list | Uses modeStatusQueryStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | modeStatusQueryStateToString |
| 6 | ModeStatusQueryState state) | Statement / continuation | Contributes ModeStatusQueryState state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (state) | Branch, loop or handler | Controls the following block with switch (state). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case ModeStatusQueryState::UNKNOWN: | Branch, loop or handler | Controls the following block with case ModeStatusQueryState::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case ModeStatusQueryState::OK: | Branch, loop or handler | Controls the following block with case ModeStatusQueryState::OK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "OK"; | Control transfer | Executes return "OK"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case ModeStatusQueryState::NOT_CONNECTED: | Branch, loop or handler | Controls the following block with case ModeStatusQueryState::NOT_CONNECTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "NOT_CONNECTED"; | Control transfer | Executes return "NOT_CONNECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case ModeStatusQueryState::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case ModeStatusQueryState::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case ModeStatusQueryState::TIMEOUT: | Branch, loop or handler | Controls the following block with case ModeStatusQueryState::TIMEOUT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | return "TIMEOUT"; | Control transfer | Executes return "TIMEOUT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | case ModeStatusQueryState::ERROR: | Branch, loop or handler | Controls the following block with case ModeStatusQueryState::ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | return "ERROR"; | Control transfer | Executes return "ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-10ac9316bac824"></a>

#### 10.1110 Booster_T2/src/core/state_store.cpp

- Package and format — · cpp · mode depends on caller. 87 lines.
- Role state store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/state_store.hpp](part_076.md#f-76d7ca1632c363).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/state_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void StateStore::reset()
    6  {
    7      std::lock_guard<std::mutex> lock(mutex_);
    8  
    9      state_ = RobotState{};
   10  }
   11  
   12  void StateStore::setConnected(bool connected)
   13  {
   14      std::lock_guard<std::mutex> lock(mutex_);
   15  
   16      state_.connected = connected;
   17  }
   18  
   19  void StateStore::setMode(const std::string& mode)
   20  {
   21      std::lock_guard<std::mutex> lock(mutex_);
   22  
   23      state_.mode = mode;
   24  }
   25  
   26  void StateStore::setStatus(const std::string& status)
   27  {
   28      std::lock_guard<std::mutex> lock(mutex_);
   29  
   30      state_.status = status;
   31  }
   32  
   33  void StateStore::updateImu(const ImuState& state)
   34  {
   35      std::lock_guard<std::mutex> lock(mutex_);
   36  
   37      state_.imu = state;
   38  }
   39  
   40  void StateStore::updateBattery(const BatteryState& state)
   41  {
   42      std::lock_guard<std::mutex> lock(mutex_);
   43  
   44      state_.battery = state;
   45  }
   46  
   47  void StateStore::updateOdometry(const OdomState& state)
   48  {
   49      std::lock_guard<std::mutex> lock(mutex_);
   50  
   51      state_.odom = state;
   52  }
   53  
   54  void StateStore::updateFallState(
   55      const FallState& state)
   56  {
   57      std::lock_guard<std::mutex> lock(mutex_);
   58  
   59      state_.fall = state;
   60  }
   61  
   62  void StateStore::updateRemoteController(
   63      const RemoteControllerState& state)
   64  {
   65      std::lock_guard<std::mutex> lock(mutex_);
   66  
   67      state_.remote_controller = state;
   68  }
   69  
   70  void StateStore::updateJoints(
   71      const std::vector<JointState>& joints,
   72      uint64_t timestamp_ns)
   73  {
   74      std::lock_guard<std::mutex> lock(mutex_);
   75  
   76      state_.joints = joints;
   77      state_.joints_timestamp_ns = timestamp_ns;
   78  }
   79  
   80  RobotState StateStore::snapshot() const
   81  {
   82      std::lock_guard<std::mutex> lock(mutex_);
   83  
   84      return state_;
   85  }
   86  
   87  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void StateStore::reset() | Call, signature or argument list | Uses StateStore::reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::reset |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | state_ = RobotState{}; | Assignment / declaration | Sets or initializes state with state_ = RobotState{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | void StateStore::setConnected(bool connected) | Call, signature or argument list | Uses StateStore::setConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::setConnected |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | state_.connected = connected; | Assignment / declaration | Sets or initializes state with state_.connected = connected;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | void StateStore::setMode(const std::string& mode) | Call, signature or argument list | Uses StateStore::setMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::setMode |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | state_.mode = mode; | Assignment / declaration | Sets or initializes state with state_.mode = mode;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | void StateStore::setStatus(const std::string& status) | Call, signature or argument list | Uses StateStore::setStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::setStatus |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | state_.status = status; | Assignment / declaration | Sets or initializes state with state_.status = status;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | void StateStore::updateImu(const ImuState& state) | Call, signature or argument list | Uses StateStore::updateImu in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::updateImu |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | state_.imu = state; | Assignment / declaration | Sets or initializes state with state_.imu = state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | void StateStore::updateBattery(const BatteryState& state) | Call, signature or argument list | Uses StateStore::updateBattery in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::updateBattery |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | state_.battery = state; | Assignment / declaration | Sets or initializes state with state_.battery = state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | void StateStore::updateOdometry(const OdomState& state) | Call, signature or argument list | Uses StateStore::updateOdometry in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::updateOdometry |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | state_.odom = state; | Assignment / declaration | Sets or initializes state with state_.odom = state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | void StateStore::updateFallState( | Call, signature or argument list | Uses StateStore::updateFallState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::updateFallState |
| 55 | const FallState& state) | Statement / continuation | Contributes const FallState& state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | state_.fall = state; | Assignment / declaration | Sets or initializes state with state_.fall = state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | void StateStore::updateRemoteController( | Call, signature or argument list | Uses StateStore::updateRemoteController in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::updateRemoteController |
| 63 | const RemoteControllerState& state) | Statement / continuation | Contributes const RemoteControllerState& state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | state_.remote_controller = state; | Assignment / declaration | Sets or initializes state with state_.remote_controller = state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | void StateStore::updateJoints( | Call, signature or argument list | Uses StateStore::updateJoints in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::updateJoints |
| 71 | const std::vector&lt;JointState&gt;& joints, | Statement / continuation | Contributes const std::vector&lt;JointState&gt;& joints, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | uint64_t timestamp_ns) | Statement / continuation | Contributes uint64_t timestamp_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | state_.joints = joints; | Assignment / declaration | Sets or initializes state with state_.joints = joints;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | state_.joints_timestamp_ns = timestamp_ns; | Assignment / declaration | Sets or initializes state with state_.joints_timestamp_ns = timestamp_ns;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | RobotState StateStore::snapshot() const | Call, signature or argument list | Uses StateStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateStore::snapshot |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | return state_; | Control transfer | Executes return state_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-15ece45a19d630"></a>

#### 10.1111 Booster_T2/src/core/t2_end_effector_capabilities.cpp

- Package and format — · cpp · mode depends on caller. 125 lines.
- Role t2 end effector capabilities — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/t2_end_effector_capabilities.hpp](part_076.md#f-6fe3bc6d4eab7e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/t2_end_effector_capabilities.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  EndEffectorCapability
    6  T2EndEffectorCapabilities::query(
    7      EndEffectorOperation operation) const
    8  {
    9      EndEffectorCapability result;
   10  
   11      result.operation = operation;
   12  
   13      switch (operation)
   14      {
   15          case EndEffectorOperation::
   16              SINGLE_HAND_CARTESIAN_MOVE:
   17          {
   18              result.support =
   19                  EndEffectorSupport::UNSUPPORTED_T2;
   20  
   21              result.command_allowed = false;
   22  
   23              result.sdk_method =
   24                  "MoveHandEndEffector / "
   25                  "MoveHandEndEffectorV2";
   26  
   27              result.reason =
   28                  "SDK 1.7.3 documents Cartesian "
   29                  "hand end-effector motion for K1/T1, "
   30                  "not T2.";
   31  
   32              return result;
   33          }
   34  
   35          case EndEffectorOperation::
   36              DUAL_HAND_CARTESIAN_MOVE:
   37          {
   38              result.support =
   39                  EndEffectorSupport::UNSUPPORTED_T2;
   40  
   41              result.command_allowed = false;
   42  
   43              result.sdk_method =
   44                  "MoveDualHandEndEffector";
   45  
   46              result.reason =
   47                  "SDK 1.7.3 documents dual-hand "
   48                  "Cartesian motion for K1/T1, not T2.";
   49  
   50              return result;
   51          }
   52  
   53          case EndEffectorOperation::
   54              STOP_CARTESIAN_MOVE:
   55          {
   56              result.support =
   57                  EndEffectorSupport::UNSUPPORTED_T2;
   58  
   59              result.command_allowed = false;
   60  
   61              result.sdk_method =
   62                  "StopHandEndEffector";
   63  
   64              result.reason =
   65                  "StopHandEndEffector belongs to the "
   66                  "K1/T1 Cartesian planner path.";
   67  
   68              return result;
   69          }
   70  
   71          case EndEffectorOperation::
   72              GRIPPER_CONTROL:
   73          {
   74              result.support =
   75                  EndEffectorSupport::
   76                      DEFERRED_TO_SECTION_22;
   77  
   78              result.command_allowed = false;
   79  
   80              result.sdk_method =
   81                  "ControlGripper";
   82  
   83              result.reason =
   84                  "T2-supported but intentionally "
   85                  "implemented in Section 22.";
   86  
   87              return result;
   88          }
   89  
   90          case EndEffectorOperation::
   91              DEXTEROUS_HAND_CONTROL:
   92          {
   93              result.support =
   94                  EndEffectorSupport::
   95                      DEFERRED_TO_SECTION_23;
   96  
   97              result.command_allowed = false;
   98  
   99              result.sdk_method =
  100                  "ControlDexterousHand";
  101  
  102              result.reason =
  103                  "T2-supported but intentionally "
  104                  "implemented in Section 23.";
  105  
  106              return result;
  107          }
  108  
  109          case EndEffectorOperation::NONE:
  110          default:
  111          {
  112              result.support =
  113                  EndEffectorSupport::UNKNOWN;
  114  
  115              result.command_allowed = false;
  116  
  117              result.reason =
  118                  "No operation selected.";
  119  
  120              return result;
  121          }
  122      }
  123  }
  124  
  125  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/t2_end_effector_capabilities.hpp" | Preprocessor directive | Applies #include "booster_t2/t2_end_effector_capabilities.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | EndEffectorCapability | Statement / continuation | Contributes EndEffectorCapability to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | T2EndEffectorCapabilities::query( | Call, signature or argument list | Uses T2EndEffectorCapabilities::query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | T2EndEffectorCapabilities::query |
| 7 | EndEffectorOperation operation) const | Statement / continuation | Contributes EndEffectorOperation operation) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | EndEffectorCapability result; | Statement / continuation | Contributes EndEffectorCapability result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | result.operation = operation; | Assignment / declaration | Sets or initializes state with result.operation = operation;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | switch (operation) | Branch, loop or handler | Controls the following block with switch (operation). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 16 | SINGLE_HAND_CARTESIAN_MOVE: | Statement / continuation | Contributes SINGLE_HAND_CARTESIAN_MOVE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | result.support = | Statement / continuation | Contributes result.support = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | EndEffectorSupport::UNSUPPORTED_T2; | Statement / continuation | Contributes EndEffectorSupport::UNSUPPORTED_T2; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | result.command_allowed = false; | Assignment / declaration | Sets or initializes state with result.command_allowed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | result.sdk_method = | Statement / continuation | Contributes result.sdk_method = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | "MoveHandEndEffector / " | Statement / continuation | Contributes "MoveHandEndEffector / " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | "MoveHandEndEffectorV2"; | Statement / continuation | Contributes "MoveHandEndEffectorV2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | "SDK 1.7.3 documents Cartesian " | Statement / continuation | Contributes "SDK 1.7.3 documents Cartesian " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | "hand end-effector motion for K1/T1, " | Statement / continuation | Contributes "hand end-effector motion for K1/T1, " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | "not T2."; | Statement / continuation | Contributes "not T2."; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | DUAL_HAND_CARTESIAN_MOVE: | Statement / continuation | Contributes DUAL_HAND_CARTESIAN_MOVE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | result.support = | Statement / continuation | Contributes result.support = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | EndEffectorSupport::UNSUPPORTED_T2; | Statement / continuation | Contributes EndEffectorSupport::UNSUPPORTED_T2; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | result.command_allowed = false; | Assignment / declaration | Sets or initializes state with result.command_allowed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | result.sdk_method = | Statement / continuation | Contributes result.sdk_method = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "MoveDualHandEndEffector"; | Statement / continuation | Contributes "MoveDualHandEndEffector"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "SDK 1.7.3 documents dual-hand " | Statement / continuation | Contributes "SDK 1.7.3 documents dual-hand " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "Cartesian motion for K1/T1, not T2."; | Statement / continuation | Contributes "Cartesian motion for K1/T1, not T2."; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | STOP_CARTESIAN_MOVE: | Statement / continuation | Contributes STOP_CARTESIAN_MOVE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | result.support = | Statement / continuation | Contributes result.support = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | EndEffectorSupport::UNSUPPORTED_T2; | Statement / continuation | Contributes EndEffectorSupport::UNSUPPORTED_T2; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | result.command_allowed = false; | Assignment / declaration | Sets or initializes state with result.command_allowed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | result.sdk_method = | Statement / continuation | Contributes result.sdk_method = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "StopHandEndEffector"; | Statement / continuation | Contributes "StopHandEndEffector"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "StopHandEndEffector belongs to the " | Statement / continuation | Contributes "StopHandEndEffector belongs to the " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "K1/T1 Cartesian planner path."; | Statement / continuation | Contributes "K1/T1 Cartesian planner path."; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | GRIPPER_CONTROL: | Statement / continuation | Contributes GRIPPER_CONTROL: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | result.support = | Statement / continuation | Contributes result.support = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | EndEffectorSupport:: | Statement / continuation | Contributes EndEffectorSupport:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | DEFERRED_TO_SECTION_22; | Statement / continuation | Contributes DEFERRED_TO_SECTION_22; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | result.command_allowed = false; | Assignment / declaration | Sets or initializes state with result.command_allowed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | result.sdk_method = | Statement / continuation | Contributes result.sdk_method = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | "ControlGripper"; | Statement / continuation | Contributes "ControlGripper"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | "T2-supported but intentionally " | Statement / continuation | Contributes "T2-supported but intentionally " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | "implemented in Section 22."; | Statement / continuation | Contributes "implemented in Section 22."; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | DEXTEROUS_HAND_CONTROL: | Statement / continuation | Contributes DEXTEROUS_HAND_CONTROL: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | result.support = | Statement / continuation | Contributes result.support = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | EndEffectorSupport:: | Statement / continuation | Contributes EndEffectorSupport:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | DEFERRED_TO_SECTION_23; | Statement / continuation | Contributes DEFERRED_TO_SECTION_23; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | result.command_allowed = false; | Assignment / declaration | Sets or initializes state with result.command_allowed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | result.sdk_method = | Statement / continuation | Contributes result.sdk_method = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | "ControlDexterousHand"; | Statement / continuation | Contributes "ControlDexterousHand"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | "T2-supported but intentionally " | Statement / continuation | Contributes "T2-supported but intentionally " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | "implemented in Section 23."; | Statement / continuation | Contributes "implemented in Section 23."; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | case EndEffectorOperation::NONE: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::NONE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | result.support = | Statement / continuation | Contributes result.support = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | EndEffectorSupport::UNKNOWN; | Statement / continuation | Contributes EndEffectorSupport::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | result.command_allowed = false; | Assignment / declaration | Sets or initializes state with result.command_allowed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | "No operation selected."; | Statement / continuation | Contributes "No operation selected."; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 121 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b3fca72c3775c1"></a>

#### 10.1112 Booster_T2/src/core/telemetry_formatter.cpp

- Package and format — · cpp · mode depends on caller. 137 lines.
- Role telemetry formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/telemetry_formatter.hpp](part_076.md#f-fe7c642f2cbcea).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/telemetry_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  TelemetryFormatter::escapeJsonString(
   10      const std::string& input)
   11  {
   12      std::ostringstream out;
   13  
   14      for (const unsigned char c : input)
   15      {
   16          switch (c)
   17          {
   18              case '"':
   19                  out << "\\\"";
   20                  break;
   21  
   22              case '\\':
   23                  out << "\\\\";
   24                  break;
   25  
   26              case '\b':
   27                  out << "\\b";
   28                  break;
   29  
   30              case '\f':
   31                  out << "\\f";
   32                  break;
   33  
   34              case '\n':
   35                  out << "\\n";
   36                  break;
   37  
   38              case '\r':
   39                  out << "\\r";
   40                  break;
   41  
   42              case '\t':
   43                  out << "\\t";
   44                  break;
   45  
   46              default:
   47              {
   48                  if (c < 0x20)
   49                  {
   50                      out
   51                          << "\\u"
   52                          << std::hex
   53                          << std::setw(4)
   54                          << std::setfill('0')
   55                          << static_cast<int>(c)
   56                          << std::dec;
   57                  }
   58                  else
   59                  {
   60                      out
   61                          << static_cast<char>(c);
   62                  }
   63  
   64                  break;
   65              }
   66          }
   67      }
   68  
   69      return out.str();
   70  }
   71  
   72  std::string
   73  TelemetryFormatter::recordToJson(
   74      const TelemetryRecord& record) const
   75  {
   76      std::ostringstream out;
   77  
   78      out
   79          << "{"
   80          << "\"timestamp_ns\":"
   81          << record.timestamp_ns
   82          << ","
   83          << "\"sequence\":"
   84          << record.sequence
   85          << ","
   86          << "\"source\":\""
   87          << escapeJsonString(
   88                 record.source)
   89          << "\","
   90          << "\"payload\":"
   91          << record.payload_json
   92          << "}";
   93  
   94      return out.str();
   95  }
   96  
   97  std::string
   98  TelemetryFormatter::resultToJson(
   99      const TelemetryWriteResult& result) const
  100  {
  101      std::ostringstream out;
  102  
  103      out
  104          << "{"
  105          << "\"status\":\""
  106          << telemetryWriteStatusToString(
  107                 result.status)
  108          << "\","
  109          << "\"written\":"
  110          << (
  111              result.written
  112                  ? "true"
  113                  : "false")
  114          << ","
  115          << "\"rotated\":"
  116          << (
  117              result.rotated
  118                  ? "true"
  119                  : "false")
  120          << ","
  121          << "\"sequence\":"
  122          << result.sequence
  123          << ","
  124          << "\"path\":\""
  125          << escapeJsonString(
  126                 result.path)
  127          << "\","
  128          << "\"reason\":\""
  129          << escapeJsonString(
  130                 result.reason)
  131          << "\""
  132          << "}";
  133  
  134      return out.str();
  135  }
  136  
  137  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/telemetry_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | TelemetryFormatter::escapeJsonString( | Call, signature or argument list | Uses TelemetryFormatter::escapeJsonString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryFormatter::escapeJsonString |
| 10 | const std::string& input) | Statement / continuation | Contributes const std::string& input) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | for (const unsigned char c : input) | Branch, loop or handler | Controls the following block with for (const unsigned char c : input). | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | switch (c) | Branch, loop or handler | Controls the following block with switch (c). | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | case '"': | Branch, loop or handler | Controls the following block with case '"':. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | out &lt;&lt; "\\\\\\""; | Statement / continuation | Contributes out &lt;&lt; "\\\\\\""; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case '\\\\': | Branch, loop or handler | Controls the following block with case '\\\\':. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | out &lt;&lt; "\\\\\\\\"; | Statement / continuation | Contributes out &lt;&lt; "\\\\\\\\"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | case '\\b': | Branch, loop or handler | Controls the following block with case '\\b':. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | out &lt;&lt; "\\\\b"; | Statement / continuation | Contributes out &lt;&lt; "\\\\b"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | case '\\f': | Branch, loop or handler | Controls the following block with case '\\f':. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | out &lt;&lt; "\\\\f"; | Statement / continuation | Contributes out &lt;&lt; "\\\\f"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | case '\\n': | Branch, loop or handler | Controls the following block with case '\\n':. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | out &lt;&lt; "\\\\n"; | Statement / continuation | Contributes out &lt;&lt; "\\\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | case '\\r': | Branch, loop or handler | Controls the following block with case '\\r':. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | out &lt;&lt; "\\\\r"; | Statement / continuation | Contributes out &lt;&lt; "\\\\r"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | case '\\t': | Branch, loop or handler | Controls the following block with case '\\t':. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | out &lt;&lt; "\\\\t"; | Statement / continuation | Contributes out &lt;&lt; "\\\\t"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | if (c &lt; 0x20) | Branch, loop or handler | Controls the following block with if (c &lt; 0x20). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | &lt;&lt; "\\\\u" | JSX or markup | Contributes &lt;&lt; "\\\\u" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; std::hex | JSX or markup | Contributes &lt;&lt; std::hex to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | &lt;&lt; std::setw(4) | Call, signature or argument list | Uses std::setw in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setw |
| 54 | &lt;&lt; std::setfill('0') | Call, signature or argument list | Uses std::setfill in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setfill |
| 55 | &lt;&lt; static_cast&lt;int&gt;(c) | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 56 | &lt;&lt; std::dec; | JSX or markup | Contributes &lt;&lt; std::dec; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; static_cast&lt;char&gt;(c); | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | TelemetryFormatter::recordToJson( | Call, signature or argument list | Uses TelemetryFormatter::recordToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryFormatter::recordToJson |
| 74 | const TelemetryRecord& record) const | Statement / continuation | Contributes const TelemetryRecord& record) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "\\"timestamp_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"timestamp_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; record.timestamp_ns | JSX or markup | Contributes &lt;&lt; record.timestamp_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; "\\"sequence\\":" | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; record.sequence | JSX or markup | Contributes &lt;&lt; record.sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "\\"source\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; escapeJsonString( | Call, signature or argument list | Uses escapeJsonString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | escapeJsonString |
| 88 | record.source) | Statement / continuation | Contributes record.source) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "\\"payload\\":" | JSX or markup | Contributes &lt;&lt; "\\"payload\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; record.payload_json | JSX or markup | Contributes &lt;&lt; record.payload_json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | TelemetryFormatter::resultToJson( | Call, signature or argument list | Uses TelemetryFormatter::resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryFormatter::resultToJson |
| 99 | const TelemetryWriteResult& result) const | Statement / continuation | Contributes const TelemetryWriteResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; telemetryWriteStatusToString( | Call, signature or argument list | Uses telemetryWriteStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | telemetryWriteStatusToString |
| 107 | result.status) | Statement / continuation | Contributes result.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; "\\"written\\":" | JSX or markup | Contributes &lt;&lt; "\\"written\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | result.written | Statement / continuation | Contributes result.written to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "\\"rotated\\":" | JSX or markup | Contributes &lt;&lt; "\\"rotated\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | result.rotated | Statement / continuation | Contributes result.rotated to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; "\\"sequence\\":" | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; result.sequence | JSX or markup | Contributes &lt;&lt; result.sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; "\\"path\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"path\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; escapeJsonString( | Call, signature or argument list | Uses escapeJsonString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | escapeJsonString |
| 126 | result.path) | Statement / continuation | Contributes result.path) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; "\\"reason\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"reason\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | &lt;&lt; escapeJsonString( | Call, signature or argument list | Uses escapeJsonString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | escapeJsonString |
| 130 | result.reason) | Statement / continuation | Contributes result.reason) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4c71eb1f6dbf78"></a>

#### 10.1113 Booster_T2/src/core/telemetry_logger.cpp

- Package and format — · cpp · mode depends on caller. 520 lines.
- Role telemetry logger — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/telemetry_logger.hpp](part_076.md#f-df5a156069d95c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/telemetry_logger.hpp"
    2  
    3  #include <algorithm>
    4  #include <fstream>
    5  #include <limits>
    6  
    7  namespace booster_t2 {
    8  
    9  namespace {
   10  
   11  bool parseSequence(
   12      const std::string& line,
   13      std::uint64_t& value)
   14  {
   15      const std::string key =
   16          "\"sequence\":";
   17  
   18      const auto pos =
   19          line.find(key);
   20  
   21      if (pos == std::string::npos)
   22      {
   23          return false;
   24      }
   25  
   26      std::size_t i =
   27          pos + key.size();
   28  
   29      while (
   30          i < line.size() &&
   31          (
   32              line[i] == ' ' ||
   33              line[i] == '\t'))
   34      {
   35          ++i;
   36      }
   37  
   38      if (
   39          i >= line.size() ||
   40          line[i] < '0' ||
   41          line[i] > '9')
   42      {
   43          return false;
   44      }
   45  
   46      std::uint64_t parsed = 0;
   47  
   48      while (
   49          i < line.size() &&
   50          line[i] >= '0' &&
   51          line[i] <= '9')
   52      {
   53          const unsigned digit =
   54              static_cast<unsigned>(
   55                  line[i] - '0');
   56  
   57          if (
   58              parsed >
   59              (
   60                  std::numeric_limits<
   61                      std::uint64_t>::max() -
   62                  digit) /
   63                  10ULL)
   64          {
   65              return false;
   66          }
   67  
   68          parsed =
   69              parsed * 10ULL +
   70              digit;
   71  
   72          ++i;
   73      }
   74  
   75      value = parsed;
   76  
   77      return true;
   78  }
   79  
   80  }  // namespace
   81  
   82  TelemetryLogger::TelemetryLogger(
   83      TelemetryLoggerConfig config)
   84      : config_(
   85            std::move(config))
   86  {
   87      if (!config_.continue_sequence)
   88      {
   89          return;
   90      }
   91  
   92      const auto rotated =
   93          std::filesystem::path(
   94              config_.path.string() +
   95              ".1");
   96  
   97      const std::uint64_t current_max =
   98          recoverHighestSequence(
   99              config_.path);
  100  
  101      const std::uint64_t rotated_max =
  102          recoverHighestSequence(
  103              rotated);
  104  
  105      const std::uint64_t highest =
  106          std::max(
  107              current_max,
  108              rotated_max);
  109  
  110      if (
  111          highest <
  112          std::numeric_limits<
  113              std::uint64_t>::max())
  114      {
  115          next_sequence_ =
  116              highest + 1ULL;
  117      }
  118  }
  119  
  120  std::uint64_t
  121  TelemetryLogger::recoverHighestSequence(
  122      const std::filesystem::path& path) const
  123  {
  124      std::ifstream input(path);
  125  
  126      if (!input)
  127      {
  128          return 0;
  129      }
  130  
  131      std::uint64_t highest = 0;
  132  
  133      std::string line;
  134  
  135      while (std::getline(input, line))
  136      {
  137          std::uint64_t sequence = 0;
  138  
  139          if (
  140              parseSequence(
  141                  line,
  142                  sequence))
  143          {
  144              highest =
  145                  std::max(
  146                      highest,
  147                      sequence);
  148          }
  149      }
  150  
  151      return highest;
  152  }
  153  
  154  bool
  155  TelemetryLogger::ensureParentDirectory(
  156      std::string& reason) const
  157  {
  158      const auto parent =
  159          config_.path.parent_path();
  160  
  161      if (parent.empty())
  162      {
  163          return true;
  164      }
  165  
  166      std::error_code ec;
  167  
  168      if (
  169          std::filesystem::exists(
  170              parent,
  171              ec))
  172      {
  173          if (ec)
  174          {
  175              reason =
  176                  "Unable to inspect telemetry parent directory";
  177  
  178              return false;
  179          }
  180  
  181          if (
  182              !std::filesystem::is_directory(
  183                  parent,
  184                  ec) ||
  185              ec)
  186          {
  187              reason =
  188                  "Telemetry parent path is not a directory";
  189  
  190              return false;
  191          }
  192  
  193          return true;
  194      }
  195  
  196      if (!config_.create_parent_directories)
  197      {
  198          reason =
  199              "Telemetry parent directory does not exist";
  200  
  201          return false;
  202      }
  203  
  204      std::filesystem::create_directories(
  205          parent,
  206          ec);
  207  
  208      if (ec)
  209      {
  210          reason =
  211              "Unable to create telemetry parent directory";
  212  
  213          return false;
  214      }
  215  
  216      return true;
  217  }
  218  
  219  bool
  220  TelemetryLogger::rotateIfNeeded(
  221      std::uintmax_t incoming_bytes,
  222      bool& rotated,
  223      TelemetryWriteStatus& status,
  224      std::string& reason)
  225  {
  226      rotated = false;
  227  
  228      if (config_.max_file_bytes == 0)
  229      {
  230          return true;
  231      }
  232  
  233      if (
  234          incoming_bytes >
  235          config_.max_file_bytes)
  236      {
  237          status =
  238              TelemetryWriteStatus::
  239                  RECORD_TOO_LARGE;
  240  
  241          reason =
  242              "Telemetry record exceeds configured file-size limit";
  243  
  244          return false;
  245      }
  246  
  247      std::error_code ec;
  248  
  249      if (
  250          !std::filesystem::exists(
  251              config_.path,
  252              ec))
  253      {
  254          if (ec)
  255          {
  256              status =
  257                  TelemetryWriteStatus::
  258                      SIZE_QUERY_ERROR;
  259  
  260              reason =
  261                  "Unable to inspect telemetry file";
  262  
  263              return false;
  264          }
  265  
  266          return true;
  267      }
  268  
  269      const auto current_size =
  270          std::filesystem::file_size(
  271              config_.path,
  272              ec);
  273  
  274      if (ec)
  275      {
  276          status =
  277              TelemetryWriteStatus::
  278                  SIZE_QUERY_ERROR;
  279  
  280          reason =
  281              "Unable to query telemetry file size";
  282  
  283          return false;
  284      }
  285  
  286      if (
  287          current_size == 0 ||
  288          current_size + incoming_bytes <=
  289              config_.max_file_bytes)
  290      {
  291          return true;
  292      }
  293  
  294      const auto rotated_path =
  295          std::filesystem::path(
  296              config_.path.string() +
  297              ".1");
  298  
  299      if (
  300          std::filesystem::exists(
  301              rotated_path,
  302              ec))
  303      {
  304          if (ec)
  305          {
  306              status =
  307                  TelemetryWriteStatus::
  308                      ROTATION_ERROR;
  309  
  310              reason =
  311                  "Unable to inspect rotated telemetry file";
  312  
  313              return false;
  314          }
  315  
  316          std::filesystem::remove(
  317              rotated_path,
  318              ec);
  319  
  320          if (ec)
  321          {
  322              status =
  323                  TelemetryWriteStatus::
  324                      ROTATION_ERROR;
  325  
  326              reason =
  327                  "Unable to remove previous rotated telemetry file";
  328  
  329              return false;
  330          }
  331      }
  332  
  333      std::filesystem::rename(
  334          config_.path,
  335          rotated_path,
  336          ec);
  337  
  338      if (ec)
  339      {
  340          status =
  341              TelemetryWriteStatus::
  342                  ROTATION_ERROR;
  343  
  344          reason =
  345              "Unable to rotate telemetry file";
  346  
  347          return false;
  348      }
  349  
  350      rotated = true;
  351  
  352      return true;
  353  }
  354  
  355  TelemetryWriteResult
  356  TelemetryLogger::write(
  357      const TelemetryRecordInput& input)
  358  {
  359      std::lock_guard<std::mutex>
  360          lock(mutex_);
  361  
  362      TelemetryWriteResult result;
  363  
  364      result.path =
  365          config_.path.string();
  366  
  367      std::string reason;
  368  
  369      const auto validation =
  370          validator_.validate(
  371              input,
  372              reason);
  373  
  374      if (
  375          validation !=
  376          TelemetryWriteStatus::SUCCESS)
  377      {
  378          result.status =
  379              validation;
  380  
  381          result.reason =
  382              reason;
  383  
  384          return result;
  385      }
  386  
  387      if (!ensureParentDirectory(reason))
  388      {
  389          result.status =
  390              TelemetryWriteStatus::
  391                  DIRECTORY_ERROR;
  392  
  393          result.reason =
  394              reason;
  395  
  396          return result;
  397      }
  398  
  399      TelemetryRecord record;
  400  
  401      record.timestamp_ns =
  402          input.timestamp_ns;
  403  
  404      record.sequence =
  405          next_sequence_;
  406  
  407      record.source =
  408          input.source;
  409  
  410      record.payload_json =
  411          input.payload_json;
  412  
  413      const std::string line =
  414          formatter_.recordToJson(
  415              record);
  416  
  417      bool rotated = false;
  418  
  419      TelemetryWriteStatus size_status =
  420          TelemetryWriteStatus::SUCCESS;
  421  
  422      if (
  423          !rotateIfNeeded(
  424              line.size() + 1ULL,
  425              rotated,
  426              size_status,
  427              reason))
  428      {
  429          result.status =
  430              size_status;
  431  
  432          result.rotated =
  433              rotated;
  434  
  435          result.sequence =
  436              record.sequence;
  437  
  438          result.reason =
  439              reason;
  440  
  441          return result;
  442      }
  443  
  444      std::ofstream output(
  445          config_.path,
  446          std::ios::out |
  447          std::ios::app);
  448  
  449      if (!output)
  450      {
  451          result.status =
  452              TelemetryWriteStatus::
  453                  OPEN_ERROR;
  454  
  455          result.rotated =
  456              rotated;
  457  
  458          result.sequence =
  459              record.sequence;
  460  
  461          result.reason =
  462              "Unable to open telemetry file";
  463  
  464          return result;
  465      }
  466  
  467      output
  468          << line
  469          << '\n';
  470  
  471      if (config_.flush_each_write)
  472      {
  473          output.flush();
  474      }
  475  
  476      if (!output)
  477      {
  478          result.status =
  479              TelemetryWriteStatus::
  480                  WRITE_ERROR;
  481  
  482          result.rotated =
  483              rotated;
  484  
  485          result.sequence =
  486              record.sequence;
  487  
  488          result.reason =
  489              "Telemetry write failed";
  490  
  491          return result;
  492      }
  493  
  494      result.status =
  495          TelemetryWriteStatus::SUCCESS;
  496  
  497      result.written = true;
  498      result.rotated = rotated;
  499  
  500      result.sequence =
  501          record.sequence;
  502  
  503      result.reason =
  504          "Telemetry record written";
  505  
  506      ++next_sequence_;
  507  
  508      return result;
  509  }
  510  
  511  std::uint64_t
  512  TelemetryLogger::nextSequence() const
  513  {
  514      std::lock_guard<std::mutex>
  515          lock(mutex_);
  516  
  517      return next_sequence_;
  518  }
  519  
  520  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/telemetry_logger.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_logger.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;algorithm&gt; | Preprocessor directive | Applies #include &lt;algorithm&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;fstream&gt; | Preprocessor directive | Applies #include &lt;fstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | bool parseSequence( | Call, signature or argument list | Uses parseSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | parseSequence |
| 12 | const std::string& line, | Statement / continuation | Contributes const std::string& line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | std::uint64_t& value) | Statement / continuation | Contributes std::uint64_t& value) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | const std::string key = | Statement / continuation | Contributes const std::string key = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | "\\"sequence\\":"; | Statement / continuation | Contributes "\\"sequence\\":"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | const auto pos = | Statement / continuation | Contributes const auto pos = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | line.find(key); | Call, signature or argument list | Uses line.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.find |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | if (pos == std::string::npos) | Branch, loop or handler | Controls the following block with if (pos == std::string::npos). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::size_t i = | Statement / continuation | Contributes std::size_t i = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | pos + key.size(); | Call, signature or argument list | Uses key.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | key.size |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | while ( | Branch, loop or handler | Controls the following block with while (. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | i &lt; line.size() && | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 31 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | line[i] == ' ' \|\| | Statement / continuation | Contributes line[i] == ' ' \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | line[i] == '\\t')) | Statement / continuation | Contributes line[i] == '\\t')) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | ++i; | Statement / continuation | Contributes ++i; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | i &gt;= line.size() \|\| | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 40 | line[i] &lt; '0' \|\| | Statement / continuation | Contributes line[i] &lt; '0' \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | line[i] &gt; '9') | Statement / continuation | Contributes line[i] &gt; '9') to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | std::uint64_t parsed = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t parsed = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | while ( | Branch, loop or handler | Controls the following block with while (. | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | i &lt; line.size() && | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 50 | line[i] &gt;= '0' && | Statement / continuation | Contributes line[i] &gt;= '0' && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | line[i] &lt;= '9') | Statement / continuation | Contributes line[i] &lt;= '9') to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | const unsigned digit = | Statement / continuation | Contributes const unsigned digit = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | static_cast&lt;unsigned&gt;( | Call, signature or argument list | Uses unsigned&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | unsigned&gt; |
| 55 | line[i] - '0'); | Statement / continuation | Contributes line[i] - '0'); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | parsed &gt; | Statement / continuation | Contributes parsed &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | std::numeric_limits&lt; | Statement / continuation | Contributes std::numeric_limits&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | std::uint64_t&gt;::max() - | Call, signature or argument list | Uses std::uint64_t&gt;::max in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::uint64_t&gt;::max |
| 62 | digit) / | Statement / continuation | Contributes digit) / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | 10ULL) | Statement / continuation | Contributes 10ULL) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | parsed = | Statement / continuation | Contributes parsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | parsed * 10ULL + | Statement / continuation | Contributes parsed * 10ULL + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | digit; | Statement / continuation | Contributes digit; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | ++i; | Statement / continuation | Contributes ++i; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | value = parsed; | Assignment / declaration | Sets or initializes state with value = parsed;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | TelemetryLogger::TelemetryLogger( | Call, signature or argument list | Uses TelemetryLogger::TelemetryLogger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryLogger::TelemetryLogger |
| 83 | TelemetryLoggerConfig config) | Statement / continuation | Contributes TelemetryLoggerConfig config) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | : config_( | Call, signature or argument list | Uses config_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config_ |
| 85 | std::move(config)) | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 86 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | if (!config_.continue_sequence) | Branch, loop or handler | Controls the following block with if (!config_.continue_sequence). | Can change which calls and state updates execute. | Enclosing implementation |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | const auto rotated = | Statement / continuation | Contributes const auto rotated = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | std::filesystem::path( | Call, signature or argument list | Uses std::filesystem::path in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::path |
| 94 | config_.path.string() + | Call, signature or argument list | Uses config_.path.string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config_.path.string |
| 95 | ".1"); | Statement / continuation | Contributes ".1"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | const std::uint64_t current_max = | Statement / continuation | Contributes const std::uint64_t current_max = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | recoverHighestSequence( | Call, signature or argument list | Uses recoverHighestSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recoverHighestSequence |
| 99 | config_.path); | Statement / continuation | Contributes config_.path); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | const std::uint64_t rotated_max = | Statement / continuation | Contributes const std::uint64_t rotated_max = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | recoverHighestSequence( | Call, signature or argument list | Uses recoverHighestSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recoverHighestSequence |
| 103 | rotated); | Statement / continuation | Contributes rotated); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | const std::uint64_t highest = | Statement / continuation | Contributes const std::uint64_t highest = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | std::max( | Call, signature or argument list | Uses std::max in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::max |
| 107 | current_max, | Statement / continuation | Contributes current_max, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | rotated_max); | Statement / continuation | Contributes rotated_max); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 111 | highest &lt; | Statement / continuation | Contributes highest &lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | std::numeric_limits&lt; | Statement / continuation | Contributes std::numeric_limits&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | std::uint64_t&gt;::max()) | Call, signature or argument list | Uses std::uint64_t&gt;::max in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::uint64_t&gt;::max |
| 114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | next_sequence_ = | Statement / continuation | Contributes next_sequence_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | highest + 1ULL; | Statement / continuation | Contributes highest + 1ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | std::uint64_t | Statement / continuation | Contributes std::uint64_t to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | TelemetryLogger::recoverHighestSequence( | Call, signature or argument list | Uses TelemetryLogger::recoverHighestSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryLogger::recoverHighestSequence |
| 122 | const std::filesystem::path& path) const | Statement / continuation | Contributes const std::filesystem::path& path) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | std::ifstream input(path); | Call, signature or argument list | Uses input in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | input |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | if (!input) | Branch, loop or handler | Controls the following block with if (!input). | Can change which calls and state updates execute. | Enclosing implementation |
| 127 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | std::uint64_t highest = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t highest = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | std::string line; | Statement / continuation | Contributes std::string line; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | while (std::getline(input, line)) | Branch, loop or handler | Controls the following block with while (std::getline(input, line)). | Can change which calls and state updates execute. | Enclosing implementation |
| 136 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | std::uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 140 | parseSequence( | Call, signature or argument list | Uses parseSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | parseSequence |
| 141 | line, | Statement / continuation | Contributes line, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | sequence)) | Statement / continuation | Contributes sequence)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | highest = | Statement / continuation | Contributes highest = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | std::max( | Call, signature or argument list | Uses std::max in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::max |
| 146 | highest, | Statement / continuation | Contributes highest, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | sequence); | Statement / continuation | Contributes sequence); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | return highest; | Control transfer | Executes return highest; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | TelemetryLogger::ensureParentDirectory( | Call, signature or argument list | Uses TelemetryLogger::ensureParentDirectory in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryLogger::ensureParentDirectory |
| 156 | std::string& reason) const | Statement / continuation | Contributes std::string& reason) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | const auto parent = | Statement / continuation | Contributes const auto parent = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | config_.path.parent_path(); | Call, signature or argument list | Uses config_.path.parent_path in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config_.path.parent_path |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | if (parent.empty()) | Branch, loop or handler | Controls the following block with if (parent.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 162 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 164 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | std::error_code ec; | Statement / continuation | Contributes std::error_code ec; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 169 | std::filesystem::exists( | Call, signature or argument list | Uses std::filesystem::exists in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::exists |
| 170 | parent, | Statement / continuation | Contributes parent, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | ec)) | Statement / continuation | Contributes ec)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | if (ec) | Branch, loop or handler | Controls the following block with if (ec). | Can change which calls and state updates execute. | Enclosing implementation |
| 174 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | "Unable to inspect telemetry parent directory"; | Statement / continuation | Contributes "Unable to inspect telemetry parent directory"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 182 | !std::filesystem::is_directory( | Call, signature or argument list | Uses std::filesystem::is_directory in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::is_directory |
| 183 | parent, | Statement / continuation | Contributes parent, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | ec) \|\| | Statement / continuation | Contributes ec) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | ec) | Statement / continuation | Contributes ec) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | "Telemetry parent path is not a directory"; | Statement / continuation | Contributes "Telemetry parent path is not a directory"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 191 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 194 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | if (!config_.create_parent_directories) | Branch, loop or handler | Controls the following block with if (!config_.create_parent_directories). | Can change which calls and state updates execute. | Enclosing implementation |
| 197 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | "Telemetry parent directory does not exist"; | Statement / continuation | Contributes "Telemetry parent directory does not exist"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 202 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | std::filesystem::create_directories( | Call, signature or argument list | Uses std::filesystem::create_directories in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::create_directories |
| 205 | parent, | Statement / continuation | Contributes parent, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | ec); | Statement / continuation | Contributes ec); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | if (ec) | Branch, loop or handler | Controls the following block with if (ec). | Can change which calls and state updates execute. | Enclosing implementation |
| 209 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | "Unable to create telemetry parent directory"; | Statement / continuation | Contributes "Unable to create telemetry parent directory"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 214 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 217 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | TelemetryLogger::rotateIfNeeded( | Call, signature or argument list | Uses TelemetryLogger::rotateIfNeeded in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryLogger::rotateIfNeeded |
| 221 | std::uintmax_t incoming_bytes, | Statement / continuation | Contributes std::uintmax_t incoming_bytes, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | bool& rotated, | Statement / continuation | Contributes bool& rotated, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | TelemetryWriteStatus& status, | Statement / continuation | Contributes TelemetryWriteStatus& status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | std::string& reason) | Statement / continuation | Contributes std::string& reason) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | rotated = false; | Assignment / declaration | Sets or initializes state with rotated = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | if (config_.max_file_bytes == 0) | Branch, loop or handler | Controls the following block with if (config_.max_file_bytes == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 229 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 231 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 234 | incoming_bytes &gt; | Statement / continuation | Contributes incoming_bytes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | config_.max_file_bytes) | Statement / continuation | Contributes config_.max_file_bytes) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | status = | Statement / continuation | Contributes status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | RECORD_TOO_LARGE; | Statement / continuation | Contributes RECORD_TOO_LARGE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | "Telemetry record exceeds configured file-size limit"; | Statement / continuation | Contributes "Telemetry record exceeds configured file-size limit"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 245 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | std::error_code ec; | Statement / continuation | Contributes std::error_code ec; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 250 | !std::filesystem::exists( | Call, signature or argument list | Uses std::filesystem::exists in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::exists |
| 251 | config_.path, | Statement / continuation | Contributes config_.path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | ec)) | Statement / continuation | Contributes ec)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | if (ec) | Branch, loop or handler | Controls the following block with if (ec). | Can change which calls and state updates execute. | Enclosing implementation |
| 255 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | status = | Statement / continuation | Contributes status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | SIZE_QUERY_ERROR; | Statement / continuation | Contributes SIZE_QUERY_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | "Unable to inspect telemetry file"; | Statement / continuation | Contributes "Unable to inspect telemetry file"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 264 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 267 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | const auto current_size = | Statement / continuation | Contributes const auto current_size = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | std::filesystem::file_size( | Call, signature or argument list | Uses std::filesystem::file_size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::file_size |
| 271 | config_.path, | Statement / continuation | Contributes config_.path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | ec); | Statement / continuation | Contributes ec); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | if (ec) | Branch, loop or handler | Controls the following block with if (ec). | Can change which calls and state updates execute. | Enclosing implementation |
| 275 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | status = | Statement / continuation | Contributes status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | SIZE_QUERY_ERROR; | Statement / continuation | Contributes SIZE_QUERY_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | "Unable to query telemetry file size"; | Statement / continuation | Contributes "Unable to query telemetry file size"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 287 | current_size == 0 \|\| | Statement / continuation | Contributes current_size == 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | current_size + incoming_bytes &lt;= | Statement / continuation | Contributes current_size + incoming_bytes &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | config_.max_file_bytes) | Statement / continuation | Contributes config_.max_file_bytes) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 292 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | const auto rotated_path = | Statement / continuation | Contributes const auto rotated_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | std::filesystem::path( | Call, signature or argument list | Uses std::filesystem::path in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::path |
| 296 | config_.path.string() + | Call, signature or argument list | Uses config_.path.string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config_.path.string |
| 297 | ".1"); | Statement / continuation | Contributes ".1"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 300 | std::filesystem::exists( | Call, signature or argument list | Uses std::filesystem::exists in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::exists |
| 301 | rotated_path, | Statement / continuation | Contributes rotated_path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | ec)) | Statement / continuation | Contributes ec)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 | if (ec) | Branch, loop or handler | Controls the following block with if (ec). | Can change which calls and state updates execute. | Enclosing implementation |
| 305 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 | status = | Statement / continuation | Contributes status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | ROTATION_ERROR; | Statement / continuation | Contributes ROTATION_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | "Unable to inspect rotated telemetry file"; | Statement / continuation | Contributes "Unable to inspect rotated telemetry file"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 314 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | std::filesystem::remove( | Call, signature or argument list | Uses std::filesystem::remove in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::remove |
| 317 | rotated_path, | Statement / continuation | Contributes rotated_path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | ec); | Statement / continuation | Contributes ec); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | if (ec) | Branch, loop or handler | Controls the following block with if (ec). | Can change which calls and state updates execute. | Enclosing implementation |
| 321 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | status = | Statement / continuation | Contributes status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | ROTATION_ERROR; | Statement / continuation | Contributes ROTATION_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | "Unable to remove previous rotated telemetry file"; | Statement / continuation | Contributes "Unable to remove previous rotated telemetry file"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 330 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | std::filesystem::rename( | Call, signature or argument list | Uses std::filesystem::rename in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::rename |
| 334 | config_.path, | Statement / continuation | Contributes config_.path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | rotated_path, | Statement / continuation | Contributes rotated_path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | ec); | Statement / continuation | Contributes ec); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | if (ec) | Branch, loop or handler | Controls the following block with if (ec). | Can change which calls and state updates execute. | Enclosing implementation |
| 339 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | status = | Statement / continuation | Contributes status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | ROTATION_ERROR; | Statement / continuation | Contributes ROTATION_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | "Unable to rotate telemetry file"; | Statement / continuation | Contributes "Unable to rotate telemetry file"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 348 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | rotated = true; | Assignment / declaration | Sets or initializes state with rotated = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 353 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 | TelemetryWriteResult | Statement / continuation | Contributes TelemetryWriteResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 356 | TelemetryLogger::write( | Call, signature or argument list | Uses TelemetryLogger::write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryLogger::write |
| 357 | const TelemetryRecordInput& input) | Statement / continuation | Contributes const TelemetryRecordInput& input) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 359 | std::lock_guard&lt;std::mutex&gt; | Statement / continuation | Contributes std::lock_guard&lt;std::mutex&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 | TelemetryWriteResult result; | Statement / continuation | Contributes TelemetryWriteResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 364 | result.path = | Statement / continuation | Contributes result.path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | config_.path.string(); | Call, signature or argument list | Uses config_.path.string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config_.path.string |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 369 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | validator_.validate( | Call, signature or argument list | Uses validator_.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator_.validate |
| 371 | input, | Statement / continuation | Contributes input, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | reason); | Statement / continuation | Contributes reason); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 375 | validation != | Statement / continuation | Contributes validation != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | TelemetryWriteStatus::SUCCESS) | Statement / continuation | Contributes TelemetryWriteStatus::SUCCESS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 378 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | validation; | Statement / continuation | Contributes validation; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 381 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | reason; | Statement / continuation | Contributes reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 384 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 385 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | if (!ensureParentDirectory(reason)) | Branch, loop or handler | Controls the following block with if (!ensureParentDirectory(reason)). | Can change which calls and state updates execute. | Enclosing implementation |
| 388 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 389 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | DIRECTORY_ERROR; | Statement / continuation | Contributes DIRECTORY_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | reason; | Statement / continuation | Contributes reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 397 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 398 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 399 | TelemetryRecord record; | Statement / continuation | Contributes TelemetryRecord record; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | record.timestamp_ns = | Statement / continuation | Contributes record.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | input.timestamp_ns; | Statement / continuation | Contributes input.timestamp_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | record.sequence = | Statement / continuation | Contributes record.sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | next_sequence_; | Statement / continuation | Contributes next_sequence_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 | record.source = | Statement / continuation | Contributes record.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 408 | input.source; | Statement / continuation | Contributes input.source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | record.payload_json = | Statement / continuation | Contributes record.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | input.payload_json; | Statement / continuation | Contributes input.payload_json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | const std::string line = | Statement / continuation | Contributes const std::string line = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 414 | formatter_.recordToJson( | Call, signature or argument list | Uses formatter_.recordToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter_.recordToJson |
| 415 | record); | Statement / continuation | Contributes record); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | bool rotated = false; | Assignment / declaration | Sets or initializes state with bool rotated = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | TelemetryWriteStatus size_status = | Statement / continuation | Contributes TelemetryWriteStatus size_status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | TelemetryWriteStatus::SUCCESS; | Statement / continuation | Contributes TelemetryWriteStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 423 | !rotateIfNeeded( | Call, signature or argument list | Uses rotateIfNeeded in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rotateIfNeeded |
| 424 | line.size() + 1ULL, | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 425 | rotated, | Statement / continuation | Contributes rotated, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 426 | size_status, | Statement / continuation | Contributes size_status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | reason)) | Statement / continuation | Contributes reason)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 428 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 429 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 430 | size_status; | Statement / continuation | Contributes size_status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 432 | result.rotated = | Statement / continuation | Contributes result.rotated = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 433 | rotated; | Statement / continuation | Contributes rotated; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 434 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 435 | result.sequence = | Statement / continuation | Contributes result.sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 436 | record.sequence; | Statement / continuation | Contributes record.sequence; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | reason; | Statement / continuation | Contributes reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 442 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 443 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 444 | std::ofstream output( | Call, signature or argument list | Uses output in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | output |
| 445 | config_.path, | Statement / continuation | Contributes config_.path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | std::ios::out \| | Statement / continuation | Contributes std::ios::out \| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | std::ios::app); | Statement / continuation | Contributes std::ios::app); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 449 | if (!output) | Branch, loop or handler | Controls the following block with if (!output). | Can change which calls and state updates execute. | Enclosing implementation |
| 450 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 451 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 452 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 453 | OPEN_ERROR; | Statement / continuation | Contributes OPEN_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 454 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 455 | result.rotated = | Statement / continuation | Contributes result.rotated = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 456 | rotated; | Statement / continuation | Contributes rotated; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 457 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 458 | result.sequence = | Statement / continuation | Contributes result.sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | record.sequence; | Statement / continuation | Contributes record.sequence; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 462 | "Unable to open telemetry file"; | Statement / continuation | Contributes "Unable to open telemetry file"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 464 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 465 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 466 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 467 | output | Statement / continuation | Contributes output to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 468 | &lt;&lt; line | JSX or markup | Contributes &lt;&lt; line to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 469 | &lt;&lt; '\\n'; | JSX or markup | Contributes &lt;&lt; '\\n'; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 470 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 471 | if (config_.flush_each_write) | Branch, loop or handler | Controls the following block with if (config_.flush_each_write). | Can change which calls and state updates execute. | Enclosing implementation |
| 472 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 473 | output.flush(); | Call, signature or argument list | Uses output.flush in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | output.flush |
| 474 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 475 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 476 | if (!output) | Branch, loop or handler | Controls the following block with if (!output). | Can change which calls and state updates execute. | Enclosing implementation |
| 477 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 478 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 480 | WRITE_ERROR; | Statement / continuation | Contributes WRITE_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 481 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 482 | result.rotated = | Statement / continuation | Contributes result.rotated = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 483 | rotated; | Statement / continuation | Contributes rotated; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 484 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 485 | result.sequence = | Statement / continuation | Contributes result.sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 486 | record.sequence; | Statement / continuation | Contributes record.sequence; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 487 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 488 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 489 | "Telemetry write failed"; | Statement / continuation | Contributes "Telemetry write failed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 490 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 491 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 492 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 493 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 494 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 495 | TelemetryWriteStatus::SUCCESS; | Statement / continuation | Contributes TelemetryWriteStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 496 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 497 | result.written = true; | Assignment / declaration | Sets or initializes state with result.written = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 498 | result.rotated = rotated; | Assignment / declaration | Sets or initializes state with result.rotated = rotated;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 499 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 500 | result.sequence = | Statement / continuation | Contributes result.sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 501 | record.sequence; | Statement / continuation | Contributes record.sequence; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 502 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 503 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 504 | "Telemetry record written"; | Statement / continuation | Contributes "Telemetry record written"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 505 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 506 | ++next_sequence_; | Statement / continuation | Contributes ++next_sequence_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 507 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 508 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 509 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 510 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 511 | std::uint64_t | Statement / continuation | Contributes std::uint64_t to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 512 | TelemetryLogger::nextSequence() const | Call, signature or argument list | Uses TelemetryLogger::nextSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryLogger::nextSequence |
| 513 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 514 | std::lock_guard&lt;std::mutex&gt; | Statement / continuation | Contributes std::lock_guard&lt;std::mutex&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 515 | lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 516 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 517 | return next_sequence_; | Control transfer | Executes return next_sequence_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 518 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 519 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 520 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9deb0ebd450f22"></a>

#### 10.1114 Booster_T2/src/core/telemetry_record.cpp

- Package and format — · cpp · mode depends on caller. 48 lines.
- Role telemetry record — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/telemetry_record.hpp](part_076.md#f-1b2669498d6e62).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/telemetry_record.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  telemetryWriteStatusToString(
    7      TelemetryWriteStatus status)
    8  {
    9      switch (status)
   10      {
   11          case TelemetryWriteStatus::SUCCESS:
   12              return "SUCCESS";
   13  
   14          case TelemetryWriteStatus::INVALID_TIMESTAMP:
   15              return "INVALID_TIMESTAMP";
   16  
   17          case TelemetryWriteStatus::EMPTY_SOURCE:
   18              return "EMPTY_SOURCE";
   19  
   20          case TelemetryWriteStatus::INVALID_SOURCE:
   21              return "INVALID_SOURCE";
   22  
   23          case TelemetryWriteStatus::INVALID_PAYLOAD:
   24              return "INVALID_PAYLOAD";
   25  
   26          case TelemetryWriteStatus::RECORD_TOO_LARGE:
   27              return "RECORD_TOO_LARGE";
   28  
   29          case TelemetryWriteStatus::DIRECTORY_ERROR:
   30              return "DIRECTORY_ERROR";
   31  
   32          case TelemetryWriteStatus::SIZE_QUERY_ERROR:
   33              return "SIZE_QUERY_ERROR";
   34  
   35          case TelemetryWriteStatus::ROTATION_ERROR:
   36              return "ROTATION_ERROR";
   37  
   38          case TelemetryWriteStatus::OPEN_ERROR:
   39              return "OPEN_ERROR";
   40  
   41          case TelemetryWriteStatus::WRITE_ERROR:
   42              return "WRITE_ERROR";
   43      }
   44  
   45      return "UNKNOWN";
   46  }
   47  
   48  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/telemetry_record.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_record.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | telemetryWriteStatusToString( | Call, signature or argument list | Uses telemetryWriteStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | telemetryWriteStatusToString |
| 7 | TelemetryWriteStatus status) | Statement / continuation | Contributes TelemetryWriteStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case TelemetryWriteStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case TelemetryWriteStatus::INVALID_TIMESTAMP: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::INVALID_TIMESTAMP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "INVALID_TIMESTAMP"; | Control transfer | Executes return "INVALID_TIMESTAMP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | case TelemetryWriteStatus::EMPTY_SOURCE: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::EMPTY_SOURCE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | return "EMPTY_SOURCE"; | Control transfer | Executes return "EMPTY_SOURCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | case TelemetryWriteStatus::INVALID_SOURCE: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::INVALID_SOURCE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | return "INVALID_SOURCE"; | Control transfer | Executes return "INVALID_SOURCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | case TelemetryWriteStatus::INVALID_PAYLOAD: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::INVALID_PAYLOAD:. | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | return "INVALID_PAYLOAD"; | Control transfer | Executes return "INVALID_PAYLOAD"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | case TelemetryWriteStatus::RECORD_TOO_LARGE: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::RECORD_TOO_LARGE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | return "RECORD_TOO_LARGE"; | Control transfer | Executes return "RECORD_TOO_LARGE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | case TelemetryWriteStatus::DIRECTORY_ERROR: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::DIRECTORY_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | return "DIRECTORY_ERROR"; | Control transfer | Executes return "DIRECTORY_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | case TelemetryWriteStatus::SIZE_QUERY_ERROR: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::SIZE_QUERY_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | return "SIZE_QUERY_ERROR"; | Control transfer | Executes return "SIZE_QUERY_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | case TelemetryWriteStatus::ROTATION_ERROR: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::ROTATION_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | return "ROTATION_ERROR"; | Control transfer | Executes return "ROTATION_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | case TelemetryWriteStatus::OPEN_ERROR: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::OPEN_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | return "OPEN_ERROR"; | Control transfer | Executes return "OPEN_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | case TelemetryWriteStatus::WRITE_ERROR: | Branch, loop or handler | Controls the following block with case TelemetryWriteStatus::WRITE_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | return "WRITE_ERROR"; | Control transfer | Executes return "WRITE_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cf11614b57a0bd"></a>

#### 10.1115 Booster_T2/src/core/telemetry_validator.cpp

- Package and format — · cpp · mode depends on caller. 220 lines.
- Role telemetry validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/telemetry_validator.hpp](part_076.md#f-59705d929c9a77).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/telemetry_validator.hpp"
    2  
    3  #include <cctype>
    4  
    5  namespace booster_t2 {
    6  
    7  bool
    8  TelemetryValidator::isValidSource(
    9      const std::string& source)
   10  {
   11      if (
   12          source.empty() ||
   13          source.size() > 128)
   14      {
   15          return false;
   16      }
   17  
   18      for (const char c : source)
   19      {
   20          const unsigned char u =
   21              static_cast<unsigned char>(c);
   22  
   23          if (
   24              std::isalnum(u) ||
   25              c == '_' ||
   26              c == '-' ||
   27              c == '.' ||
   28              c == '/' ||
   29              c == ':')
   30          {
   31              continue;
   32          }
   33  
   34          return false;
   35      }
   36  
   37      return true;
   38  }
   39  
   40  bool
   41  TelemetryValidator::isJsonObject(
   42      const std::string& text)
   43  {
   44      std::size_t begin = 0;
   45  
   46      while (
   47          begin < text.size() &&
   48          std::isspace(
   49              static_cast<unsigned char>(
   50                  text[begin])))
   51      {
   52          ++begin;
   53      }
   54  
   55      if (begin >= text.size())
   56      {
   57          return false;
   58      }
   59  
   60      std::size_t end =
   61          text.size();
   62  
   63      while (
   64          end > begin &&
   65          std::isspace(
   66              static_cast<unsigned char>(
   67                  text[end - 1])))
   68      {
   69          --end;
   70      }
   71  
   72      if (
   73          end <= begin ||
   74          text[begin] != '{' ||
   75          text[end - 1] != '}')
   76      {
   77          return false;
   78      }
   79  
   80      bool in_string = false;
   81      bool escaped = false;
   82  
   83      int object_depth = 0;
   84      int array_depth = 0;
   85  
   86      for (
   87          std::size_t i = begin;
   88          i < end;
   89          ++i)
   90      {
   91          const char c =
   92              text[i];
   93  
   94          if (in_string)
   95          {
   96              if (escaped)
   97              {
   98                  escaped = false;
   99                  continue;
  100              }
  101  
  102              if (c == '\\')
  103              {
  104                  escaped = true;
  105                  continue;
  106              }
  107  
  108              if (c == '"')
  109              {
  110                  in_string = false;
  111              }
  112  
  113              continue;
  114          }
  115  
  116          if (c == '"')
  117          {
  118              in_string = true;
  119              continue;
  120          }
  121  
  122          if (c == '{')
  123          {
  124              ++object_depth;
  125          }
  126          else if (c == '}')
  127          {
  128              --object_depth;
  129  
  130              if (object_depth < 0)
  131              {
  132                  return false;
  133              }
  134  
  135              if (
  136                  object_depth == 0 &&
  137                  i != end - 1)
  138              {
  139                  /*
  140                   * Prevent trailing non-whitespace content after
  141                   * the outer telemetry payload object.
  142                   */
  143                  return false;
  144              }
  145          }
  146          else if (c == '[')
  147          {
  148              ++array_depth;
  149          }
  150          else if (c == ']')
  151          {
  152              --array_depth;
  153  
  154              if (array_depth < 0)
  155              {
  156                  return false;
  157              }
  158          }
  159      }
  160  
  161      return
  162          !in_string &&
  163          !escaped &&
  164          object_depth == 0 &&
  165          array_depth == 0;
  166  }
  167  
  168  TelemetryWriteStatus
  169  TelemetryValidator::validate(
  170      const TelemetryRecordInput& input,
  171      std::string& reason) const
  172  {
  173      if (input.timestamp_ns == 0)
  174      {
  175          reason =
  176              "timestamp_ns must be non-zero";
  177  
  178          return
  179              TelemetryWriteStatus::
  180                  INVALID_TIMESTAMP;
  181      }
  182  
  183      if (input.source.empty())
  184      {
  185          reason =
  186              "Telemetry source is empty";
  187  
  188          return
  189              TelemetryWriteStatus::
  190                  EMPTY_SOURCE;
  191      }
  192  
  193      if (!isValidSource(input.source))
  194      {
  195          reason =
  196              "Telemetry source contains unsupported characters";
  197  
  198          return
  199              TelemetryWriteStatus::
  200                  INVALID_SOURCE;
  201      }
  202  
  203      if (!isJsonObject(input.payload_json))
  204      {
  205          reason =
  206              "Telemetry payload must be one complete JSON object";
  207  
  208          return
  209              TelemetryWriteStatus::
  210                  INVALID_PAYLOAD;
  211      }
  212  
  213      reason =
  214          "Telemetry input valid";
  215  
  216      return
  217          TelemetryWriteStatus::SUCCESS;
  218  }
  219  
  220  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/telemetry_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cctype&gt; | Preprocessor directive | Applies #include &lt;cctype&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | TelemetryValidator::isValidSource( | Call, signature or argument list | Uses TelemetryValidator::isValidSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryValidator::isValidSource |
| 9 | const std::string& source) | Statement / continuation | Contributes const std::string& source) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | source.empty() \|\| | Call, signature or argument list | Uses source.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source.empty |
| 13 | source.size() &gt; 128) | Call, signature or argument list | Uses source.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source.size |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | for (const char c : source) | Branch, loop or handler | Controls the following block with for (const char c : source). | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | const unsigned char u = | Statement / continuation | Contributes const unsigned char u = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | static_cast&lt;unsigned char&gt;(c); | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | std::isalnum(u) \|\| | Call, signature or argument list | Uses std::isalnum in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isalnum |
| 25 | c == '_' \|\| | Statement / continuation | Contributes c == '_' \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | c == '-' \|\| | Statement / continuation | Contributes c == '-' \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | c == '.' \|\| | Statement / continuation | Contributes c == '.' \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | c == '/' \|\| | Statement / continuation | Contributes c == '/' \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | c == ':') | Statement / continuation | Contributes c == ':') to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | TelemetryValidator::isJsonObject( | Call, signature or argument list | Uses TelemetryValidator::isJsonObject in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryValidator::isJsonObject |
| 42 | const std::string& text) | Statement / continuation | Contributes const std::string& text) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | std::size_t begin = 0; | Assignment / declaration | Sets or initializes state with std::size_t begin = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | while ( | Branch, loop or handler | Controls the following block with while (. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | begin &lt; text.size() && | Call, signature or argument list | Uses text.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | text.size |
| 48 | std::isspace( | Call, signature or argument list | Uses std::isspace in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isspace |
| 49 | static_cast&lt;unsigned char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 50 | text[begin]))) | Statement / continuation | Contributes text[begin]))) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | ++begin; | Statement / continuation | Contributes ++begin; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if (begin &gt;= text.size()) | Branch, loop or handler | Controls the following block with if (begin &gt;= text.size()). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | std::size_t end = | Statement / continuation | Contributes std::size_t end = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | text.size(); | Call, signature or argument list | Uses text.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | text.size |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | while ( | Branch, loop or handler | Controls the following block with while (. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | end &gt; begin && | Statement / continuation | Contributes end &gt; begin && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | std::isspace( | Call, signature or argument list | Uses std::isspace in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isspace |
| 66 | static_cast&lt;unsigned char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 67 | text[end - 1]))) | Statement / continuation | Contributes text[end - 1]))) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | --end; | Statement / continuation | Contributes --end; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 73 | end &lt;= begin \|\| | Statement / continuation | Contributes end &lt;= begin \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | text[begin] != '{' \|\| | Statement / continuation | Contributes text[begin] != '{' \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | text[end - 1] != '}') | Statement / continuation | Contributes text[end - 1] != '}') to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | bool in_string = false; | Assignment / declaration | Sets or initializes state with bool in_string = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | bool escaped = false; | Assignment / declaration | Sets or initializes state with bool escaped = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | int object_depth = 0; | Assignment / declaration | Sets or initializes state with int object_depth = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 | int array_depth = 0; | Assignment / declaration | Sets or initializes state with int array_depth = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 87 | std::size_t i = begin; | Assignment / declaration | Sets or initializes state with std::size_t i = begin;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | i &lt; end; | Statement / continuation | Contributes i &lt; end; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | const char c = | Statement / continuation | Contributes const char c = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | text[i]; | Statement / continuation | Contributes text[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | if (in_string) | Branch, loop or handler | Controls the following block with if (in_string). | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | if (escaped) | Branch, loop or handler | Controls the following block with if (escaped). | Can change which calls and state updates execute. | Enclosing implementation |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | escaped = false; | Assignment / declaration | Sets or initializes state with escaped = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | if (c == '\\\\') | Branch, loop or handler | Controls the following block with if (c == '\\\\'). | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | escaped = true; | Assignment / declaration | Sets or initializes state with escaped = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | if (c == '"') | Branch, loop or handler | Controls the following block with if (c == '"'). | Can change which calls and state updates execute. | Enclosing implementation |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | in_string = false; | Assignment / declaration | Sets or initializes state with in_string = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 114 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | if (c == '"') | Branch, loop or handler | Controls the following block with if (c == '"'). | Can change which calls and state updates execute. | Enclosing implementation |
| 117 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | in_string = true; | Assignment / declaration | Sets or initializes state with in_string = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 119 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | if (c == '{') | Branch, loop or handler | Controls the following block with if (c == '{'). | Can change which calls and state updates execute. | Enclosing implementation |
| 123 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | ++object_depth; | Statement / continuation | Contributes ++object_depth; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | else if (c == '}') | Branch, loop or handler | Controls the following block with else if (c == '}'). | Can change which calls and state updates execute. | Enclosing implementation |
| 127 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | --object_depth; | Statement / continuation | Contributes --object_depth; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | if (object_depth &lt; 0) | Branch, loop or handler | Controls the following block with if (object_depth &lt; 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 131 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 136 | object_depth == 0 && | Statement / continuation | Contributes object_depth == 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | i != end - 1) | Statement / continuation | Contributes i != end - 1) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | * Prevent trailing non-whitespace content after | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | * the outer telemetry payload object. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 144 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | else if (c == '[') | Branch, loop or handler | Controls the following block with else if (c == '['). | Can change which calls and state updates execute. | Enclosing implementation |
| 147 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | ++array_depth; | Statement / continuation | Contributes ++array_depth; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | else if (c == ']') | Branch, loop or handler | Controls the following block with else if (c == ']'). | Can change which calls and state updates execute. | Enclosing implementation |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | --array_depth; | Statement / continuation | Contributes --array_depth; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | if (array_depth &lt; 0) | Branch, loop or handler | Controls the following block with if (array_depth &lt; 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 155 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 157 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | !in_string && | Statement / continuation | Contributes !in_string && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | !escaped && | Statement / continuation | Contributes !escaped && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | object_depth == 0 && | Statement / continuation | Contributes object_depth == 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | array_depth == 0; | Statement / continuation | Contributes array_depth == 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | TelemetryWriteStatus | Statement / continuation | Contributes TelemetryWriteStatus to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | TelemetryValidator::validate( | Call, signature or argument list | Uses TelemetryValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryValidator::validate |
| 170 | const TelemetryRecordInput& input, | Statement / continuation | Contributes const TelemetryRecordInput& input, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | std::string& reason) const | Statement / continuation | Contributes std::string& reason) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | if (input.timestamp_ns == 0) | Branch, loop or handler | Controls the following block with if (input.timestamp_ns == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 174 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | "timestamp_ns must be non-zero"; | Statement / continuation | Contributes "timestamp_ns must be non-zero"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | INVALID_TIMESTAMP; | Statement / continuation | Contributes INVALID_TIMESTAMP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | if (input.source.empty()) | Branch, loop or handler | Controls the following block with if (input.source.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 184 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | "Telemetry source is empty"; | Statement / continuation | Contributes "Telemetry source is empty"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | EMPTY_SOURCE; | Statement / continuation | Contributes EMPTY_SOURCE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | if (!isValidSource(input.source)) | Branch, loop or handler | Controls the following block with if (!isValidSource(input.source)). | Can change which calls and state updates execute. | Enclosing implementation |
| 194 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | "Telemetry source contains unsupported characters"; | Statement / continuation | Contributes "Telemetry source contains unsupported characters"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | INVALID_SOURCE; | Statement / continuation | Contributes INVALID_SOURCE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | if (!isJsonObject(input.payload_json)) | Branch, loop or handler | Controls the following block with if (!isJsonObject(input.payload_json)). | Can change which calls and state updates execute. | Enclosing implementation |
| 204 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | "Telemetry payload must be one complete JSON object"; | Statement / continuation | Contributes "Telemetry payload must be one complete JSON object"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | INVALID_PAYLOAD; | Statement / continuation | Contributes INVALID_PAYLOAD; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | "Telemetry input valid"; | Statement / continuation | Contributes "Telemetry input valid"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | TelemetryWriteStatus::SUCCESS; | Statement / continuation | Contributes TelemetryWriteStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-421b142ab9c9e4"></a>

#### 10.1116 Booster_T2/src/core/trained_trajectory.cpp

- Package and format — · cpp · mode depends on caller. 110 lines.
- Role trained trajectory — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/trained_trajectory.hpp](part_076.md#f-0e12aed4a2de30).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/trained_trajectory.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  trainedJointOrderToString(
    7      TrainedJointOrder order)
    8  {
    9      switch (order)
   10      {
   11          case TrainedJointOrder::MUJOCO:
   12              return "MUJOCO";
   13  
   14          case TrainedJointOrder::ISAAC_LAB:
   15              return "ISAAC_LAB";
   16      }
   17  
   18      return "UNKNOWN";
   19  }
   20  
   21  const char*
   22  trainedArtifactValidationStatusToString(
   23      TrainedArtifactValidationStatus status)
   24  {
   25      switch (status)
   26      {
   27          case TrainedArtifactValidationStatus::VALID:
   28              return "VALID";
   29  
   30          case TrainedArtifactValidationStatus::
   31              EMPTY_TRAJECTORY_PATH:
   32              return "EMPTY_TRAJECTORY_PATH";
   33  
   34          case TrainedArtifactValidationStatus::
   35              EMPTY_MODEL_PATH:
   36              return "EMPTY_MODEL_PATH";
   37  
   38          case TrainedArtifactValidationStatus::
   39              EMPTY_PARAMETER_SETS:
   40              return "EMPTY_PARAMETER_SETS";
   41  
   42          case TrainedArtifactValidationStatus::
   43              EMPTY_PARAMETER_VECTOR:
   44              return "EMPTY_PARAMETER_VECTOR";
   45  
   46          case TrainedArtifactValidationStatus::
   47              PARAMETER_VECTOR_SIZE_MISMATCH:
   48              return "PARAMETER_VECTOR_SIZE_MISMATCH";
   49      }
   50  
   51      return "UNKNOWN";
   52  }
   53  
   54  const char*
   55  trainedRuntimeStateToString(
   56      TrainedRuntimeState state)
   57  {
   58      switch (state)
   59      {
   60          case TrainedRuntimeState::IDLE:
   61              return "IDLE";
   62  
   63          case TrainedRuntimeState::RUNNING:
   64              return "RUNNING";
   65  
   66          case TrainedRuntimeState::UNKNOWN:
   67              return "UNKNOWN";
   68      }
   69  
   70      return "UNKNOWN";
   71  }
   72  
   73  const char*
   74  trainedLifecycleStatusToString(
   75      TrainedLifecycleStatus status)
   76  {
   77      switch (status)
   78      {
   79          case TrainedLifecycleStatus::SUCCESS:
   80              return "SUCCESS";
   81  
   82          case TrainedLifecycleStatus::
   83              BLOCKED_ARTIFACT:
   84              return "BLOCKED_ARTIFACT";
   85  
   86          case TrainedLifecycleStatus::
   87              BLOCKED_ACTION_VALIDATION:
   88              return "BLOCKED_ACTION_VALIDATION";
   89  
   90          case TrainedLifecycleStatus::
   91              BACKEND_LOAD_FAILED:
   92              return "BACKEND_LOAD_FAILED";
   93  
   94          case TrainedLifecycleStatus::
   95              BACKEND_ACTIVATE_FAILED:
   96              return "BACKEND_ACTIVATE_FAILED";
   97  
   98          case TrainedLifecycleStatus::
   99              BACKEND_UNLOAD_FAILED:
  100              return "BACKEND_UNLOAD_FAILED";
  101  
  102          case TrainedLifecycleStatus::
  103              BACKEND_STATUS_FAILED:
  104              return "BACKEND_STATUS_FAILED";
  105      }
  106  
  107      return "UNKNOWN";
  108  }
  109  
  110  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/trained_trajectory.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | trainedJointOrderToString( | Call, signature or argument list | Uses trainedJointOrderToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedJointOrderToString |
| 7 | TrainedJointOrder order) | Statement / continuation | Contributes TrainedJointOrder order) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (order) | Branch, loop or handler | Controls the following block with switch (order). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case TrainedJointOrder::MUJOCO: | Branch, loop or handler | Controls the following block with case TrainedJointOrder::MUJOCO:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "MUJOCO"; | Control transfer | Executes return "MUJOCO"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case TrainedJointOrder::ISAAC_LAB: | Branch, loop or handler | Controls the following block with case TrainedJointOrder::ISAAC_LAB:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "ISAAC_LAB"; | Control transfer | Executes return "ISAAC_LAB"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | trainedArtifactValidationStatusToString( | Call, signature or argument list | Uses trainedArtifactValidationStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedArtifactValidationStatusToString |
| 23 | TrainedArtifactValidationStatus status) | Statement / continuation | Contributes TrainedArtifactValidationStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | case TrainedArtifactValidationStatus::VALID: | Branch, loop or handler | Controls the following block with case TrainedArtifactValidationStatus::VALID:. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | return "VALID"; | Control transfer | Executes return "VALID"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | case TrainedArtifactValidationStatus:: | Branch, loop or handler | Controls the following block with case TrainedArtifactValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | EMPTY_TRAJECTORY_PATH: | Statement / continuation | Contributes EMPTY_TRAJECTORY_PATH: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | return "EMPTY_TRAJECTORY_PATH"; | Control transfer | Executes return "EMPTY_TRAJECTORY_PATH"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | case TrainedArtifactValidationStatus:: | Branch, loop or handler | Controls the following block with case TrainedArtifactValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | EMPTY_MODEL_PATH: | Statement / continuation | Contributes EMPTY_MODEL_PATH: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | return "EMPTY_MODEL_PATH"; | Control transfer | Executes return "EMPTY_MODEL_PATH"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | case TrainedArtifactValidationStatus:: | Branch, loop or handler | Controls the following block with case TrainedArtifactValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | EMPTY_PARAMETER_SETS: | Statement / continuation | Contributes EMPTY_PARAMETER_SETS: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | return "EMPTY_PARAMETER_SETS"; | Control transfer | Executes return "EMPTY_PARAMETER_SETS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | case TrainedArtifactValidationStatus:: | Branch, loop or handler | Controls the following block with case TrainedArtifactValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | EMPTY_PARAMETER_VECTOR: | Statement / continuation | Contributes EMPTY_PARAMETER_VECTOR: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | return "EMPTY_PARAMETER_VECTOR"; | Control transfer | Executes return "EMPTY_PARAMETER_VECTOR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | case TrainedArtifactValidationStatus:: | Branch, loop or handler | Controls the following block with case TrainedArtifactValidationStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | PARAMETER_VECTOR_SIZE_MISMATCH: | Statement / continuation | Contributes PARAMETER_VECTOR_SIZE_MISMATCH: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | return "PARAMETER_VECTOR_SIZE_MISMATCH"; | Control transfer | Executes return "PARAMETER_VECTOR_SIZE_MISMATCH"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | trainedRuntimeStateToString( | Call, signature or argument list | Uses trainedRuntimeStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedRuntimeStateToString |
| 56 | TrainedRuntimeState state) | Statement / continuation | Contributes TrainedRuntimeState state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | switch (state) | Branch, loop or handler | Controls the following block with switch (state). | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | case TrainedRuntimeState::IDLE: | Branch, loop or handler | Controls the following block with case TrainedRuntimeState::IDLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | return "IDLE"; | Control transfer | Executes return "IDLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | case TrainedRuntimeState::RUNNING: | Branch, loop or handler | Controls the following block with case TrainedRuntimeState::RUNNING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | return "RUNNING"; | Control transfer | Executes return "RUNNING"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | case TrainedRuntimeState::UNKNOWN: | Branch, loop or handler | Controls the following block with case TrainedRuntimeState::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | trainedLifecycleStatusToString( | Call, signature or argument list | Uses trainedLifecycleStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedLifecycleStatusToString |
| 75 | TrainedLifecycleStatus status) | Statement / continuation | Contributes TrainedLifecycleStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | case TrainedLifecycleStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case TrainedLifecycleStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | case TrainedLifecycleStatus:: | Branch, loop or handler | Controls the following block with case TrainedLifecycleStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | BLOCKED_ARTIFACT: | Statement / continuation | Contributes BLOCKED_ARTIFACT: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | return "BLOCKED_ARTIFACT"; | Control transfer | Executes return "BLOCKED_ARTIFACT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | case TrainedLifecycleStatus:: | Branch, loop or handler | Controls the following block with case TrainedLifecycleStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 87 | BLOCKED_ACTION_VALIDATION: | Statement / continuation | Contributes BLOCKED_ACTION_VALIDATION: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | return "BLOCKED_ACTION_VALIDATION"; | Control transfer | Executes return "BLOCKED_ACTION_VALIDATION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | case TrainedLifecycleStatus:: | Branch, loop or handler | Controls the following block with case TrainedLifecycleStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | BACKEND_LOAD_FAILED: | Statement / continuation | Contributes BACKEND_LOAD_FAILED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | return "BACKEND_LOAD_FAILED"; | Control transfer | Executes return "BACKEND_LOAD_FAILED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | case TrainedLifecycleStatus:: | Branch, loop or handler | Controls the following block with case TrainedLifecycleStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | BACKEND_ACTIVATE_FAILED: | Statement / continuation | Contributes BACKEND_ACTIVATE_FAILED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | return "BACKEND_ACTIVATE_FAILED"; | Control transfer | Executes return "BACKEND_ACTIVATE_FAILED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | case TrainedLifecycleStatus:: | Branch, loop or handler | Controls the following block with case TrainedLifecycleStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | BACKEND_UNLOAD_FAILED: | Statement / continuation | Contributes BACKEND_UNLOAD_FAILED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | return "BACKEND_UNLOAD_FAILED"; | Control transfer | Executes return "BACKEND_UNLOAD_FAILED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | case TrainedLifecycleStatus:: | Branch, loop or handler | Controls the following block with case TrainedLifecycleStatus::. | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | BACKEND_STATUS_FAILED: | Statement / continuation | Contributes BACKEND_STATUS_FAILED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | return "BACKEND_STATUS_FAILED"; | Control transfer | Executes return "BACKEND_STATUS_FAILED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c156b5d6f5afdb"></a>

#### 10.1117 Booster_T2/src/core/trained_trajectory_formatter.cpp

- Package and format — · cpp · mode depends on caller. 127 lines.
- Role trained trajectory formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/trained_trajectory_formatter.hpp](part_076.md#f-63948c141759c3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/trained_trajectory_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string
    8  TrainedTrajectoryFormatter::artifactToJson(
    9      const TrainedTrajectoryArtifact& artifact) const
   10  {
   11      std::ostringstream out;
   12  
   13      out
   14          << "{"
   15          << "\"traj_file_path\":\""
   16          << artifact.trajectory_file_path
   17          << "\","
   18          << "\"model\":{"
   19          << "\"file_path\":\""
   20          << artifact.model_file_path
   21          << "\","
   22          << "\"joint_order\":"
   23          << static_cast<int>(
   24                 artifact.joint_order)
   25          << ","
   26          << "\"params\":[";
   27  
   28      for (
   29          std::size_t i = 0;
   30          i < artifact.params.size();
   31          ++i)
   32      {
   33          if (i != 0)
   34          {
   35              out << ",";
   36          }
   37  
   38          const auto& p =
   39              artifact.params[i];
   40  
   41          out << "{";
   42  
   43          out << "\"action_scale\":[";
   44          for (
   45              std::size_t j = 0;
   46              j < p.action_scale.size();
   47              ++j)
   48          {
   49              if (j != 0)
   50              {
   51                  out << ",";
   52              }
   53  
   54              out << p.action_scale[j];
   55          }
   56          out << "],";
   57  
   58          out << "\"kp\":[";
   59          for (
   60              std::size_t j = 0;
   61              j < p.kp.size();
   62              ++j)
   63          {
   64              if (j != 0)
   65              {
   66                  out << ",";
   67              }
   68  
   69              out << p.kp[j];
   70          }
   71          out << "],";
   72  
   73          out << "\"kd\":[";
   74          for (
   75              std::size_t j = 0;
   76              j < p.kd.size();
   77              ++j)
   78          {
   79              if (j != 0)
   80              {
   81                  out << ",";
   82              }
   83  
   84              out << p.kd[j];
   85          }
   86  
   87          out << "]}";
   88      }
   89  
   90      out
   91          << "]"
   92          << "}"
   93          << "}";
   94  
   95      return out.str();
   96  }
   97  
   98  std::string
   99  TrainedTrajectoryFormatter::resultToJson(
  100      const TrainedLifecycleResult& result) const
  101  {
  102      std::ostringstream out;
  103  
  104      out
  105          << "{"
  106          << "\"status\":\""
  107          << trainedLifecycleStatusToString(
  108                 result.status)
  109          << "\","
  110          << "\"success\":"
  111          << (result.success ? "true" : "false")
  112          << ","
  113          << "\"trajectory_id\":\""
  114          << result.trajectory_id
  115          << "\","
  116          << "\"runtime_state\":\""
  117          << trainedRuntimeStateToString(
  118                 result.runtime_state)
  119          << "\","
  120          << "\"rpc_code\":"
  121          << result.rpc_code
  122          << "}";
  123  
  124      return out.str();
  125  }
  126  
  127  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/trained_trajectory_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | TrainedTrajectoryFormatter::artifactToJson( | Call, signature or argument list | Uses TrainedTrajectoryFormatter::artifactToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TrainedTrajectoryFormatter::artifactToJson |
| 9 | const TrainedTrajectoryArtifact& artifact) const | Statement / continuation | Contributes const TrainedTrajectoryArtifact& artifact) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; "\\"traj_file_path\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"traj_file_path\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; artifact.trajectory_file_path | JSX or markup | Contributes &lt;&lt; artifact.trajectory_file_path to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; "\\"model\\":{" | JSX or markup | Contributes &lt;&lt; "\\"model\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 | &lt;&lt; "\\"file_path\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"file_path\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; artifact.model_file_path | JSX or markup | Contributes &lt;&lt; artifact.model_file_path to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; "\\"joint_order\\":" | JSX or markup | Contributes &lt;&lt; "\\"joint_order\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 24 | artifact.joint_order) | Statement / continuation | Contributes artifact.joint_order) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; "\\"params\\":["; | JSX or markup | Contributes &lt;&lt; "\\"params\\":["; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | std::size_t i = 0; | Assignment / declaration | Sets or initializes state with std::size_t i = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | i &lt; artifact.params.size(); | Call, signature or argument list | Uses artifact.params.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | artifact.params.size |
| 31 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | const auto& p = | Statement / continuation | Contributes const auto& p = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | artifact.params[i]; | Statement / continuation | Contributes artifact.params[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | out &lt;&lt; "{"; | Statement / continuation | Contributes out &lt;&lt; "{"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | out &lt;&lt; "\\"action_scale\\":["; | Statement / continuation | Contributes out &lt;&lt; "\\"action_scale\\":["; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | std::size_t j = 0; | Assignment / declaration | Sets or initializes state with std::size_t j = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | j &lt; p.action_scale.size(); | Call, signature or argument list | Uses p.action_scale.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.action_scale.size |
| 47 | ++j) | Statement / continuation | Contributes ++j) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | if (j != 0) | Branch, loop or handler | Controls the following block with if (j != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | out &lt;&lt; p.action_scale[j]; | Statement / continuation | Contributes out &lt;&lt; p.action_scale[j]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | out &lt;&lt; "],"; | Statement / continuation | Contributes out &lt;&lt; "],"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | out &lt;&lt; "\\"kp\\":["; | Statement / continuation | Contributes out &lt;&lt; "\\"kp\\":["; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | std::size_t j = 0; | Assignment / declaration | Sets or initializes state with std::size_t j = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | j &lt; p.kp.size(); | Call, signature or argument list | Uses p.kp.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.kp.size |
| 62 | ++j) | Statement / continuation | Contributes ++j) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | if (j != 0) | Branch, loop or handler | Controls the following block with if (j != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | out &lt;&lt; p.kp[j]; | Statement / continuation | Contributes out &lt;&lt; p.kp[j]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | out &lt;&lt; "],"; | Statement / continuation | Contributes out &lt;&lt; "],"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | out &lt;&lt; "\\"kd\\":["; | Statement / continuation | Contributes out &lt;&lt; "\\"kd\\":["; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 75 | std::size_t j = 0; | Assignment / declaration | Sets or initializes state with std::size_t j = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | j &lt; p.kd.size(); | Call, signature or argument list | Uses p.kd.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.kd.size |
| 77 | ++j) | Statement / continuation | Contributes ++j) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | if (j != 0) | Branch, loop or handler | Controls the following block with if (j != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | out &lt;&lt; p.kd[j]; | Statement / continuation | Contributes out &lt;&lt; p.kd[j]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | out &lt;&lt; "]}"; | Statement / continuation | Contributes out &lt;&lt; "]}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | &lt;&lt; "]" | JSX or markup | Contributes &lt;&lt; "]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; "}" | JSX or markup | Contributes &lt;&lt; "}" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | TrainedTrajectoryFormatter::resultToJson( | Call, signature or argument list | Uses TrainedTrajectoryFormatter::resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TrainedTrajectoryFormatter::resultToJson |
| 100 | const TrainedLifecycleResult& result) const | Statement / continuation | Contributes const TrainedLifecycleResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; trainedLifecycleStatusToString( | Call, signature or argument list | Uses trainedLifecycleStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedLifecycleStatusToString |
| 108 | result.status) | Statement / continuation | Contributes result.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; "\\"success\\":" | JSX or markup | Contributes &lt;&lt; "\\"success\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; (result.success ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.success ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; "\\"trajectory_id\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"trajectory_id\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; result.trajectory_id | JSX or markup | Contributes &lt;&lt; result.trajectory_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; "\\"runtime_state\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"runtime_state\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; trainedRuntimeStateToString( | Call, signature or argument list | Uses trainedRuntimeStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedRuntimeStateToString |
| 118 | result.runtime_state) | Statement / continuation | Contributes result.runtime_state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; "\\"rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; result.rpc_code | JSX or markup | Contributes &lt;&lt; result.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f261731a0d9d13"></a>

#### 10.1118 Booster_T2/src/core/trained_trajectory_service.cpp

- Package and format — · cpp · mode depends on caller. 277 lines.
- Role trained trajectory service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validation_service.hpp](part_074.md#f-c82f54df7664e7), [Booster_T2/include/booster_t2/trained_trajectory_service.hpp](part_076.md#f-f32a8154722a2a), [Booster_T2/include/booster_t2/trained_trajectory_validator.hpp](part_076.md#f-58997e3fa1a7c3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/trained_trajectory_service.hpp"
    2  
    3  #include "booster_t2/action_validation_service.hpp"
    4  #include "booster_t2/trained_trajectory_validator.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  TrainedLifecycleResult
    9  TrainedTrajectoryService::load(
   10      const TrainedTrajectoryArtifact& artifact,
   11      const ActionValidationRequest& base_request,
   12      TrainedTrajectoryBackend& backend) const
   13  {
   14      TrainedLifecycleResult result;
   15  
   16      TrainedTrajectoryValidator artifact_validator;
   17  
   18      const auto artifact_result =
   19          artifact_validator.validate(artifact);
   20  
   21      if (!artifact_result.valid)
   22      {
   23          result.status =
   24              TrainedLifecycleStatus::
   25                  BLOCKED_ARTIFACT;
   26  
   27          result.reason =
   28              artifact_result.reason;
   29  
   30          return result;
   31      }
   32  
   33      ActionValidationRequest request =
   34          base_request;
   35  
   36      request.action =
   37          ExtendedAction::
   38              LOAD_CUSTOM_TRAINED_TRAJ;
   39  
   40      request.artifact_available = true;
   41  
   42      ActionValidationService validation_service;
   43  
   44      const auto validation =
   45          validation_service.evaluate(request);
   46  
   47      if (!validation.authorized)
   48      {
   49          result.status =
   50              TrainedLifecycleStatus::
   51                  BLOCKED_ACTION_VALIDATION;
   52  
   53          result.reason =
   54              validation.reason;
   55  
   56          return result;
   57      }
   58  
   59      std::string tid;
   60  
   61      const int rc =
   62          backend.load(
   63              artifact,
   64              tid);
   65  
   66      result.rpc_code = rc;
   67  
   68      if (
   69          rc != 0 ||
   70          tid.empty())
   71      {
   72          result.status =
   73              TrainedLifecycleStatus::
   74                  BACKEND_LOAD_FAILED;
   75  
   76          result.reason =
   77              "Backend failed to load trained trajectory";
   78  
   79          return result;
   80      }
   81  
   82      result.success = true;
   83  
   84      result.status =
   85          TrainedLifecycleStatus::SUCCESS;
   86  
   87      result.trajectory_id =
   88          tid;
   89  
   90      result.runtime_state =
   91          TrainedRuntimeState::IDLE;
   92  
   93      result.reason =
   94          "Trained trajectory loaded";
   95  
   96      return result;
   97  }
   98  
   99  TrainedLifecycleResult
  100  TrainedTrajectoryService::activate(
  101      const std::string& trajectory_id,
  102      const ActionValidationRequest& base_request,
  103      TrainedTrajectoryBackend& backend) const
  104  {
  105      TrainedLifecycleResult result;
  106  
  107      ActionValidationRequest request =
  108          base_request;
  109  
  110      request.action =
  111          ExtendedAction::
  112              ACTIVATE_CUSTOM_TRAINED_TRAJ;
  113  
  114      request.trajectory_id_available =
  115          !trajectory_id.empty();
  116  
  117      ActionValidationService validation_service;
  118  
  119      const auto validation =
  120          validation_service.evaluate(request);
  121  
  122      if (!validation.authorized)
  123      {
  124          result.status =
  125              TrainedLifecycleStatus::
  126                  BLOCKED_ACTION_VALIDATION;
  127  
  128          result.reason =
  129              validation.reason;
  130  
  131          return result;
  132      }
  133  
  134      const int rc =
  135          backend.activate(
  136              trajectory_id);
  137  
  138      result.rpc_code = rc;
  139  
  140      if (rc != 0)
  141      {
  142          result.status =
  143              TrainedLifecycleStatus::
  144                  BACKEND_ACTIVATE_FAILED;
  145  
  146          result.reason =
  147              "Backend failed to activate trained trajectory";
  148  
  149          return result;
  150      }
  151  
  152      result.success = true;
  153  
  154      result.status =
  155          TrainedLifecycleStatus::SUCCESS;
  156  
  157      result.trajectory_id =
  158          trajectory_id;
  159  
  160      result.runtime_state =
  161          TrainedRuntimeState::RUNNING;
  162  
  163      result.reason =
  164          "Trained trajectory activated";
  165  
  166      return result;
  167  }
  168  
  169  TrainedLifecycleResult
  170  TrainedTrajectoryService::unload(
  171      const std::string& trajectory_id,
  172      const ActionValidationRequest& base_request,
  173      TrainedTrajectoryBackend& backend) const
  174  {
  175      TrainedLifecycleResult result;
  176  
  177      ActionValidationRequest request =
  178          base_request;
  179  
  180      request.action =
  181          ExtendedAction::
  182              UNLOAD_CUSTOM_TRAINED_TRAJ;
  183  
  184      request.trajectory_id_available =
  185          !trajectory_id.empty();
  186  
  187      ActionValidationService validation_service;
  188  
  189      const auto validation =
  190          validation_service.evaluate(request);
  191  
  192      if (!validation.authorized)
  193      {
  194          result.status =
  195              TrainedLifecycleStatus::
  196                  BLOCKED_ACTION_VALIDATION;
  197  
  198          result.reason =
  199              validation.reason;
  200  
  201          return result;
  202      }
  203  
  204      const int rc =
  205          backend.unload(
  206              trajectory_id);
  207  
  208      result.rpc_code = rc;
  209  
  210      if (rc != 0)
  211      {
  212          result.status =
  213              TrainedLifecycleStatus::
  214                  BACKEND_UNLOAD_FAILED;
  215  
  216          result.reason =
  217              "Backend failed to unload trained trajectory";
  218  
  219          return result;
  220      }
  221  
  222      result.success = true;
  223  
  224      result.status =
  225          TrainedLifecycleStatus::SUCCESS;
  226  
  227      result.runtime_state =
  228          TrainedRuntimeState::IDLE;
  229  
  230      result.reason =
  231          "Trained trajectory unloaded";
  232  
  233      return result;
  234  }
  235  
  236  TrainedLifecycleResult
  237  TrainedTrajectoryService::status(
  238      TrainedTrajectoryBackend& backend) const
  239  {
  240      TrainedLifecycleResult result;
  241  
  242      const auto runtime =
  243          backend.getStatus();
  244  
  245      result.rpc_code =
  246          runtime.rpc_code;
  247  
  248      result.runtime_state =
  249          runtime.state;
  250  
  251      result.trajectory_id =
  252          runtime.trajectory_id;
  253  
  254      if (!runtime.success)
  255      {
  256          result.status =
  257              TrainedLifecycleStatus::
  258                  BACKEND_STATUS_FAILED;
  259  
  260          result.reason =
  261              runtime.reason;
  262  
  263          return result;
  264      }
  265  
  266      result.success = true;
  267  
  268      result.status =
  269          TrainedLifecycleStatus::SUCCESS;
  270  
  271      result.reason =
  272          runtime.reason;
  273  
  274      return result;
  275  }
  276  
  277  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/trained_trajectory_service.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/action_validation_service.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/trained_trajectory_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | TrainedLifecycleResult | Statement / continuation | Contributes TrainedLifecycleResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | TrainedTrajectoryService::load( | Call, signature or argument list | Uses TrainedTrajectoryService::load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TrainedTrajectoryService::load |
| 10 | const TrainedTrajectoryArtifact& artifact, | Statement / continuation | Contributes const TrainedTrajectoryArtifact& artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | const ActionValidationRequest& base_request, | Statement / continuation | Contributes const ActionValidationRequest& base_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | TrainedTrajectoryBackend& backend) const | Statement / continuation | Contributes TrainedTrajectoryBackend& backend) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | TrainedLifecycleResult result; | Statement / continuation | Contributes TrainedLifecycleResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | TrainedTrajectoryValidator artifact_validator; | Statement / continuation | Contributes TrainedTrajectoryValidator artifact_validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | const auto artifact_result = | Statement / continuation | Contributes const auto artifact_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | artifact_validator.validate(artifact); | Call, signature or argument list | Uses artifact_validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | artifact_validator.validate |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | if (!artifact_result.valid) | Branch, loop or handler | Controls the following block with if (!artifact_result.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | BLOCKED_ARTIFACT; | Statement / continuation | Contributes BLOCKED_ARTIFACT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | artifact_result.reason; | Statement / continuation | Contributes artifact_result.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | ActionValidationRequest request = | Statement / continuation | Contributes ActionValidationRequest request = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | base_request; | Statement / continuation | Contributes base_request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | request.action = | Statement / continuation | Contributes request.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | LOAD_CUSTOM_TRAINED_TRAJ; | Statement / continuation | Contributes LOAD_CUSTOM_TRAINED_TRAJ; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | request.artifact_available = true; | Assignment / declaration | Sets or initializes state with request.artifact_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | ActionValidationService validation_service; | Statement / continuation | Contributes ActionValidationService validation_service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | validation_service.evaluate(request); | Call, signature or argument list | Uses validation_service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validation_service.evaluate |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | if (!validation.authorized) | Branch, loop or handler | Controls the following block with if (!validation.authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | BLOCKED_ACTION_VALIDATION; | Statement / continuation | Contributes BLOCKED_ACTION_VALIDATION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | validation.reason; | Statement / continuation | Contributes validation.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | std::string tid; | Statement / continuation | Contributes std::string tid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | const int rc = | Statement / continuation | Contributes const int rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | backend.load( | Call, signature or argument list | Uses backend.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backend.load |
| 63 | artifact, | Statement / continuation | Contributes artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | tid); | Statement / continuation | Contributes tid); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | result.rpc_code = rc; | Assignment / declaration | Sets or initializes state with result.rpc_code = rc;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 69 | rc != 0 \|\| | Statement / continuation | Contributes rc != 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | tid.empty()) | Call, signature or argument list | Uses tid.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tid.empty |
| 71 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | BACKEND_LOAD_FAILED; | Statement / continuation | Contributes BACKEND_LOAD_FAILED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | "Backend failed to load trained trajectory"; | Statement / continuation | Contributes "Backend failed to load trained trajectory"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | result.success = true; | Assignment / declaration | Sets or initializes state with result.success = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | TrainedLifecycleStatus::SUCCESS; | Statement / continuation | Contributes TrainedLifecycleStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | result.trajectory_id = | Statement / continuation | Contributes result.trajectory_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | tid; | Statement / continuation | Contributes tid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | result.runtime_state = | Statement / continuation | Contributes result.runtime_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | TrainedRuntimeState::IDLE; | Statement / continuation | Contributes TrainedRuntimeState::IDLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | "Trained trajectory loaded"; | Statement / continuation | Contributes "Trained trajectory loaded"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | TrainedLifecycleResult | Statement / continuation | Contributes TrainedLifecycleResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | TrainedTrajectoryService::activate( | Call, signature or argument list | Uses TrainedTrajectoryService::activate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TrainedTrajectoryService::activate |
| 101 | const std::string& trajectory_id, | Statement / continuation | Contributes const std::string& trajectory_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | const ActionValidationRequest& base_request, | Statement / continuation | Contributes const ActionValidationRequest& base_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | TrainedTrajectoryBackend& backend) const | Statement / continuation | Contributes TrainedTrajectoryBackend& backend) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | TrainedLifecycleResult result; | Statement / continuation | Contributes TrainedLifecycleResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | ActionValidationRequest request = | Statement / continuation | Contributes ActionValidationRequest request = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | base_request; | Statement / continuation | Contributes base_request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | request.action = | Statement / continuation | Contributes request.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | ACTIVATE_CUSTOM_TRAINED_TRAJ; | Statement / continuation | Contributes ACTIVATE_CUSTOM_TRAINED_TRAJ; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | request.trajectory_id_available = | Statement / continuation | Contributes request.trajectory_id_available = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | !trajectory_id.empty(); | Call, signature or argument list | Uses trajectory_id.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trajectory_id.empty |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | ActionValidationService validation_service; | Statement / continuation | Contributes ActionValidationService validation_service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | validation_service.evaluate(request); | Call, signature or argument list | Uses validation_service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validation_service.evaluate |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | if (!validation.authorized) | Branch, loop or handler | Controls the following block with if (!validation.authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 123 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | BLOCKED_ACTION_VALIDATION; | Statement / continuation | Contributes BLOCKED_ACTION_VALIDATION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | validation.reason; | Statement / continuation | Contributes validation.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | const int rc = | Statement / continuation | Contributes const int rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | backend.activate( | Call, signature or argument list | Uses backend.activate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backend.activate |
| 136 | trajectory_id); | Statement / continuation | Contributes trajectory_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | result.rpc_code = rc; | Assignment / declaration | Sets or initializes state with result.rpc_code = rc;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | if (rc != 0) | Branch, loop or handler | Controls the following block with if (rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 141 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | BACKEND_ACTIVATE_FAILED; | Statement / continuation | Contributes BACKEND_ACTIVATE_FAILED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | "Backend failed to activate trained trajectory"; | Statement / continuation | Contributes "Backend failed to activate trained trajectory"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 150 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | result.success = true; | Assignment / declaration | Sets or initializes state with result.success = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | TrainedLifecycleStatus::SUCCESS; | Statement / continuation | Contributes TrainedLifecycleStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | result.trajectory_id = | Statement / continuation | Contributes result.trajectory_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | trajectory_id; | Statement / continuation | Contributes trajectory_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | result.runtime_state = | Statement / continuation | Contributes result.runtime_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | TrainedRuntimeState::RUNNING; | Statement / continuation | Contributes TrainedRuntimeState::RUNNING; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | "Trained trajectory activated"; | Statement / continuation | Contributes "Trained trajectory activated"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 167 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | TrainedLifecycleResult | Statement / continuation | Contributes TrainedLifecycleResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | TrainedTrajectoryService::unload( | Call, signature or argument list | Uses TrainedTrajectoryService::unload in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TrainedTrajectoryService::unload |
| 171 | const std::string& trajectory_id, | Statement / continuation | Contributes const std::string& trajectory_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | const ActionValidationRequest& base_request, | Statement / continuation | Contributes const ActionValidationRequest& base_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | TrainedTrajectoryBackend& backend) const | Statement / continuation | Contributes TrainedTrajectoryBackend& backend) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | TrainedLifecycleResult result; | Statement / continuation | Contributes TrainedLifecycleResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | ActionValidationRequest request = | Statement / continuation | Contributes ActionValidationRequest request = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | base_request; | Statement / continuation | Contributes base_request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | request.action = | Statement / continuation | Contributes request.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | UNLOAD_CUSTOM_TRAINED_TRAJ; | Statement / continuation | Contributes UNLOAD_CUSTOM_TRAINED_TRAJ; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | request.trajectory_id_available = | Statement / continuation | Contributes request.trajectory_id_available = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | !trajectory_id.empty(); | Call, signature or argument list | Uses trajectory_id.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trajectory_id.empty |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | ActionValidationService validation_service; | Statement / continuation | Contributes ActionValidationService validation_service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | validation_service.evaluate(request); | Call, signature or argument list | Uses validation_service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validation_service.evaluate |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | if (!validation.authorized) | Branch, loop or handler | Controls the following block with if (!validation.authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 193 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | BLOCKED_ACTION_VALIDATION; | Statement / continuation | Contributes BLOCKED_ACTION_VALIDATION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | validation.reason; | Statement / continuation | Contributes validation.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 202 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | const int rc = | Statement / continuation | Contributes const int rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | backend.unload( | Call, signature or argument list | Uses backend.unload in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backend.unload |
| 206 | trajectory_id); | Statement / continuation | Contributes trajectory_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | result.rpc_code = rc; | Assignment / declaration | Sets or initializes state with result.rpc_code = rc;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | if (rc != 0) | Branch, loop or handler | Controls the following block with if (rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 211 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | BACKEND_UNLOAD_FAILED; | Statement / continuation | Contributes BACKEND_UNLOAD_FAILED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | "Backend failed to unload trained trajectory"; | Statement / continuation | Contributes "Backend failed to unload trained trajectory"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 220 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | result.success = true; | Assignment / declaration | Sets or initializes state with result.success = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | TrainedLifecycleStatus::SUCCESS; | Statement / continuation | Contributes TrainedLifecycleStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | result.runtime_state = | Statement / continuation | Contributes result.runtime_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | TrainedRuntimeState::IDLE; | Statement / continuation | Contributes TrainedRuntimeState::IDLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | "Trained trajectory unloaded"; | Statement / continuation | Contributes "Trained trajectory unloaded"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 234 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | TrainedLifecycleResult | Statement / continuation | Contributes TrainedLifecycleResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | TrainedTrajectoryService::status( | Call, signature or argument list | Uses TrainedTrajectoryService::status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TrainedTrajectoryService::status |
| 238 | TrainedTrajectoryBackend& backend) const | Statement / continuation | Contributes TrainedTrajectoryBackend& backend) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | TrainedLifecycleResult result; | Statement / continuation | Contributes TrainedLifecycleResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | const auto runtime = | Statement / continuation | Contributes const auto runtime = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | backend.getStatus(); | Call, signature or argument list | Uses backend.getStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backend.getStatus |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | result.rpc_code = | Statement / continuation | Contributes result.rpc_code = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | runtime.rpc_code; | Statement / continuation | Contributes runtime.rpc_code; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | result.runtime_state = | Statement / continuation | Contributes result.runtime_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | runtime.state; | Statement / continuation | Contributes runtime.state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | result.trajectory_id = | Statement / continuation | Contributes result.trajectory_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | runtime.trajectory_id; | Statement / continuation | Contributes runtime.trajectory_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | if (!runtime.success) | Branch, loop or handler | Controls the following block with if (!runtime.success). | Can change which calls and state updates execute. | Enclosing implementation |
| 255 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | BACKEND_STATUS_FAILED; | Statement / continuation | Contributes BACKEND_STATUS_FAILED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | runtime.reason; | Statement / continuation | Contributes runtime.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 264 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | result.success = true; | Assignment / declaration | Sets or initializes state with result.success = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | TrainedLifecycleStatus::SUCCESS; | Statement / continuation | Contributes TrainedLifecycleStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | runtime.reason; | Statement / continuation | Contributes runtime.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 275 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c091e9e181454a"></a>

#### 10.1119 Booster_T2/src/core/trained_trajectory_validator.cpp

- Package and format — · cpp · mode depends on caller. 119 lines.
- Role trained trajectory validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/trained_trajectory_validator.hpp](part_076.md#f-58997e3fa1a7c3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/trained_trajectory_validator.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  TrainedArtifactValidationResult
    6  TrainedTrajectoryValidator::validate(
    7      const TrainedTrajectoryArtifact& artifact) const
    8  {
    9      TrainedArtifactValidationResult result;
   10  
   11      if (artifact.trajectory_file_path.empty())
   12      {
   13          result.valid = false;
   14  
   15          result.status =
   16              TrainedArtifactValidationStatus::
   17                  EMPTY_TRAJECTORY_PATH;
   18  
   19          result.reason =
   20              "Trajectory file path is empty";
   21  
   22          return result;
   23      }
   24  
   25      if (artifact.model_file_path.empty())
   26      {
   27          result.valid = false;
   28  
   29          result.status =
   30              TrainedArtifactValidationStatus::
   31                  EMPTY_MODEL_PATH;
   32  
   33          result.reason =
   34              "Model file path is empty";
   35  
   36          return result;
   37      }
   38  
   39      if (artifact.params.empty())
   40      {
   41          result.valid = false;
   42  
   43          result.status =
   44              TrainedArtifactValidationStatus::
   45                  EMPTY_PARAMETER_SETS;
   46  
   47          result.reason =
   48              "At least one model parameter set is required";
   49  
   50          return result;
   51      }
   52  
   53      for (
   54          std::size_t i = 0;
   55          i < artifact.params.size();
   56          ++i)
   57      {
   58          const auto& p =
   59              artifact.params[i];
   60  
   61          if (
   62              p.action_scale.empty() ||
   63              p.kp.empty() ||
   64              p.kd.empty())
   65          {
   66              result.valid = false;
   67  
   68              result.status =
   69                  TrainedArtifactValidationStatus::
   70                      EMPTY_PARAMETER_VECTOR;
   71  
   72              result.reason =
   73                  "Parameter vectors must not be empty";
   74  
   75              return result;
   76          }
   77  
   78          /*
   79           * APPLICATION CONSISTENCY POLICY:
   80           *
   81           * The SDK describes all three arrays as per-joint
   82           * vectors ordered by joint_order_. It does not publish
   83           * a required T2 vector length.
   84           *
   85           * We therefore require the three arrays inside one
   86           * parameter set to agree with each other, but we do
   87           * NOT require 29 elements.
   88           */
   89          if (
   90              p.action_scale.size() !=
   91                  p.kp.size() ||
   92              p.action_scale.size() !=
   93                  p.kd.size())
   94          {
   95              result.valid = false;
   96  
   97              result.status =
   98                  TrainedArtifactValidationStatus::
   99                      PARAMETER_VECTOR_SIZE_MISMATCH;
  100  
  101              result.reason =
  102                  "action_scale/kp/kd lengths differ";
  103  
  104              return result;
  105          }
  106      }
  107  
  108      result.valid = true;
  109  
  110      result.status =
  111          TrainedArtifactValidationStatus::VALID;
  112  
  113      result.reason =
  114          "Artifact metadata passed application validation";
  115  
  116      return result;
  117  }
  118  
  119  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/trained_trajectory_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | TrainedArtifactValidationResult | Statement / continuation | Contributes TrainedArtifactValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | TrainedTrajectoryValidator::validate( | Call, signature or argument list | Uses TrainedTrajectoryValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TrainedTrajectoryValidator::validate |
| 7 | const TrainedTrajectoryArtifact& artifact) const | Statement / continuation | Contributes const TrainedTrajectoryArtifact& artifact) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | TrainedArtifactValidationResult result; | Statement / continuation | Contributes TrainedArtifactValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | if (artifact.trajectory_file_path.empty()) | Branch, loop or handler | Controls the following block with if (artifact.trajectory_file_path.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | result.valid = false; | Assignment / declaration | Sets or initializes state with result.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | TrainedArtifactValidationStatus:: | Statement / continuation | Contributes TrainedArtifactValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | EMPTY_TRAJECTORY_PATH; | Statement / continuation | Contributes EMPTY_TRAJECTORY_PATH; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | "Trajectory file path is empty"; | Statement / continuation | Contributes "Trajectory file path is empty"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | if (artifact.model_file_path.empty()) | Branch, loop or handler | Controls the following block with if (artifact.model_file_path.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | result.valid = false; | Assignment / declaration | Sets or initializes state with result.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | TrainedArtifactValidationStatus:: | Statement / continuation | Contributes TrainedArtifactValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | EMPTY_MODEL_PATH; | Statement / continuation | Contributes EMPTY_MODEL_PATH; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | "Model file path is empty"; | Statement / continuation | Contributes "Model file path is empty"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | if (artifact.params.empty()) | Branch, loop or handler | Controls the following block with if (artifact.params.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | result.valid = false; | Assignment / declaration | Sets or initializes state with result.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | TrainedArtifactValidationStatus:: | Statement / continuation | Contributes TrainedArtifactValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | EMPTY_PARAMETER_SETS; | Statement / continuation | Contributes EMPTY_PARAMETER_SETS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "At least one model parameter set is required"; | Statement / continuation | Contributes "At least one model parameter set is required"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | std::size_t i = 0; | Assignment / declaration | Sets or initializes state with std::size_t i = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | i &lt; artifact.params.size(); | Call, signature or argument list | Uses artifact.params.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | artifact.params.size |
| 56 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | const auto& p = | Statement / continuation | Contributes const auto& p = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | artifact.params[i]; | Statement / continuation | Contributes artifact.params[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | p.action_scale.empty() \|\| | Call, signature or argument list | Uses p.action_scale.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.action_scale.empty |
| 63 | p.kp.empty() \|\| | Call, signature or argument list | Uses p.kp.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.kp.empty |
| 64 | p.kd.empty()) | Call, signature or argument list | Uses p.kd.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.kd.empty |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | result.valid = false; | Assignment / declaration | Sets or initializes state with result.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | TrainedArtifactValidationStatus:: | Statement / continuation | Contributes TrainedArtifactValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | EMPTY_PARAMETER_VECTOR; | Statement / continuation | Contributes EMPTY_PARAMETER_VECTOR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | "Parameter vectors must not be empty"; | Statement / continuation | Contributes "Parameter vectors must not be empty"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | * APPLICATION CONSISTENCY POLICY: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | * The SDK describes all three arrays as per-joint | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * vectors ordered by joint_order_. It does not publish | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * a required T2 vector length. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | * We therefore require the three arrays inside one | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | * parameter set to agree with each other, but we do | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | * NOT require 29 elements. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 90 | p.action_scale.size() != | Call, signature or argument list | Uses p.action_scale.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.action_scale.size |
| 91 | p.kp.size() \|\| | Call, signature or argument list | Uses p.kp.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.kp.size |
| 92 | p.action_scale.size() != | Call, signature or argument list | Uses p.action_scale.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.action_scale.size |
| 93 | p.kd.size()) | Call, signature or argument list | Uses p.kd.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | p.kd.size |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | result.valid = false; | Assignment / declaration | Sets or initializes state with result.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | TrainedArtifactValidationStatus:: | Statement / continuation | Contributes TrainedArtifactValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | PARAMETER_VECTOR_SIZE_MISMATCH; | Statement / continuation | Contributes PARAMETER_VECTOR_SIZE_MISMATCH; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | "action_scale/kp/kd lengths differ"; | Statement / continuation | Contributes "action_scale/kp/kd lengths differ"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | result.valid = true; | Assignment / declaration | Sets or initializes state with result.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | TrainedArtifactValidationStatus::VALID; | Statement / continuation | Contributes TrainedArtifactValidationStatus::VALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | "Artifact metadata passed application validation"; | Statement / continuation | Contributes "Artifact metadata passed application validation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-980318b6caa6b6"></a>

#### 10.1120 Booster_T2/src/core/turning_motion.cpp

- Package and format — · cpp · mode depends on caller. 53 lines.
- Role turning motion — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/turning_motion.hpp](part_076.md#f-110e960b625a08).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/turning_motion.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* turningDirectionToString(
    6      TurningDirection direction)
    7  {
    8      switch (direction)
    9      {
   10          case TurningDirection::STOP:
   11              return "STOP";
   12  
   13          case TurningDirection::LEFT:
   14              return "LEFT";
   15  
   16          case TurningDirection::RIGHT:
   17              return "RIGHT";
   18      }
   19  
   20      return "UNKNOWN";
   21  }
   22  
   23  const char* turningMotionStatusToString(
   24      TurningMotionStatus status)
   25  {
   26      switch (status)
   27      {
   28          case TurningMotionStatus::UNKNOWN:
   29              return "UNKNOWN";
   30  
   31          case TurningMotionStatus::BLOCKED:
   32              return "BLOCKED";
   33  
   34          case TurningMotionStatus::SUCCESS:
   35              return "SUCCESS";
   36  
   37          case TurningMotionStatus::INVALID_REQUEST:
   38              return "INVALID_REQUEST";
   39  
   40          case TurningMotionStatus::SERVICE_UNAVAILABLE:
   41              return "SERVICE_UNAVAILABLE";
   42  
   43          case TurningMotionStatus::RPC_ERROR:
   44              return "RPC_ERROR";
   45  
   46          case TurningMotionStatus::HARDWARE_UNAVAILABLE:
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
| 1 | #include "booster_t2/turning_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* turningDirectionToString( | Call, signature or argument list | Uses turningDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | turningDirectionToString |
| 6 | TurningDirection direction) | Statement / continuation | Contributes TurningDirection direction) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (direction) | Branch, loop or handler | Controls the following block with switch (direction). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case TurningDirection::STOP: | Branch, loop or handler | Controls the following block with case TurningDirection::STOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "STOP"; | Control transfer | Executes return "STOP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case TurningDirection::LEFT: | Branch, loop or handler | Controls the following block with case TurningDirection::LEFT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "LEFT"; | Control transfer | Executes return "LEFT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case TurningDirection::RIGHT: | Branch, loop or handler | Controls the following block with case TurningDirection::RIGHT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "RIGHT"; | Control transfer | Executes return "RIGHT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const char* turningMotionStatusToString( | Call, signature or argument list | Uses turningMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | turningMotionStatusToString |
| 24 | TurningMotionStatus status) | Statement / continuation | Contributes TurningMotionStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | case TurningMotionStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case TurningMotionStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | case TurningMotionStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case TurningMotionStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | case TurningMotionStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case TurningMotionStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case TurningMotionStatus::INVALID_REQUEST: | Branch, loop or handler | Controls the following block with case TurningMotionStatus::INVALID_REQUEST:. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | return "INVALID_REQUEST"; | Control transfer | Executes return "INVALID_REQUEST"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | case TurningMotionStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case TurningMotionStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | case TurningMotionStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case TurningMotionStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | case TurningMotionStatus::HARDWARE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case TurningMotionStatus::HARDWARE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | return "HARDWARE_UNAVAILABLE"; | Control transfer | Executes return "HARDWARE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

