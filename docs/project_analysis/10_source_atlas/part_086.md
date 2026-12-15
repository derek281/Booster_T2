# Source atlas · Part 86

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_085.md) · [Next part](part_087.md)

<a id="f-c854ccc69fae43"></a>

#### 10.1192 Booster_T2/tools/booster_profile.cpp

- Package and format — · cpp · mode depends on caller. 94 lines.
- Role booster profile — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
    6  int main(int argc, char** argv)
    7  {
    8      if (argc < 2)
    9      {
   10          std::cerr
   11              << "Usage: "
   12              << argv[0]
   13              << " <mock|real-readonly|real-command>"
   14              << std::endl;
   15  
   16          return 1;
   17      }
   18  
   19      const auto profile =
   20          booster_t2::profileFromString(
   21              argv[1]);
   22  
   23      if (
   24          profile ==
   25          booster_t2::StartupProfile::UNKNOWN)
   26      {
   27          std::cerr
   28              << "Unknown profile: "
   29              << argv[1]
   30              << std::endl;
   31  
   32          return 1;
   33      }
   34  
   35      booster_t2::ConfigLoader loader;
   36  
   37      booster_t2::ProfileConfig config;
   38  
   39      std::string error;
   40  
   41      if (!loader.load(
   42              "../config/booster_profiles.conf",
   43              profile,
   44              config,
   45              error))
   46      {
   47          std::cerr
   48              << error
   49              << std::endl;
   50  
   51          return 1;
   52      }
   53  
   54      std::cout
   55          << "profile="
   56          << booster_t2::toString(config.profile)
   57          << std::endl;
   58  
   59      std::cout
   60          << "domain_id="
   61          << config.robot.domain_id
   62          << std::endl;
   63  
   64      std::cout
   65          << "network_interface="
   66          << config.robot.network_interface
   67          << std::endl;
   68  
   69      std::cout
   70          << "robot_name="
   71          << config.robot.robot_name
   72          << std::endl;
   73  
   74      std::cout
   75          << "enable_hardware="
   76          << config.robot.enable_hardware
   77          << std::endl;
   78  
   79      std::cout
   80          << "enable_commands="
   81          << config.robot.enable_commands
   82          << std::endl;
   83  
   84      if (
   85          profile ==
   86          booster_t2::StartupProfile::REAL_COMMAND)
   87      {
   88          std::cout
   89              << "status=PENDING_REAL_ROBOT_VALIDATION"
   90              << std::endl;
   91      }
   92  
   93      return 0;
   94  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/config_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/config_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 12 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 13 | &lt;&lt; " &lt;mock\|real-readonly\|real-command&gt;" | JSX or markup | Contributes &lt;&lt; " &lt;mock\|real-readonly\|real-command&gt;" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 14 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const auto profile = | Statement / continuation | Contributes const auto profile = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | booster_t2::profileFromString( | Call, signature or argument list | Uses booster_t2::profileFromString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::profileFromString |
| 21 | argv[1]); | Statement / continuation | Contributes argv[1]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | booster_t2::StartupProfile::UNKNOWN) | Statement / continuation | Contributes booster_t2::StartupProfile::UNKNOWN) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | &lt;&lt; "Unknown profile: " | JSX or markup | Contributes &lt;&lt; "Unknown profile: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; argv[1] | JSX or markup | Contributes &lt;&lt; argv[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | booster_t2::ConfigLoader loader; | Statement / continuation | Contributes booster_t2::ConfigLoader loader; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | booster_t2::ProfileConfig config; | Statement / continuation | Contributes booster_t2::ProfileConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | std::string error; | Statement / continuation | Contributes std::string error; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if (!loader.load( | Branch, loop or handler | Controls the following block with if (!loader.load(. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | "../config/booster_profiles.conf", | Statement / continuation | Contributes "../config/booster_profiles.conf", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | profile, | Statement / continuation | Contributes profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | config, | Statement / continuation | Contributes config, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | error)) | Statement / continuation | Contributes error)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | &lt;&lt; error | JSX or markup | Contributes &lt;&lt; error to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;&lt; "profile=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "profile=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | &lt;&lt; booster_t2::toString(config.profile) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 57 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | &lt;&lt; config.robot.domain_id | JSX or markup | Contributes &lt;&lt; config.robot.domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; "network_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "network_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | &lt;&lt; config.robot.network_interface | JSX or markup | Contributes &lt;&lt; config.robot.network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | &lt;&lt; "robot_name=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_name=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | &lt;&lt; config.robot.robot_name | JSX or markup | Contributes &lt;&lt; config.robot.robot_name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | &lt;&lt; "enable_hardware=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "enable_hardware=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | &lt;&lt; config.robot.enable_hardware | JSX or markup | Contributes &lt;&lt; config.robot.enable_hardware to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; "enable_commands=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "enable_commands=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | &lt;&lt; config.robot.enable_commands | JSX or markup | Contributes &lt;&lt; config.robot.enable_commands to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | booster_t2::StartupProfile::REAL_COMMAND) | Statement / continuation | Contributes booster_t2::StartupProfile::REAL_COMMAND) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | &lt;&lt; "status=PENDING_REAL_ROBOT_VALIDATION" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=PENDING_REAL_ROBOT_VALIDATION". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-60af709f331021"></a>

#### 10.1193 Booster_T2/tools/booster_real_action_sequence_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 97 lines.
- Role booster real action sequence probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/b1/b1_loco_client.hpp>
    5  #include <booster/robot/channel/channel_factory.hpp>
    6  
    7  int main(int argc, char** argv)
    8  {
    9      if (argc < 2)
   10      {
   11          std::cout
   12              << "Usage: "
   13              << argv[0]
   14              << " <iface> [domain_id]"
   15              << std::endl;
   16  
   17          return 1;
   18      }
   19  
   20      const std::string interface =
   21          argv[1];
   22  
   23      const int domain_id =
   24          argc >= 3
   25              ? std::stoi(argv[2])
   26              : 0;
   27  
   28      std::cout
   29          << "============================================================\n"
   30          << " BOOSTER T2 SECTION 26 REAL PROBE\n"
   31          << " STATUS ONLY — NO SEQUENCE EXECUTION\n"
   32          << "============================================================\n"
   33          << "interface=" << interface << "\n"
   34          << "domain_id=" << domain_id << "\n"
   35          << "commands_sent=0\n"
   36          << "WaveHand_called=false\n"
   37          << "Handshake_called=false\n"
   38          << "HandOnChestGreeting_called=false\n"
   39          << "WholeBodyDance_called=false\n"
   40          << "LieDown_called=false\n"
   41          << "GetUp_called=false\n"
   42          << "============================================================"
   43          << std::endl;
   44  
   45      booster::robot::ChannelFactory::Instance()->Init(
   46          domain_id,
   47          interface);
   48  
   49      booster::robot::b1::B1LocoClient client;
   50  
   51      client.Init();
   52  
   53      if (!client.WaitForService(3000))
   54      {
   55          std::cout
   56              << "[REAL TEST NOT READY] "
   57              << "B1LocoClient service unavailable"
   58              << std::endl;
   59  
   60          return 2;
   61      }
   62  
   63      std::cout
   64          << "[PASS] B1LocoClient service available"
   65          << std::endl;
   66  
   67      booster::robot::b1::
   68          GetModeResponse mode_response;
   69  
   70      const int32_t mode_rc =
   71          client.GetMode(
   72              mode_response);
   73  
   74      std::cout
   75          << "GetMode rc="
   76          << mode_rc
   77          << std::endl;
   78  
   79      std::cout
   80          << "commands_sent=0"
   81          << std::endl;
   82  
   83      if (mode_rc != 0)
   84      {
   85          std::cout
   86              << "[REVIEW] GetMode failed"
   87              << std::endl;
   88  
   89          return 3;
   90      }
   91  
   92      std::cout
   93          << "[PASS] status-only sequence readiness probe"
   94          << std::endl;
   95  
   96      return 0;
   97  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 13 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 14 | &lt;&lt; " &lt;iface&gt; [domain_id]" | JSX or markup | Contributes &lt;&lt; " &lt;iface&gt; [domain_id]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 26 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; " BOOSTER T2 SECTION 26 REAL PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 SECTION 26 REAL PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; " STATUS ONLY — NO SEQUENCE EXECUTION\\n" | JSX or markup | Contributes &lt;&lt; " STATUS ONLY — NO SEQUENCE EXECUTION\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; "commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;&lt; "WaveHand_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "WaveHand_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; "Handshake_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "Handshake_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | &lt;&lt; "HandOnChestGreeting_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "HandOnChestGreeting_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; "WholeBodyDance_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "WholeBodyDance_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | &lt;&lt; "LieDown_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LieDown_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; "GetUp_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetUp_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 46 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | booster::robot::b1:: | Statement / continuation | Contributes booster::robot::b1:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | GetModeResponse mode_response; | Statement / continuation | Contributes GetModeResponse mode_response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | client.GetMode( | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 72 | mode_response); | Statement / continuation | Contributes mode_response); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | &lt;&lt; "GetMode rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetMode rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; "commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | if (mode_rc != 0) | Branch, loop or handler | Controls the following block with if (mode_rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 84 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | &lt;&lt; "[REVIEW] GetMode failed" | JSX or markup | Contributes &lt;&lt; "[REVIEW] GetMode failed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | &lt;&lt; "[PASS] status-only sequence readiness probe" | JSX or markup | Contributes &lt;&lt; "[PASS] status-only sequence readiness probe" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3f6cf9932ffd13"></a>

#### 10.1194 Booster_T2/tools/booster_real_action_validation_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 145 lines.
- Role booster real action validation probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validation_formatter.hpp](part_074.md#f-f92280cbe3eee7), [Booster_T2/include/booster_t2/action_validation_service.hpp](part_074.md#f-c82f54df7664e7).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/b1/b1_loco_api.hpp>
    5  #include <booster/robot/b1/b1_loco_client.hpp>
    6  #include <booster/robot/channel/channel_factory.hpp>
    7  
    8  #include "booster_t2/action_validation_formatter.hpp"
    9  #include "booster_t2/action_validation_service.hpp"
   10  
   11  int main(int argc, char** argv)
   12  {
   13      if (argc < 2)
   14      {
   15          std::cout
   16              << "Usage: "
   17              << argv[0]
   18              << " <iface> [domain_id]"
   19              << std::endl;
   20  
   21          return 1;
   22      }
   23  
   24      const std::string interface =
   25          argv[1];
   26  
   27      const int domain_id =
   28          argc >= 3
   29              ? std::stoi(argv[2])
   30              : 0;
   31  
   32      std::cout
   33          << "============================================================\n"
   34          << " BOOSTER T2 SECTION 25 REAL PROBE\n"
   35          << " VALIDATION ONLY — NO ACTION EXECUTION\n"
   36          << "============================================================\n"
   37          << "interface=" << interface << "\n"
   38          << "domain_id=" << domain_id << "\n"
   39          << "commands_sent=0\n"
   40          << "GetUp_called=false\n"
   41          << "LieDown_called=false\n"
   42          << "LoadCustomTrainedTraj_called=false\n"
   43          << "ActivateCustomTrainedTraj_called=false\n"
   44          << "UnloadCustomTrainedTraj_called=false\n"
   45          << "UpperBodyCustomControl_called=false\n"
   46          << "============================================================"
   47          << std::endl;
   48  
   49      booster::robot::ChannelFactory::Instance()->Init(
   50          domain_id,
   51          interface);
   52  
   53      booster::robot::b1::B1LocoClient client;
   54  
   55      client.Init();
   56  
   57      booster_t2::ActionValidationRequest request;
   58  
   59      request.action =
   60          booster_t2::ExtendedAction::GET_UP_V1;
   61  
   62      request.hardware_enabled = true;
   63      request.commands_enabled = true;
   64  
   65      /*
   66       * Critical:
   67       * status-only real probe never confirms execution.
   68       */
   69      request.explicit_execute = false;
   70  
   71      request.service_available =
   72          client.WaitForService(3000);
   73  
   74      if (!request.service_available)
   75      {
   76          std::cout
   77              << "[REAL TEST NOT READY] "
   78              << "B1LocoClient service unavailable"
   79              << std::endl;
   80      }
   81      else
   82      {
   83          std::cout
   84              << "[PASS] B1LocoClient service available"
   85              << std::endl;
   86  
   87          booster::robot::b1::
   88              GetModeResponse mode_response;
   89  
   90          const int32_t mode_rc =
   91              client.GetMode(mode_response);
   92  
   93          std::cout
   94              << "GetMode rc="
   95              << mode_rc
   96              << std::endl;
   97  
   98          request.mode_known =
   99              (mode_rc == 0);
  100  
  101          /*
  102           * We deliberately do not infer that every mode is
  103           * acceptable here. Physical action/mode compatibility
  104           * stays action-specific.
  105           *
  106           * For a status-only validation probe the execute gate
  107           * blocks before any command can be authorized.
  108           */
  109          request.mode_acceptable = false;
  110      }
  111  
  112      booster_t2::ActionValidationService service;
  113  
  114      const auto result =
  115          service.evaluate(request);
  116  
  117      booster_t2::ActionValidationFormatter formatter;
  118  
  119      std::cout
  120          << formatter.toText(result);
  121  
  122      std::cout
  123          << "commands_sent=0"
  124          << std::endl;
  125  
  126      if (!request.service_available)
  127      {
  128          return 2;
  129      }
  130  
  131      if (result.authorized)
  132      {
  133          std::cerr
  134              << "[FAIL] status-only probe became authorized"
  135              << std::endl;
  136  
  137          return 3;
  138      }
  139  
  140      std::cout
  141          << "[PASS] real status-only request remained blocked"
  142          << std::endl;
  143  
  144      return 0;
  145  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | #include "booster_t2/action_validation_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/action_validation_service.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; " &lt;iface&gt; [domain_id]" | JSX or markup | Contributes &lt;&lt; " &lt;iface&gt; [domain_id]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 30 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; " BOOSTER T2 SECTION 25 REAL PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 SECTION 25 REAL PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; " VALIDATION ONLY — NO ACTION EXECUTION\\n" | JSX or markup | Contributes &lt;&lt; " VALIDATION ONLY — NO ACTION EXECUTION\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; "commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | &lt;&lt; "GetUp_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetUp_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; "LieDown_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LieDown_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | &lt;&lt; "LoadCustomTrainedTraj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LoadCustomTrainedTraj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; "ActivateCustomTrainedTraj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ActivateCustomTrainedTraj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | &lt;&lt; "UnloadCustomTrainedTraj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "UnloadCustomTrainedTraj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | &lt;&lt; "UpperBodyCustomControl_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "UpperBodyCustomControl_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 50 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | booster_t2::ActionValidationRequest request; | Statement / continuation | Contributes booster_t2::ActionValidationRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | request.action = | Statement / continuation | Contributes request.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | booster_t2::ExtendedAction::GET_UP_V1; | Statement / continuation | Contributes booster_t2::ExtendedAction::GET_UP_V1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | * Critical: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | * status-only real probe never confirms execution. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | request.explicit_execute = false; | Assignment / declaration | Sets or initializes state with request.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | request.service_available = | Statement / continuation | Contributes request.service_available = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | client.WaitForService(3000); | Call, signature or argument list | Uses client.WaitForService in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.WaitForService |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | if (!request.service_available) | Branch, loop or handler | Controls the following block with if (!request.service_available). | Can change which calls and state updates execute. | Enclosing implementation |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | booster::robot::b1:: | Statement / continuation | Contributes booster::robot::b1:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | GetModeResponse mode_response; | Statement / continuation | Contributes GetModeResponse mode_response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | client.GetMode(mode_response); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | &lt;&lt; "GetMode rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetMode rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | request.mode_known = | Statement / continuation | Contributes request.mode_known = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | (mode_rc == 0); | Statement / continuation | Contributes (mode_rc == 0); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | * We deliberately do not infer that every mode is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | * acceptable here. Physical action/mode compatibility | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 | * stays action-specific. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | * For a status-only validation probe the execute gate | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | * blocks before any command can be authorized. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | request.mode_acceptable = false; | Assignment / declaration | Sets or initializes state with request.mode_acceptable = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | booster_t2::ActionValidationService service; | Statement / continuation | Contributes booster_t2::ActionValidationService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | service.evaluate(request); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | booster_t2::ActionValidationFormatter formatter; | Statement / continuation | Contributes booster_t2::ActionValidationFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | &lt;&lt; "commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | if (!request.service_available) | Branch, loop or handler | Controls the following block with if (!request.service_available). | Can change which calls and state updates execute. | Enclosing implementation |
| 127 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | if (result.authorized) | Branch, loop or handler | Controls the following block with if (result.authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 132 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | &lt;&lt; "[FAIL] status-only probe became authorized" | JSX or markup | Contributes &lt;&lt; "[FAIL] status-only probe became authorized" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 138 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;&lt; "[PASS] real status-only request remained blocked" | JSX or markup | Contributes &lt;&lt; "[PASS] real status-only request remained blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3d4ba582477fd0"></a>

#### 10.1195 Booster_T2/tools/booster_real_arm_state_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 269 lines.
- Role booster real arm state probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <array>
    2  #include <atomic>
    3  #include <chrono>
    4  #include <cstdint>
    5  #include <iostream>
    6  #include <memory>
    7  #include <string>
    8  #include <thread>
    9  
   10  
   11  #include <booster/robot/b1/b1_api_const.hpp>
   12  #include <booster/robot/channel/channel_factory.hpp>
   13  #include <booster/robot/channel/channel_subscriber.hpp>
   14  #include <booster/idl/b1/LowState.h>
   15  
   16  namespace {
   17  
   18  std::atomic<uint64_t> g_message_count{0};
   19  
   20  constexpr std::array<
   21      booster::robot::b1::JointIndexWith7DofArm,
   22      14>
   23  kArmJoints{{
   24      booster::robot::b1::JointIndexWith7DofArm::
   25          kLeftShoulderPitch,
   26  
   27      booster::robot::b1::JointIndexWith7DofArm::
   28          kLeftShoulderRoll,
   29  
   30      booster::robot::b1::JointIndexWith7DofArm::
   31          kLeftElbowPitch,
   32  
   33      booster::robot::b1::JointIndexWith7DofArm::
   34          kLeftElbowYaw,
   35  
   36      booster::robot::b1::JointIndexWith7DofArm::
   37          kLeftWristPitch,
   38  
   39      booster::robot::b1::JointIndexWith7DofArm::
   40          kLeftWristYaw,
   41  
   42      booster::robot::b1::JointIndexWith7DofArm::
   43          kLeftHandRoll,
   44  
   45      booster::robot::b1::JointIndexWith7DofArm::
   46          kRightShoulderPitch,
   47  
   48      booster::robot::b1::JointIndexWith7DofArm::
   49          kRightShoulderRoll,
   50  
   51      booster::robot::b1::JointIndexWith7DofArm::
   52          kRightElbowPitch,
   53  
   54      booster::robot::b1::JointIndexWith7DofArm::
   55          kRightElbowYaw,
   56  
   57      booster::robot::b1::JointIndexWith7DofArm::
   58          kRightWristPitch,
   59  
   60      booster::robot::b1::JointIndexWith7DofArm::
   61          kRightWristYaw,
   62  
   63      booster::robot::b1::JointIndexWith7DofArm::
   64          kRightHandRoll
   65  }};
   66  
   67  constexpr std::array<const char*, 14>
   68  kArmNames{{
   69      "LeftShoulderPitch",
   70      "LeftShoulderRoll",
   71      "LeftElbowPitch",
   72      "LeftElbowYaw",
   73      "LeftWristPitch",
   74      "LeftWristYaw",
   75      "LeftHandRoll",
   76  
   77      "RightShoulderPitch",
   78      "RightShoulderRoll",
   79      "RightElbowPitch",
   80      "RightElbowYaw",
   81      "RightWristPitch",
   82      "RightWristYaw",
   83      "RightHandRoll"
   84  }};
   85  
   86  void HandleLowState(
   87      const void* raw)
   88  {
   89      if (!raw)
   90      {
   91          return;
   92      }
   93  
   94      const auto* state =
   95          static_cast<
   96              const booster_interface::msg::LowState*>(
   97                  raw);
   98  
   99      const auto& motors =
  100          state->motor_state_serial();
  101  
  102      const auto count =
  103          motors.size();
  104  
  105      const auto sequence =
  106          ++g_message_count;
  107  
  108      std::cout
  109          << "============================================================\n"
  110          << "LowState message="
  111          << sequence
  112          << "\n"
  113          << "serial_motor_count="
  114          << count
  115          << "\n";
  116  
  117      if (
  118          count <
  119          booster::robot::b1::kJointCnt7DofArm)
  120      {
  121          std::cout
  122              << "[INVALID] expected at least "
  123              << booster::robot::b1::kJointCnt7DofArm
  124              << " serial motor states for T2 layout\n";
  125  
  126          return;
  127      }
  128  
  129      for (std::size_t i = 0;
  130           i < kArmJoints.size();
  131           ++i)
  132      {
  133          const auto joint_index =
  134              static_cast<std::size_t>(
  135                  kArmJoints[i]);
  136  
  137          const auto& motor =
  138              motors[joint_index];
  139  
  140          std::cout
  141              << "arm["
  142              << i
  143              << "]"
  144              << " joint_index="
  145              << joint_index
  146              << " name="
  147              << kArmNames[i]
  148              << " dq="
  149              << motor.dq()
  150              << " ddq="
  151              << motor.ddq()
  152              << " tau_est="
  153              << motor.tau_est()
  154              << "\n";
  155      }
  156  
  157      std::cout
  158          << "[PASS] extracted 14 T2 arm joints"
  159          << std::endl;
  160  }
  161  
  162  }  // namespace
  163  
  164  int main(int argc, char** argv)
  165  {
  166      if (argc < 2)
  167      {
  168          std::cout
  169              << "Usage:\n"
  170              << "  "
  171              << argv[0]
  172              << " <network_interface> [domain_id] [seconds]\n";
  173  
  174          return 1;
  175      }
  176  
  177      const std::string interface =
  178          argv[1];
  179  
  180      const int domain_id =
  181          argc >= 3
  182              ? std::stoi(argv[2])
  183              : 0;
  184  
  185      const int seconds =
  186          argc >= 4
  187              ? std::stoi(argv[3])
  188              : 5;
  189  
  190      std::cout
  191          << "============================================================\n"
  192          << " BOOSTER T2 REAL ARM STATE PROBE\n"
  193          << " READ ONLY\n"
  194          << "============================================================\n"
  195          << "interface="
  196          << interface
  197          << "\n"
  198          << "domain_id="
  199          << domain_id
  200          << "\n"
  201          << "duration_seconds="
  202          << seconds
  203          << "\n"
  204          << "topic=rt/low_state\n"
  205          << "expected_t2_joint_count=29\n"
  206          << "arm_joint_count=14\n"
  207          << "left_arm_joint_count=7\n"
  208          << "right_arm_joint_count=7\n"
  209          << "command_publishers=0\n"
  210          << "joint_ctrl_used=false\n"
  211          << "arm_controller_used=false\n"
  212          << "read_only=true\n"
  213          << "============================================================"
  214          << std::endl;
  215  
  216      booster::robot::ChannelFactory::Instance()->Init(
  217          domain_id,
  218          interface);
  219  
  220      booster::robot::ChannelSubscriber<
  221          booster_interface::msg::LowState>
  222          subscriber(
  223              "rt/low_state",
  224              HandleLowState);
  225  
  226      subscriber.InitChannel();
  227  
  228      std::cout
  229          << "subscriber_topic="
  230          << subscriber.GetChannelName()
  231          << std::endl;
  232  
  233      std::cout
  234          << "matched_publications="
  235          << subscriber.GetMatchedPublicationsCount()
  236          << std::endl;
  237  
  238      std::this_thread::sleep_for(
  239          std::chrono::seconds(seconds));
  240  
  241      const auto received =
  242          g_message_count.load();
  243  
  244      std::cout
  245          << "messages_received="
  246          << received
  247          << std::endl;
  248  
  249      subscriber.CloseChannel();
  250  
  251      if (received == 0)
  252      {
  253          std::cout
  254              << "[REAL TEST NOT READY] No LowState messages received"
  255              << std::endl;
  256  
  257          return 4;
  258      }
  259  
  260      std::cout
  261          << "[PASS] T2 arm state received"
  262          << std::endl;
  263  
  264      std::cout
  265          << "[PASS] no arm commands sent"
  266          << std::endl;
  267  
  268      return 0;
  269  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;array&gt; | Preprocessor directive | Applies #include &lt;array&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;atomic&gt; | Preprocessor directive | Applies #include &lt;atomic&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 | #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 14 | #include &lt;booster/idl/b1/LowState.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/LowState.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | std::atomic&lt;uint64_t&gt; g_message_count{0}; | Statement / continuation | Contributes std::atomic&lt;uint64_t&gt; g_message_count{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | constexpr std::array&lt; | Statement / continuation | Contributes constexpr std::array&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | booster::robot::b1::JointIndexWith7DofArm, | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | 14&gt; | Statement / continuation | Contributes 14&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | kArmJoints{{ | Statement / continuation | Contributes kArmJoints{{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | kLeftShoulderPitch, | Statement / continuation | Contributes kLeftShoulderPitch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | kLeftShoulderRoll, | Statement / continuation | Contributes kLeftShoulderRoll, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | kLeftElbowPitch, | Statement / continuation | Contributes kLeftElbowPitch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | kLeftElbowYaw, | Statement / continuation | Contributes kLeftElbowYaw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | kLeftWristPitch, | Statement / continuation | Contributes kLeftWristPitch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | kLeftWristYaw, | Statement / continuation | Contributes kLeftWristYaw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | kLeftHandRoll, | Statement / continuation | Contributes kLeftHandRoll, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | kRightShoulderPitch, | Statement / continuation | Contributes kRightShoulderPitch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | kRightShoulderRoll, | Statement / continuation | Contributes kRightShoulderRoll, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | kRightElbowPitch, | Statement / continuation | Contributes kRightElbowPitch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | kRightElbowYaw, | Statement / continuation | Contributes kRightElbowYaw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | kRightWristPitch, | Statement / continuation | Contributes kRightWristPitch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | kRightWristYaw, | Statement / continuation | Contributes kRightWristYaw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | booster::robot::b1::JointIndexWith7DofArm:: | Statement / continuation | Contributes booster::robot::b1::JointIndexWith7DofArm:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | kRightHandRoll | Statement / continuation | Contributes kRightHandRoll to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | }}; | Statement / continuation | Contributes }}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | constexpr std::array&lt;const char*, 14&gt; | Statement / continuation | Contributes constexpr std::array&lt;const char*, 14&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | kArmNames{{ | Statement / continuation | Contributes kArmNames{{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "LeftShoulderPitch", | Statement / continuation | Contributes "LeftShoulderPitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | "LeftShoulderRoll", | Statement / continuation | Contributes "LeftShoulderRoll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | "LeftElbowPitch", | Statement / continuation | Contributes "LeftElbowPitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | "LeftElbowYaw", | Statement / continuation | Contributes "LeftElbowYaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | "LeftWristPitch", | Statement / continuation | Contributes "LeftWristPitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "LeftWristYaw", | Statement / continuation | Contributes "LeftWristYaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | "LeftHandRoll", | Statement / continuation | Contributes "LeftHandRoll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | "RightShoulderPitch", | Statement / continuation | Contributes "RightShoulderPitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | "RightShoulderRoll", | Statement / continuation | Contributes "RightShoulderRoll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | "RightElbowPitch", | Statement / continuation | Contributes "RightElbowPitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | "RightElbowYaw", | Statement / continuation | Contributes "RightElbowYaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | "RightWristPitch", | Statement / continuation | Contributes "RightWristPitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | "RightWristYaw", | Statement / continuation | Contributes "RightWristYaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | "RightHandRoll" | Statement / continuation | Contributes "RightHandRoll" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | }}; | Statement / continuation | Contributes }}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | void HandleLowState( | Call, signature or argument list | Uses HandleLowState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandleLowState |
| 87 | const void* raw) | Statement / continuation | Contributes const void* raw) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | if (!raw) | Branch, loop or handler | Controls the following block with if (!raw). | Can change which calls and state updates execute. | Enclosing implementation |
| 90 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | const auto* state = | Statement / continuation | Contributes const auto* state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | static_cast&lt; | Statement / continuation | Contributes static_cast&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | const booster_interface::msg::LowState*&gt;( | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 97 | raw); | Statement / continuation | Contributes raw); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | const auto& motors = | Statement / continuation | Contributes const auto& motors = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | state-&gt;motor_state_serial(); | Call, signature or argument list | Uses &gt;motor_state_serial in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;motor_state_serial |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | const auto count = | Statement / continuation | Contributes const auto count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | motors.size(); | Call, signature or argument list | Uses motors.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | motors.size |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | const auto sequence = | Statement / continuation | Contributes const auto sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | ++g_message_count; | Statement / continuation | Contributes ++g_message_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; "LowState message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LowState message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 | &lt;&lt; sequence | JSX or markup | Contributes &lt;&lt; sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; "serial_motor_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial_motor_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 114 | &lt;&lt; count | JSX or markup | Contributes &lt;&lt; count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | count &lt; | Statement / continuation | Contributes count &lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | booster::robot::b1::kJointCnt7DofArm) | Statement / continuation | Contributes booster::robot::b1::kJointCnt7DofArm) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | &lt;&lt; "[INVALID] expected at least " | JSX or markup | Contributes &lt;&lt; "[INVALID] expected at least " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; booster::robot::b1::kJointCnt7DofArm | JSX or markup | Contributes &lt;&lt; booster::robot::b1::kJointCnt7DofArm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; " serial motor states for T2 layout\\n"; | JSX or markup | Contributes &lt;&lt; " serial motor states for T2 layout\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | for (std::size_t i = 0; | Branch, loop or handler | Controls the following block with for (std::size_t i = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | i &lt; kArmJoints.size(); | Call, signature or argument list | Uses kArmJoints.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | kArmJoints.size |
| 131 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | const auto joint_index = | Statement / continuation | Contributes const auto joint_index = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | static_cast&lt;std::size_t&gt;( | Call, signature or argument list | Uses std::size_t&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::size_t&gt; |
| 135 | kArmJoints[i]); | Statement / continuation | Contributes kArmJoints[i]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | const auto& motor = | Statement / continuation | Contributes const auto& motor = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | motors[joint_index]; | Statement / continuation | Contributes motors[joint_index]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;&lt; "arm[" | JSX or markup | Contributes &lt;&lt; "arm[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; i | JSX or markup | Contributes &lt;&lt; i to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; "]" | JSX or markup | Contributes &lt;&lt; "]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; " joint_index=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " joint_index=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 145 | &lt;&lt; joint_index | JSX or markup | Contributes &lt;&lt; joint_index to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; " name=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " name=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | &lt;&lt; kArmNames[i] | JSX or markup | Contributes &lt;&lt; kArmNames[i] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; " dq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " dq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 | &lt;&lt; motor.dq() | Call, signature or argument list | Uses motor.dq in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | motor.dq |
| 150 | &lt;&lt; " ddq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " ddq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 151 | &lt;&lt; motor.ddq() | Call, signature or argument list | Uses motor.ddq in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | motor.ddq |
| 152 | &lt;&lt; " tau_est=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " tau_est=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 153 | &lt;&lt; motor.tau_est() | Call, signature or argument list | Uses motor.tau_est in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | motor.tau_est |
| 154 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | &lt;&lt; "[PASS] extracted 14 T2 arm joints" | JSX or markup | Contributes &lt;&lt; "[PASS] extracted 14 T2 arm joints" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 165 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 167 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [seconds]\\n"; | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [seconds]\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 175 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 183 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | const int seconds = | Statement / continuation | Contributes const int seconds = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | argc &gt;= 4 | Statement / continuation | Contributes argc &gt;= 4 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | ? std::stoi(argv[3]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 188 | : 5; | Statement / continuation | Contributes : 5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | &lt;&lt; " BOOSTER T2 REAL ARM STATE PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL ARM STATE PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 | &lt;&lt; " READ ONLY\\n" | JSX or markup | Contributes &lt;&lt; " READ ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 196 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 199 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 201 | &lt;&lt; "duration_seconds=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_seconds=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 | &lt;&lt; seconds | JSX or markup | Contributes &lt;&lt; seconds to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 204 | &lt;&lt; "topic=rt/low_state\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "topic=rt/low_state\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 205 | &lt;&lt; "expected_t2_joint_count=29\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "expected_t2_joint_count=29\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 206 | &lt;&lt; "arm_joint_count=14\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "arm_joint_count=14\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 | &lt;&lt; "left_arm_joint_count=7\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "left_arm_joint_count=7\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 208 | &lt;&lt; "right_arm_joint_count=7\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "right_arm_joint_count=7\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 209 | &lt;&lt; "command_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 210 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 211 | &lt;&lt; "arm_controller_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "arm_controller_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 | &lt;&lt; "read_only=true\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "read_only=true\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 213 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 214 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 217 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | booster::robot::ChannelSubscriber&lt; | Statement / continuation | Contributes booster::robot::ChannelSubscriber&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | booster_interface::msg::LowState&gt; | Statement / continuation | Contributes booster_interface::msg::LowState&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | subscriber( | Call, signature or argument list | Uses subscriber in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber |
| 223 | "rt/low_state", | Statement / continuation | Contributes "rt/low_state", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | HandleLowState); | Statement / continuation | Contributes HandleLowState); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | subscriber.InitChannel(); | Call, signature or argument list | Uses subscriber.InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.InitChannel |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | &lt;&lt; "subscriber_topic=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "subscriber_topic=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 230 | &lt;&lt; subscriber.GetChannelName() | Call, signature or argument list | Uses subscriber.GetChannelName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.GetChannelName |
| 231 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | &lt;&lt; "matched_publications=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "matched_publications=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 235 | &lt;&lt; subscriber.GetMatchedPublicationsCount() | Call, signature or argument list | Uses subscriber.GetMatchedPublicationsCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.GetMatchedPublicationsCount |
| 236 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 239 | std::chrono::seconds(seconds)); | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | const auto received = | Statement / continuation | Contributes const auto received = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | g_message_count.load(); | Call, signature or argument list | Uses g_message_count.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_message_count.load |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | &lt;&lt; "messages_received=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "messages_received=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 246 | &lt;&lt; received | JSX or markup | Contributes &lt;&lt; received to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 247 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | subscriber.CloseChannel(); | Call, signature or argument list | Uses subscriber.CloseChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.CloseChannel |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | if (received == 0) | Branch, loop or handler | Controls the following block with if (received == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 252 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | &lt;&lt; "[REAL TEST NOT READY] No LowState messages received" | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] No LowState messages received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 255 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 258 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | &lt;&lt; "[PASS] T2 arm state received" | JSX or markup | Contributes &lt;&lt; "[PASS] T2 arm state received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 262 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | &lt;&lt; "[PASS] no arm commands sent" | JSX or markup | Contributes &lt;&lt; "[PASS] no arm commands sent" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 266 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 269 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-7cf56bcd4f681e"></a>

#### 10.1196 Booster_T2/tools/booster_real_builtin_action_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 263 lines.
- Role booster real builtin action probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/b1/b1_api_const.hpp>
    5  #include <booster/robot/b1/b1_loco_api.hpp>
    6  #include <booster/robot/b1/b1_loco_client.hpp>
    7  #include <booster/robot/channel/channel_factory.hpp>
    8  
    9  int main(int argc, char** argv)
   10  {
   11      if (argc < 2)
   12      {
   13          std::cout
   14              << "Usage:\n"
   15              << "  "
   16              << argv[0]
   17              << " <network_interface> [domain_id]\n"
   18              << "\n"
   19              << "Status-only default:\n"
   20              << "  "
   21              << argv[0]
   22              << " eth0 0\n"
   23              << "\n"
   24              << "Explicit execution:\n"
   25              << "  "
   26              << argv[0]
   27              << " eth0 0 --execute --action wave\n"
   28              << "  "
   29              << argv[0]
   30              << " eth0 0 --execute --action handshake\n"
   31              << "  "
   32              << argv[0]
   33              << " eth0 0 --execute --action chest-up\n"
   34              << "  "
   35              << argv[0]
   36              << " eth0 0 --execute --action chest-down\n"
   37              << "  "
   38              << argv[0]
   39              << " eth0 0 --execute --action bow-and-arrow\n"
   40              << "  "
   41              << argv[0]
   42              << " eth0 0 --execute --action charleston\n";
   43  
   44          return 1;
   45      }
   46  
   47      const std::string interface =
   48          argv[1];
   49  
   50      const int domain_id =
   51          argc >= 3
   52              ? std::stoi(argv[2])
   53              : 0;
   54  
   55      bool execute = false;
   56  
   57      std::string action;
   58  
   59      for (int i = 1; i < argc; ++i)
   60      {
   61          const std::string arg =
   62              argv[i];
   63  
   64          if (arg == "--execute")
   65          {
   66              execute = true;
   67          }
   68  
   69          if (
   70              arg == "--action" &&
   71              i + 1 < argc)
   72          {
   73              action =
   74                  argv[i + 1];
   75  
   76              ++i;
   77          }
   78      }
   79  
   80      std::cout
   81          << "============================================================\n"
   82          << " BOOSTER T2 BUILT-IN ACTION PROBE\n"
   83          << " OFFICIAL B1LocoClient RPC ONLY\n"
   84          << "============================================================\n"
   85          << "interface="
   86          << interface
   87          << "\n"
   88          << "domain_id="
   89          << domain_id
   90          << "\n"
   91          << "execute="
   92          << (execute ? "true" : "false")
   93          << "\n"
   94          << "action="
   95          << (action.empty() ? "NONE" : action)
   96          << "\n"
   97          << "low_cmd_used=false\n"
   98          << "joint_ctrl_used=false\n"
   99          << "arm_controller_used=false\n"
  100          << "custom_arm_controller=false\n"
  101          << "============================================================"
  102          << std::endl;
  103  
  104      booster::robot::ChannelFactory::Instance()->Init(
  105          domain_id,
  106          interface);
  107  
  108      booster::robot::b1::B1LocoClient client;
  109  
  110      client.Init();
  111  
  112      if (!client.WaitForService(3000))
  113      {
  114          std::cout
  115              << "[REAL TEST NOT READY] "
  116              << "B1LocoClient service unavailable"
  117              << std::endl;
  118  
  119          return 2;
  120      }
  121  
  122      std::cout
  123          << "[PASS] B1LocoClient service available"
  124          << std::endl;
  125  
  126      booster::robot::b1::GetModeResponse mode_response;
  127  
  128      const int32_t mode_rc =
  129          client.GetMode(mode_response);
  130  
  131      std::cout
  132          << "GetMode rc="
  133          << mode_rc
  134          << std::endl;
  135  
  136      if (!execute)
  137      {
  138          std::cout
  139              << "[PASS] status-only probe"
  140              << std::endl;
  141  
  142          std::cout
  143              << "[PASS] no built-in action command sent"
  144              << std::endl;
  145  
  146          return 0;
  147      }
  148  
  149      if (action.empty())
  150      {
  151          std::cerr
  152              << "[BLOCKED] --execute requires --action"
  153              << std::endl;
  154  
  155          return 3;
  156      }
  157  
  158      int32_t rc = -1;
  159  
  160      if (action == "wave")
  161      {
  162          /*
  163           * T2 supports START only.
  164           * Do NOT send kHandClose as a manual stop.
  165           */
  166          std::cout
  167              << "Executing WaveHand(kHandOpen)"
  168              << std::endl;
  169  
  170          rc =
  171              client.WaveHand(
  172                  booster::robot::b1::kHandOpen);
  173      }
  174      else if (action == "handshake")
  175      {
  176          /*
  177           * Factory-action capability dependent.
  178           */
  179          std::cout
  180              << "Executing Handshake(kHandOpen)"
  181              << std::endl;
  182  
  183          rc =
  184              client.Handshake(
  185                  booster::robot::b1::kHandOpen);
  186      }
  187      else if (action == "chest-up")
  188      {
  189          std::cout
  190              << "Executing HandOnChestGreeting(true)"
  191              << std::endl;
  192  
  193          rc =
  194              client.HandOnChestGreeting(true);
  195      }
  196      else if (action == "chest-down")
  197      {
  198          /*
  199           * SDK note:
  200           * lower request is valid only while
  201           * the raised greeting trajectory is active.
  202           */
  203          std::cout
  204              << "Executing HandOnChestGreeting(false)"
  205              << std::endl;
  206  
  207          rc =
  208              client.HandOnChestGreeting(false);
  209      }
  210      else if (action == "bow-and-arrow")
  211      {
  212          std::cout
  213              << "Executing WholeBodyDance(kBowAndArrow)"
  214              << std::endl;
  215  
  216          rc =
  217              client.WholeBodyDance(
  218                  booster::robot::b1::WholeBodyDanceId::
  219                      kBowAndArrow);
  220      }
  221      else if (action == "charleston")
  222      {
  223          std::cout
  224              << "Executing WholeBodyDance(kCharlestonDance)"
  225              << std::endl;
  226  
  227          rc =
  228              client.WholeBodyDance(
  229                  booster::robot::b1::WholeBodyDanceId::
  230                      kCharlestonDance);
  231      }
  232      else
  233      {
  234          std::cerr
  235              << "[BLOCKED] Unknown action: "
  236              << action
  237              << std::endl;
  238  
  239          return 4;
  240      }
  241  
  242      std::cout
  243          << "RPC return code="
  244          << rc
  245          << std::endl;
  246  
  247      if (rc != 0)
  248      {
  249          std::cout
  250              << "[REAL ACTION NOT ACCEPTED] "
  251              << action
  252              << std::endl;
  253  
  254          return 5;
  255      }
  256  
  257      std::cout
  258          << "[PASS] Official built-in RPC accepted: "
  259          << action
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
| 4 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; " &lt;network_interface&gt; [domain_id]\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id]\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 | &lt;&lt; "Status-only default:\\n" | JSX or markup | Contributes &lt;&lt; "Status-only default:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; " eth0 0\\n" | JSX or markup | Contributes &lt;&lt; " eth0 0\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "Explicit execution:\\n" | JSX or markup | Contributes &lt;&lt; "Explicit execution:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; " eth0 0 --execute --action wave\\n" | JSX or markup | Contributes &lt;&lt; " eth0 0 --execute --action wave\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; " eth0 0 --execute --action handshake\\n" | JSX or markup | Contributes &lt;&lt; " eth0 0 --execute --action handshake\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; " eth0 0 --execute --action chest-up\\n" | JSX or markup | Contributes &lt;&lt; " eth0 0 --execute --action chest-up\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; " eth0 0 --execute --action chest-down\\n" | JSX or markup | Contributes &lt;&lt; " eth0 0 --execute --action chest-down\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; " eth0 0 --execute --action bow-and-arrow\\n" | JSX or markup | Contributes &lt;&lt; " eth0 0 --execute --action bow-and-arrow\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; " eth0 0 --execute --action charleston\\n"; | JSX or markup | Contributes &lt;&lt; " eth0 0 --execute --action charleston\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 53 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | std::string action; | Statement / continuation | Contributes std::string action; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | if (arg == "--execute") | Branch, loop or handler | Controls the following block with if (arg == "--execute"). | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 70 | arg == "--action" && | Statement / continuation | Contributes arg == "--action" && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | i + 1 &lt; argc) | Statement / continuation | Contributes i + 1 &lt; argc) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | action = | Statement / continuation | Contributes action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | argv[i + 1]; | Statement / continuation | Contributes argv[i + 1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | ++i; | Statement / continuation | Contributes ++i; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; " BOOSTER T2 BUILT-IN ACTION PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 BUILT-IN ACTION PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; " OFFICIAL B1LocoClient RPC ONLY\\n" | JSX or markup | Contributes &lt;&lt; " OFFICIAL B1LocoClient RPC ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; "execute=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | &lt;&lt; (execute ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (execute ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; "action=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "action=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | &lt;&lt; (action.empty() ? "NONE" : action) | Call, signature or argument list | Uses action.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | action.empty |
| 96 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; "low_cmd_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_cmd_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | &lt;&lt; "arm_controller_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "arm_controller_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | &lt;&lt; "custom_arm_controller=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_arm_controller=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 105 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | booster::robot::b1::GetModeResponse mode_response; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode_response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | client.GetMode(mode_response); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | &lt;&lt; "GetMode rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetMode rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 133 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | &lt;&lt; "[PASS] status-only probe" | JSX or markup | Contributes &lt;&lt; "[PASS] status-only probe" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | &lt;&lt; "[PASS] no built-in action command sent" | JSX or markup | Contributes &lt;&lt; "[PASS] no built-in action command sent" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 147 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | if (action.empty()) | Branch, loop or handler | Controls the following block with if (action.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 150 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | &lt;&lt; "[BLOCKED] --execute requires --action" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] --execute requires --action" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | int32_t rc = -1; | Assignment / declaration | Sets or initializes state with int32_t rc = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | if (action == "wave") | Branch, loop or handler | Controls the following block with if (action == "wave"). | Can change which calls and state updates execute. | Enclosing implementation |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 163 | * T2 supports START only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | * Do NOT send kHandClose as a manual stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | &lt;&lt; "Executing WaveHand(kHandOpen)" | Call, signature or argument list | Uses WaveHand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | WaveHand |
| 168 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | rc = | Statement / continuation | Contributes rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | client.WaveHand( | Call, signature or argument list | Uses client.WaveHand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.WaveHand |
| 172 | booster::robot::b1::kHandOpen); | Statement / continuation | Contributes booster::robot::b1::kHandOpen); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | else if (action == "handshake") | Branch, loop or handler | Controls the following block with else if (action == "handshake"). | Can change which calls and state updates execute. | Enclosing implementation |
| 175 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 | * Factory-action capability dependent. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | &lt;&lt; "Executing Handshake(kHandOpen)" | Call, signature or argument list | Uses Handshake in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Handshake |
| 181 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | rc = | Statement / continuation | Contributes rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | client.Handshake( | Call, signature or argument list | Uses client.Handshake in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Handshake |
| 185 | booster::robot::b1::kHandOpen); | Statement / continuation | Contributes booster::robot::b1::kHandOpen); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | else if (action == "chest-up") | Branch, loop or handler | Controls the following block with else if (action == "chest-up"). | Can change which calls and state updates execute. | Enclosing implementation |
| 188 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | &lt;&lt; "Executing HandOnChestGreeting(true)" | Call, signature or argument list | Uses HandOnChestGreeting in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandOnChestGreeting |
| 191 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | rc = | Statement / continuation | Contributes rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | client.HandOnChestGreeting(true); | Call, signature or argument list | Uses client.HandOnChestGreeting in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.HandOnChestGreeting |
| 195 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | else if (action == "chest-down") | Branch, loop or handler | Controls the following block with else if (action == "chest-down"). | Can change which calls and state updates execute. | Enclosing implementation |
| 197 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | * SDK note: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 | * lower request is valid only while | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 201 | * the raised greeting trajectory is active. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 202 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 203 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | &lt;&lt; "Executing HandOnChestGreeting(false)" | Call, signature or argument list | Uses HandOnChestGreeting in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandOnChestGreeting |
| 205 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | rc = | Statement / continuation | Contributes rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | client.HandOnChestGreeting(false); | Call, signature or argument list | Uses client.HandOnChestGreeting in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.HandOnChestGreeting |
| 209 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | else if (action == "bow-and-arrow") | Branch, loop or handler | Controls the following block with else if (action == "bow-and-arrow"). | Can change which calls and state updates execute. | Enclosing implementation |
| 211 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | &lt;&lt; "Executing WholeBodyDance(kBowAndArrow)" | Call, signature or argument list | Uses WholeBodyDance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | WholeBodyDance |
| 214 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | rc = | Statement / continuation | Contributes rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | client.WholeBodyDance( | Call, signature or argument list | Uses client.WholeBodyDance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.WholeBodyDance |
| 218 | booster::robot::b1::WholeBodyDanceId:: | Statement / continuation | Contributes booster::robot::b1::WholeBodyDanceId:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | kBowAndArrow); | Statement / continuation | Contributes kBowAndArrow); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 | else if (action == "charleston") | Branch, loop or handler | Controls the following block with else if (action == "charleston"). | Can change which calls and state updates execute. | Enclosing implementation |
| 222 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | &lt;&lt; "Executing WholeBodyDance(kCharlestonDance)" | Call, signature or argument list | Uses WholeBodyDance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | WholeBodyDance |
| 225 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | rc = | Statement / continuation | Contributes rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | client.WholeBodyDance( | Call, signature or argument list | Uses client.WholeBodyDance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.WholeBodyDance |
| 229 | booster::robot::b1::WholeBodyDanceId:: | Statement / continuation | Contributes booster::robot::b1::WholeBodyDanceId:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | kCharlestonDance); | Statement / continuation | Contributes kCharlestonDance); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 233 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | &lt;&lt; "[BLOCKED] Unknown action: " | JSX or markup | Contributes &lt;&lt; "[BLOCKED] Unknown action: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 236 | &lt;&lt; action | JSX or markup | Contributes &lt;&lt; action to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 240 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | &lt;&lt; "RPC return code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "RPC return code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 244 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | if (rc != 0) | Branch, loop or handler | Controls the following block with if (rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 248 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | &lt;&lt; "[REAL ACTION NOT ACCEPTED] " | JSX or markup | Contributes &lt;&lt; "[REAL ACTION NOT ACCEPTED] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 251 | &lt;&lt; action | JSX or markup | Contributes &lt;&lt; action to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | return 5; | Control transfer | Executes return 5; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 255 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | &lt;&lt; "[PASS] Official built-in RPC accepted: " | JSX or markup | Contributes &lt;&lt; "[PASS] Official built-in RPC accepted: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 259 | &lt;&lt; action | JSX or markup | Contributes &lt;&lt; action to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 260 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 263 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-05664d5ed8b8ad"></a>

#### 10.1197 Booster_T2/tools/booster_real_dexterous_hand_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 244 lines.
- Role booster real dexterous hand probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  #include <vector>
    4  
    5  #include <booster/robot/b1/b1_api_const.hpp>
    6  #include <booster/robot/b1/b1_loco_api.hpp>
    7  #include <booster/robot/b1/b1_loco_client.hpp>
    8  #include <booster/robot/channel/channel_factory.hpp>
    9  
   10  int main(int argc, char** argv)
   11  {
   12      if (argc < 2)
   13      {
   14          std::cout
   15              << "Usage:\n"
   16              << "  "
   17              << argv[0]
   18              << " <iface> [domain_id]\n"
   19              << "\n"
   20              << "Status only:\n"
   21              << "  "
   22              << argv[0]
   23              << " eth0 0\n"
   24              << "\n"
   25              << "Physical official Inspire grasp test:\n"
   26              << "  "
   27              << argv[0]
   28              << " eth0 0 "
   29              << "--execute "
   30              << "--compatible-inspire-confirmed "
   31              << "--side right\n";
   32  
   33          return 1;
   34      }
   35  
   36      const std::string interface =
   37          argv[1];
   38  
   39      const int domain_id =
   40          argc >= 3
   41              ? std::stoi(argv[2])
   42              : 0;
   43  
   44      bool execute = false;
   45      bool compatible_inspire_confirmed = false;
   46  
   47      std::string side = "right";
   48  
   49      for (int i = 1; i < argc; ++i)
   50      {
   51          const std::string arg =
   52              argv[i];
   53  
   54          if (arg == "--execute")
   55          {
   56              execute = true;
   57          }
   58          else if (
   59              arg ==
   60              "--compatible-inspire-confirmed")
   61          {
   62              compatible_inspire_confirmed = true;
   63          }
   64          else if (
   65              arg == "--side" &&
   66              i + 1 < argc)
   67          {
   68              side = argv[++i];
   69          }
   70      }
   71  
   72      std::cout
   73          << "============================================================\n"
   74          << " BOOSTER T2 REAL DEXTEROUS-HAND PROBE\n"
   75          << " ControlDexterousHand RPC ONLY\n"
   76          << "============================================================\n"
   77          << "interface=" << interface << "\n"
   78          << "domain_id=" << domain_id << "\n"
   79          << "execute=" << (execute ? "true" : "false") << "\n"
   80          << "side=" << side << "\n"
   81          << "hand_type=INSPIRE\n"
   82          << "axis_count=6\n"
   83          << "profile=OFFICIAL_GRASP_350_400_800\n"
   84          << "low_cmd_used=false\n"
   85          << "joint_ctrl_used=false\n"
   86          << "arm_controller_used=false\n"
   87          << "upper_body_custom_control=false\n"
   88          << "direct_finger_motor_command=false\n"
   89          << "============================================================"
   90          << std::endl;
   91  
   92      booster::robot::ChannelFactory::Instance()->Init(
   93          domain_id,
   94          interface);
   95  
   96      booster::robot::b1::B1LocoClient client;
   97  
   98      client.Init();
   99  
  100      if (!client.WaitForService(3000))
  101      {
  102          std::cout
  103              << "[REAL TEST NOT READY] "
  104              << "B1LocoClient service unavailable"
  105              << std::endl;
  106  
  107          return 2;
  108      }
  109  
  110      std::cout
  111          << "[PASS] B1LocoClient service available"
  112          << std::endl;
  113  
  114      booster::robot::b1::DeviceInfo hands_info;
  115  
  116      const int32_t hands_rc =
  117          client.GetHands(hands_info);
  118  
  119      std::cout
  120          << "GetHands rc="
  121          << hands_rc
  122          << std::endl;
  123  
  124      if (hands_rc != 0)
  125      {
  126          std::cout
  127              << "[BLOCKED] GetHands failed"
  128              << std::endl;
  129  
  130          return 3;
  131      }
  132  
  133      booster::robot::b1::GetModeResponse mode;
  134  
  135      const int32_t mode_rc =
  136          client.GetMode(mode);
  137  
  138      std::cout
  139          << "GetMode rc="
  140          << mode_rc
  141          << std::endl;
  142  
  143      if (mode_rc != 0)
  144      {
  145          std::cout
  146              << "[BLOCKED] GetMode failed"
  147              << std::endl;
  148  
  149          return 4;
  150      }
  151  
  152      if (!execute)
  153      {
  154          std::cout
  155              << "[PASS] status-only probe"
  156              << std::endl;
  157  
  158          std::cout
  159              << "[PASS] ControlDexterousHand not sent"
  160              << std::endl;
  161  
  162          return 0;
  163      }
  164  
  165      if (!compatible_inspire_confirmed)
  166      {
  167          std::cout
  168              << "[BLOCKED] Physical execution requires "
  169              << "--compatible-inspire-confirmed"
  170              << std::endl;
  171  
  172          return 5;
  173      }
  174  
  175      booster::robot::b1::HandIndex hand_index;
  176  
  177      if (side == "left")
  178      {
  179          hand_index =
  180              booster::robot::b1::kLeftHand;
  181      }
  182      else if (side == "right")
  183      {
  184          hand_index =
  185              booster::robot::b1::kRightHand;
  186      }
  187      else
  188      {
  189          std::cout
  190              << "[BLOCKED] side must be left or right"
  191              << std::endl;
  192  
  193          return 6;
  194      }
  195  
  196      std::vector<
  197          booster::robot::b1::DexterousFingerParameter>
  198          axes;
  199  
  200      for (int32_t seq = 0; seq < 6; ++seq)
  201      {
  202          booster::robot::b1::
  203              DexterousFingerParameter axis;
  204  
  205          axis.seq_ = seq;
  206  
  207          /*
  208           * Exact values from the official
  209           * Booster HandGrasp() example.
  210           */
  211          axis.angle_ = 350;
  212          axis.force_ = 400;
  213          axis.speed_ = 800;
  214  
  215          axes.push_back(axis);
  216      }
  217  
  218      const int32_t rc =
  219          client.ControlDexterousHand(
  220              axes,
  221              hand_index,
  222              booster::robot::b1::
  223                  BoosterHandType::kInspireHand);
  224  
  225      std::cout
  226          << "ControlDexterousHand rc="
  227          << rc
  228          << std::endl;
  229  
  230      if (rc != 0)
  231      {
  232          std::cout
  233              << "[REAL ACTION NOT ACCEPTED]"
  234              << std::endl;
  235  
  236          return 7;
  237      }
  238  
  239      std::cout
  240          << "[PASS] ControlDexterousHand accepted"
  241          << std::endl;
  242  
  243      return 0;
  244  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; " &lt;iface&gt; [domain_id]\\n" | JSX or markup | Contributes &lt;&lt; " &lt;iface&gt; [domain_id]\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; "Status only:\\n" | JSX or markup | Contributes &lt;&lt; "Status only:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; " eth0 0\\n" | JSX or markup | Contributes &lt;&lt; " eth0 0\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "Physical official Inspire grasp test:\\n" | JSX or markup | Contributes &lt;&lt; "Physical official Inspire grasp test:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; " eth0 0 " | JSX or markup | Contributes &lt;&lt; " eth0 0 " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; "--execute " | JSX or markup | Contributes &lt;&lt; "--execute " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; "--compatible-inspire-confirmed " | JSX or markup | Contributes &lt;&lt; "--compatible-inspire-confirmed " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; "--side right\\n"; | JSX or markup | Contributes &lt;&lt; "--side right\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 42 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | bool compatible_inspire_confirmed = false; | Assignment / declaration | Sets or initializes state with bool compatible_inspire_confirmed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | std::string side = "right"; | Assignment / declaration | Sets or initializes state with std::string side = "right";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | if (arg == "--execute") | Branch, loop or handler | Controls the following block with if (arg == "--execute"). | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | arg == | Statement / continuation | Contributes arg == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | "--compatible-inspire-confirmed") | Statement / continuation | Contributes "--compatible-inspire-confirmed") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | compatible_inspire_confirmed = true; | Assignment / declaration | Sets or initializes state with compatible_inspire_confirmed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | arg == "--side" && | Statement / continuation | Contributes arg == "--side" && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | i + 1 &lt; argc) | Statement / continuation | Contributes i + 1 &lt; argc) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | side = argv[++i]; | Assignment / declaration | Sets or initializes state with side = argv[++i];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; " BOOSTER T2 REAL DEXTEROUS-HAND PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL DEXTEROUS-HAND PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | &lt;&lt; " ControlDexterousHand RPC ONLY\\n" | JSX or markup | Contributes &lt;&lt; " ControlDexterousHand RPC ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | &lt;&lt; "execute=" &lt;&lt; (execute ? "true" : "false") &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=" &lt;&lt; (execute ? "true" : "false") &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | &lt;&lt; "side=" &lt;&lt; side &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "side=" &lt;&lt; side &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | &lt;&lt; "hand_type=INSPIRE\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hand_type=INSPIRE\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | &lt;&lt; "axis_count=6\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "axis_count=6\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | &lt;&lt; "profile=OFFICIAL_GRASP_350_400_800\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "profile=OFFICIAL_GRASP_350_400_800\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 | &lt;&lt; "low_cmd_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_cmd_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | &lt;&lt; "arm_controller_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "arm_controller_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | &lt;&lt; "upper_body_custom_control=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "upper_body_custom_control=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | &lt;&lt; "direct_finger_motor_command=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "direct_finger_motor_command=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 93 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | booster::robot::b1::DeviceInfo hands_info; | Statement / continuation | Contributes booster::robot::b1::DeviceInfo hands_info; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | const int32_t hands_rc = | Statement / continuation | Contributes const int32_t hands_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | client.GetHands(hands_info); | Call, signature or argument list | Uses client.GetHands in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetHands |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | &lt;&lt; "GetHands rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetHands rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | &lt;&lt; hands_rc | JSX or markup | Contributes &lt;&lt; hands_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | if (hands_rc != 0) | Branch, loop or handler | Controls the following block with if (hands_rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | &lt;&lt; "[BLOCKED] GetHands failed" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] GetHands failed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | client.GetMode(mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | &lt;&lt; "GetMode rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetMode rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 140 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | if (mode_rc != 0) | Branch, loop or handler | Controls the following block with if (mode_rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 144 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | &lt;&lt; "[BLOCKED] GetMode failed" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] GetMode failed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 150 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 153 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | &lt;&lt; "[PASS] status-only probe" | JSX or markup | Contributes &lt;&lt; "[PASS] status-only probe" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | &lt;&lt; "[PASS] ControlDexterousHand not sent" | JSX or markup | Contributes &lt;&lt; "[PASS] ControlDexterousHand not sent" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 163 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | if (!compatible_inspire_confirmed) | Branch, loop or handler | Controls the following block with if (!compatible_inspire_confirmed). | Can change which calls and state updates execute. | Enclosing implementation |
| 166 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | &lt;&lt; "[BLOCKED] Physical execution requires " | JSX or markup | Contributes &lt;&lt; "[BLOCKED] Physical execution requires " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 | &lt;&lt; "--compatible-inspire-confirmed" | JSX or markup | Contributes &lt;&lt; "--compatible-inspire-confirmed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | return 5; | Control transfer | Executes return 5; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 173 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | booster::robot::b1::HandIndex hand_index; | Statement / continuation | Contributes booster::robot::b1::HandIndex hand_index; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | if (side == "left") | Branch, loop or handler | Controls the following block with if (side == "left"). | Can change which calls and state updates execute. | Enclosing implementation |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | hand_index = | Statement / continuation | Contributes hand_index = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | booster::robot::b1::kLeftHand; | Statement / continuation | Contributes booster::robot::b1::kLeftHand; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | else if (side == "right") | Branch, loop or handler | Controls the following block with else if (side == "right"). | Can change which calls and state updates execute. | Enclosing implementation |
| 183 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | hand_index = | Statement / continuation | Contributes hand_index = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | booster::robot::b1::kRightHand; | Statement / continuation | Contributes booster::robot::b1::kRightHand; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 188 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | &lt;&lt; "[BLOCKED] side must be left or right" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] side must be left or right" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | return 6; | Control transfer | Executes return 6; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 194 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | std::vector&lt; | Statement / continuation | Contributes std::vector&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | booster::robot::b1::DexterousFingerParameter&gt; | Statement / continuation | Contributes booster::robot::b1::DexterousFingerParameter&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | axes; | Statement / continuation | Contributes axes; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | for (int32_t seq = 0; seq &lt; 6; ++seq) | Branch, loop or handler | Controls the following block with for (int32_t seq = 0; seq &lt; 6; ++seq). | Can change which calls and state updates execute. | Enclosing implementation |
| 201 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | booster::robot::b1:: | Statement / continuation | Contributes booster::robot::b1:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | DexterousFingerParameter axis; | Statement / continuation | Contributes DexterousFingerParameter axis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | axis.seq_ = seq; | Assignment / declaration | Sets or initializes state with axis.seq_ = seq;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 208 | * Exact values from the official | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | * Booster HandGrasp() example. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 210 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | axis.angle_ = 350; | Assignment / declaration | Sets or initializes state with axis.angle_ = 350;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 | axis.force_ = 400; | Assignment / declaration | Sets or initializes state with axis.force_ = 400;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 213 | axis.speed_ = 800; | Assignment / declaration | Sets or initializes state with axis.speed_ = 800;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | axes.push_back(axis); | Call, signature or argument list | Uses axes.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axes.push_back |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | client.ControlDexterousHand( | Call, signature or argument list | Uses client.ControlDexterousHand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ControlDexterousHand |
| 220 | axes, | Statement / continuation | Contributes axes, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | hand_index, | Statement / continuation | Contributes hand_index, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | booster::robot::b1:: | Statement / continuation | Contributes booster::robot::b1:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | BoosterHandType::kInspireHand); | Statement / continuation | Contributes BoosterHandType::kInspireHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | &lt;&lt; "ControlDexterousHand rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ControlDexterousHand rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 227 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 228 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | if (rc != 0) | Branch, loop or handler | Controls the following block with if (rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 231 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | &lt;&lt; "[REAL ACTION NOT ACCEPTED]" | JSX or markup | Contributes &lt;&lt; "[REAL ACTION NOT ACCEPTED]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | return 7; | Control transfer | Executes return 7; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 237 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | &lt;&lt; "[PASS] ControlDexterousHand accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] ControlDexterousHand accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 244 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f71f1fd5f9fe8f"></a>

#### 10.1198 Booster_T2/tools/booster_real_end_effector_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 97 lines.
- Role booster real end effector probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/b1/b1_loco_client.hpp>
    5  #include <booster/robot/channel/channel_factory.hpp>
    6  
    7  int main(int argc, char** argv)
    8  {
    9      if (argc < 2)
   10      {
   11          std::cout
   12              << "Usage:\n"
   13              << "  "
   14              << argv[0]
   15              << " <network_interface> [domain_id]\n";
   16  
   17          return 1;
   18      }
   19  
   20      const std::string interface =
   21          argv[1];
   22  
   23      const int domain_id =
   24          argc >= 3
   25              ? std::stoi(argv[2])
   26              : 0;
   27  
   28      std::cout
   29          << "============================================================\n"
   30          << " BOOSTER T2 END-EFFECTOR CAPABILITY PROBE\n"
   31          << " STATUS ONLY\n"
   32          << "============================================================\n"
   33          << "interface="
   34          << interface
   35          << "\n"
   36          << "domain_id="
   37          << domain_id
   38          << "\n"
   39          << "single_cartesian_supported_t2=false\n"
   40          << "dual_cartesian_supported_t2=false\n"
   41          << "cartesian_stop_supported_t2=false\n"
   42          << "gripper_t2=true\n"
   43          << "dexterous_hand_t2=true\n"
   44          << "commands_sent=0\n"
   45          << "low_cmd_used=false\n"
   46          << "joint_ctrl_used=false\n"
   47          << "arm_controller_used=false\n"
   48          << "============================================================"
   49          << std::endl;
   50  
   51      booster::robot::ChannelFactory::Instance()->Init(
   52          domain_id,
   53          interface);
   54  
   55      booster::robot::b1::B1LocoClient client;
   56  
   57      client.Init();
   58  
   59      if (!client.WaitForService(3000))
   60      {
   61          std::cout
   62              << "[REAL TEST NOT READY] "
   63              << "B1LocoClient service unavailable"
   64              << std::endl;
   65  
   66          return 2;
   67      }
   68  
   69      std::cout
   70          << "[PASS] B1LocoClient service available"
   71          << std::endl;
   72  
   73      /*
   74       * IMPORTANT:
   75       *
   76       * Section 21 intentionally does NOT call:
   77       *
   78       * MoveHandEndEffector()
   79       * MoveHandEndEffectorV2()
   80       * MoveDualHandEndEffector()
   81       * StopHandEndEffector()
   82       *
   83       * because the local SDK does not document
   84       * these Cartesian planner APIs as T2-supported.
   85       */
   86  
   87      std::cout
   88          << "[PASS] T2 Cartesian end-effector "
   89          << "commands intentionally blocked"
   90          << std::endl;
   91  
   92      std::cout
   93          << "[PASS] commands_sent=0"
   94          << std::endl;
   95  
   96      return 0;
   97  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 13 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 14 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; " &lt;network_interface&gt; [domain_id]\\n"; | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id]\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 26 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; " BOOSTER T2 END-EFFECTOR CAPABILITY PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 END-EFFECTOR CAPABILITY PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; " STATUS ONLY\\n" | JSX or markup | Contributes &lt;&lt; " STATUS ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; "single_cartesian_supported_t2=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "single_cartesian_supported_t2=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | &lt;&lt; "dual_cartesian_supported_t2=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "dual_cartesian_supported_t2=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; "cartesian_stop_supported_t2=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "cartesian_stop_supported_t2=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | &lt;&lt; "gripper_t2=true\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "gripper_t2=true\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; "dexterous_hand_t2=true\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "dexterous_hand_t2=true\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | &lt;&lt; "commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | &lt;&lt; "low_cmd_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_cmd_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; "arm_controller_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "arm_controller_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 52 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | * IMPORTANT: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | * Section 21 intentionally does NOT call: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | * MoveHandEndEffector() | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | * MoveHandEndEffectorV2() | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | * MoveDualHandEndEffector() | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | * StopHandEndEffector() | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | * because the local SDK does not document | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | * these Cartesian planner APIs as T2-supported. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | &lt;&lt; "[PASS] T2 Cartesian end-effector " | JSX or markup | Contributes &lt;&lt; "[PASS] T2 Cartesian end-effector " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; "commands intentionally blocked" | JSX or markup | Contributes &lt;&lt; "commands intentionally blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | &lt;&lt; "[PASS] commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "[PASS] commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0976e1c8560636"></a>

#### 10.1199 Booster_T2/tools/booster_real_extended_action_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 98 lines.
- Role booster real extended action probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/b1/b1_loco_api.hpp>
    5  #include <booster/robot/b1/b1_loco_client.hpp>
    6  #include <booster/robot/channel/channel_factory.hpp>
    7  
    8  int main(int argc, char** argv)
    9  {
   10      if (argc < 2)
   11      {
   12          std::cout
   13              << "Usage: "
   14              << argv[0]
   15              << " <iface> [domain_id]"
   16              << std::endl;
   17  
   18          return 1;
   19      }
   20  
   21      const std::string interface =
   22          argv[1];
   23  
   24      const int domain_id =
   25          argc >= 3
   26              ? std::stoi(argv[2])
   27              : 0;
   28  
   29      std::cout
   30          << "============================================================\n"
   31          << " BOOSTER T2 SECTION 24 REAL PROBE\n"
   32          << " READ-ONLY CAPABILITY VALIDATION\n"
   33          << "============================================================\n"
   34          << "interface=" << interface << "\n"
   35          << "domain_id=" << domain_id << "\n"
   36          << "commands_sent=0\n"
   37          << "load_custom_traj_called=false\n"
   38          << "activate_custom_traj_called=false\n"
   39          << "unload_custom_traj_called=false\n"
   40          << "record_trajectory_called=false\n"
   41          << "replay_trajectory_called=false\n"
   42          << "upper_body_custom_control_called=false\n"
   43          << "============================================================"
   44          << std::endl;
   45  
   46      booster::robot::ChannelFactory::Instance()->Init(
   47          domain_id,
   48          interface);
   49  
   50      booster::robot::b1::B1LocoClient client;
   51  
   52      client.Init();
   53  
   54      if (!client.WaitForService(3000))
   55      {
   56          std::cout
   57              << "[REAL TEST NOT READY] "
   58              << "B1LocoClient service unavailable"
   59              << std::endl;
   60  
   61          return 2;
   62      }
   63  
   64      std::cout
   65          << "[PASS] B1LocoClient service available"
   66          << std::endl;
   67  
   68      booster::robot::b1::
   69          GetTrainedTrajStatusResponse response;
   70  
   71      const int32_t rc =
   72          client.GetTrainedTrajStatus(response);
   73  
   74      std::cout
   75          << "GetTrainedTrajStatus rc="
   76          << rc
   77          << std::endl;
   78  
   79      if (rc != 0)
   80      {
   81          std::cout
   82              << "[REVIEW] trained trajectory status "
   83              << "query not accepted"
   84              << std::endl;
   85  
   86          return 3;
   87      }
   88  
   89      std::cout
   90          << "[PASS] GetTrainedTrajStatus read-only query"
   91          << std::endl;
   92  
   93      std::cout
   94          << "commands_sent=0"
   95          << std::endl;
   96  
   97      return 0;
   98  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 14 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; " &lt;iface&gt; [domain_id]" | JSX or markup | Contributes &lt;&lt; " &lt;iface&gt; [domain_id]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 27 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; " BOOSTER T2 SECTION 24 REAL PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 SECTION 24 REAL PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; " READ-ONLY CAPABILITY VALIDATION\\n" | JSX or markup | Contributes &lt;&lt; " READ-ONLY CAPABILITY VALIDATION\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;&lt; "commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; "load_custom_traj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "load_custom_traj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | &lt;&lt; "activate_custom_traj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "activate_custom_traj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; "unload_custom_traj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "unload_custom_traj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | &lt;&lt; "record_trajectory_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "record_trajectory_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; "replay_trajectory_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "replay_trajectory_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | &lt;&lt; "upper_body_custom_control_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "upper_body_custom_control_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 47 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | booster::robot::b1:: | Statement / continuation | Contributes booster::robot::b1:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | GetTrainedTrajStatusResponse response; | Statement / continuation | Contributes GetTrainedTrajStatusResponse response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | client.GetTrainedTrajStatus(response); | Call, signature or argument list | Uses client.GetTrainedTrajStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetTrainedTrajStatus |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | &lt;&lt; "GetTrainedTrajStatus rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetTrainedTrajStatus rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | if (rc != 0) | Branch, loop or handler | Controls the following block with if (rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "[REVIEW] trained trajectory status " | JSX or markup | Contributes &lt;&lt; "[REVIEW] trained trajectory status " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; "query not accepted" | JSX or markup | Contributes &lt;&lt; "query not accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | &lt;&lt; "[PASS] GetTrainedTrajStatus read-only query" | JSX or markup | Contributes &lt;&lt; "[PASS] GetTrainedTrajStatus read-only query" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | &lt;&lt; "commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-36f7f0bc6001c3"></a>

#### 10.1200 Booster_T2/tools/booster_real_gripper_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 269 lines.
- Role booster real gripper probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/b1/b1_api_const.hpp>
    5  #include <booster/robot/b1/b1_loco_api.hpp>
    6  #include <booster/robot/b1/b1_loco_client.hpp>
    7  #include <booster/robot/channel/channel_factory.hpp>
    8  
    9  int main(int argc, char** argv)
   10  {
   11      if (argc < 2)
   12      {
   13          std::cout
   14              << "Usage:\n"
   15              << "  "
   16              << argv[0]
   17              << " <iface> [domain_id]\n"
   18              << "\n"
   19              << "Status-only:\n"
   20              << "  "
   21              << argv[0]
   22              << " eth0 0\n"
   23              << "\n"
   24              << "Physical execution:\n"
   25              << "  "
   26              << argv[0]
   27              << " eth0 0 --execute "
   28              << "--compatible-gripper-confirmed "
   29              << "--side right "
   30              << "--position 500 "
   31              << "--force 200 "
   32              << "--speed 200\n";
   33  
   34          return 1;
   35      }
   36  
   37      const std::string interface =
   38          argv[1];
   39  
   40      const int domain_id =
   41          argc >= 3
   42              ? std::stoi(argv[2])
   43              : 0;
   44  
   45      bool execute = false;
   46      bool compatible_confirmed = false;
   47  
   48      std::string side = "right";
   49  
   50      int position = 500;
   51      int force = 200;
   52      int speed = 200;
   53  
   54      for (int i = 1; i < argc; ++i)
   55      {
   56          const std::string arg =
   57              argv[i];
   58  
   59          if (arg == "--execute")
   60          {
   61              execute = true;
   62          }
   63          else if (
   64              arg ==
   65              "--compatible-gripper-confirmed")
   66          {
   67              compatible_confirmed = true;
   68          }
   69          else if (
   70              arg == "--side" &&
   71              i + 1 < argc)
   72          {
   73              side = argv[++i];
   74          }
   75          else if (
   76              arg == "--position" &&
   77              i + 1 < argc)
   78          {
   79              position =
   80                  std::stoi(argv[++i]);
   81          }
   82          else if (
   83              arg == "--force" &&
   84              i + 1 < argc)
   85          {
   86              force =
   87                  std::stoi(argv[++i]);
   88          }
   89          else if (
   90              arg == "--speed" &&
   91              i + 1 < argc)
   92          {
   93              speed =
   94                  std::stoi(argv[++i]);
   95          }
   96      }
   97  
   98      if (
   99          position < 0 ||
  100          position > 1000 ||
  101          force < 50 ||
  102          force > 1000 ||
  103          speed < 1 ||
  104          speed > 1000)
  105      {
  106          std::cerr
  107              << "[BLOCKED] Invalid gripper "
  108              << "scaled parameters"
  109              << std::endl;
  110  
  111          return 3;
  112      }
  113  
  114      std::cout
  115          << "============================================================\n"
  116          << " BOOSTER T2 REAL GRIPPER PROBE\n"
  117          << " OFFICIAL ControlGripper RPC ONLY\n"
  118          << "============================================================\n"
  119          << "interface=" << interface << "\n"
  120          << "domain_id=" << domain_id << "\n"
  121          << "execute=" << (execute ? "true" : "false") << "\n"
  122          << "side=" << side << "\n"
  123          << "position=" << position << "\n"
  124          << "force=" << force << "\n"
  125          << "speed=" << speed << "\n"
  126          << "low_cmd_used=false\n"
  127          << "joint_ctrl_used=false\n"
  128          << "arm_controller_used=false\n"
  129          << "direct_motor_command=false\n"
  130          << "============================================================"
  131          << std::endl;
  132  
  133      booster::robot::ChannelFactory::Instance()->Init(
  134          domain_id,
  135          interface);
  136  
  137      booster::robot::b1::B1LocoClient client;
  138  
  139      client.Init();
  140  
  141      if (!client.WaitForService(3000))
  142      {
  143          std::cout
  144              << "[REAL TEST NOT READY] "
  145              << "B1LocoClient service unavailable"
  146              << std::endl;
  147  
  148          return 2;
  149      }
  150  
  151      std::cout
  152          << "[PASS] B1LocoClient service available"
  153          << std::endl;
  154  
  155      booster::robot::b1::DeviceInfo hands_info;
  156  
  157      const int32_t hands_rc =
  158          client.GetHands(hands_info);
  159  
  160      std::cout
  161          << "GetHands rc="
  162          << hands_rc
  163          << std::endl;
  164  
  165      if (hands_rc != 0)
  166      {
  167          std::cout
  168              << "[BLOCKED] Unable to obtain "
  169              << "installed hand catalog"
  170              << std::endl;
  171  
  172          return 4;
  173      }
  174  
  175      booster::robot::b1::GetModeResponse mode;
  176  
  177      const int32_t mode_rc =
  178          client.GetMode(mode);
  179  
  180      std::cout
  181          << "GetMode rc="
  182          << mode_rc
  183          << std::endl;
  184  
  185      if (mode_rc != 0)
  186      {
  187          std::cout
  188              << "[BLOCKED] Robot mode query failed"
  189              << std::endl;
  190  
  191          return 5;
  192      }
  193  
  194      if (!execute)
  195      {
  196          std::cout
  197              << "[PASS] status-only probe"
  198              << std::endl;
  199  
  200          std::cout
  201              << "[PASS] ControlGripper not sent"
  202              << std::endl;
  203  
  204          return 0;
  205      }
  206  
  207      if (!compatible_confirmed)
  208      {
  209          std::cout
  210              << "[BLOCKED] Physical execution requires "
  211              << "--compatible-gripper-confirmed"
  212              << std::endl;
  213  
  214          return 6;
  215      }
  216  
  217      booster::robot::b1::HandIndex hand_index;
  218  
  219      if (side == "left")
  220      {
  221          hand_index =
  222              booster::robot::b1::kLeftHand;
  223      }
  224      else if (side == "right")
  225      {
  226          hand_index =
  227              booster::robot::b1::kRightHand;
  228      }
  229      else
  230      {
  231          std::cerr
  232              << "[BLOCKED] side must be left or right"
  233              << std::endl;
  234  
  235          return 7;
  236      }
  237  
  238      booster::robot::b1::GripperMotionParameter motion(
  239          position,
  240          force,
  241          speed);
  242  
  243      const int32_t rc =
  244          client.ControlGripper(
  245              motion,
  246              booster::robot::b1::
  247                  GripperControlMode::kPosition,
  248              hand_index);
  249  
  250      std::cout
  251          << "ControlGripper rc="
  252          << rc
  253          << std::endl;
  254  
  255      if (rc != 0)
  256      {
  257          std::cout
  258              << "[REAL ACTION NOT ACCEPTED]"
  259              << std::endl;
  260  
  261          return 8;
  262      }
  263  
  264      std::cout
  265          << "[PASS] ControlGripper request accepted"
  266          << std::endl;
  267  
  268      return 0;
  269  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; " &lt;iface&gt; [domain_id]\\n" | JSX or markup | Contributes &lt;&lt; " &lt;iface&gt; [domain_id]\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 | &lt;&lt; "Status-only:\\n" | JSX or markup | Contributes &lt;&lt; "Status-only:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; " eth0 0\\n" | JSX or markup | Contributes &lt;&lt; " eth0 0\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "Physical execution:\\n" | JSX or markup | Contributes &lt;&lt; "Physical execution:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; " eth0 0 --execute " | JSX or markup | Contributes &lt;&lt; " eth0 0 --execute " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "--compatible-gripper-confirmed " | JSX or markup | Contributes &lt;&lt; "--compatible-gripper-confirmed " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; "--side right " | JSX or markup | Contributes &lt;&lt; "--side right " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; "--position 500 " | JSX or markup | Contributes &lt;&lt; "--position 500 " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; "--force 200 " | JSX or markup | Contributes &lt;&lt; "--force 200 " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "--speed 200\\n"; | JSX or markup | Contributes &lt;&lt; "--speed 200\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 43 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | bool compatible_confirmed = false; | Assignment / declaration | Sets or initializes state with bool compatible_confirmed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | std::string side = "right"; | Assignment / declaration | Sets or initializes state with std::string side = "right";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | int position = 500; | Assignment / declaration | Sets or initializes state with int position = 500;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | int force = 200; | Assignment / declaration | Sets or initializes state with int force = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | int speed = 200; | Assignment / declaration | Sets or initializes state with int speed = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | if (arg == "--execute") | Branch, loop or handler | Controls the following block with if (arg == "--execute"). | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | arg == | Statement / continuation | Contributes arg == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "--compatible-gripper-confirmed") | Statement / continuation | Contributes "--compatible-gripper-confirmed") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | compatible_confirmed = true; | Assignment / declaration | Sets or initializes state with compatible_confirmed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 70 | arg == "--side" && | Statement / continuation | Contributes arg == "--side" && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | i + 1 &lt; argc) | Statement / continuation | Contributes i + 1 &lt; argc) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | side = argv[++i]; | Assignment / declaration | Sets or initializes state with side = argv[++i];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 76 | arg == "--position" && | Statement / continuation | Contributes arg == "--position" && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | i + 1 &lt; argc) | Statement / continuation | Contributes i + 1 &lt; argc) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | position = | Statement / continuation | Contributes position = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | std::stoi(argv[++i]); | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | arg == "--force" && | Statement / continuation | Contributes arg == "--force" && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | i + 1 &lt; argc) | Statement / continuation | Contributes i + 1 &lt; argc) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | force = | Statement / continuation | Contributes force = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | std::stoi(argv[++i]); | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 90 | arg == "--speed" && | Statement / continuation | Contributes arg == "--speed" && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | i + 1 &lt; argc) | Statement / continuation | Contributes i + 1 &lt; argc) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | speed = | Statement / continuation | Contributes speed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | std::stoi(argv[++i]); | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | position &lt; 0 \|\| | Statement / continuation | Contributes position &lt; 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | position &gt; 1000 \|\| | Statement / continuation | Contributes position &gt; 1000 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | force &lt; 50 \|\| | Statement / continuation | Contributes force &lt; 50 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | force &gt; 1000 \|\| | Statement / continuation | Contributes force &gt; 1000 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | speed &lt; 1 \|\| | Statement / continuation | Contributes speed &lt; 1 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | speed &gt; 1000) | Statement / continuation | Contributes speed &gt; 1000) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | &lt;&lt; "[BLOCKED] Invalid gripper " | JSX or markup | Contributes &lt;&lt; "[BLOCKED] Invalid gripper " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; "scaled parameters" | JSX or markup | Contributes &lt;&lt; "scaled parameters" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; " BOOSTER T2 REAL GRIPPER PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL GRIPPER PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; " OFFICIAL ControlGripper RPC ONLY\\n" | JSX or markup | Contributes &lt;&lt; " OFFICIAL ControlGripper RPC ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | &lt;&lt; "execute=" &lt;&lt; (execute ? "true" : "false") &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=" &lt;&lt; (execute ? "true" : "false") &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | &lt;&lt; "side=" &lt;&lt; side &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "side=" &lt;&lt; side &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | &lt;&lt; "position=" &lt;&lt; position &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "position=" &lt;&lt; position &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | &lt;&lt; "force=" &lt;&lt; force &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "force=" &lt;&lt; force &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | &lt;&lt; "speed=" &lt;&lt; speed &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "speed=" &lt;&lt; speed &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 | &lt;&lt; "low_cmd_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_cmd_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 127 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 | &lt;&lt; "arm_controller_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "arm_controller_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 | &lt;&lt; "direct_motor_command=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "direct_motor_command=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 130 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 134 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 142 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | booster::robot::b1::DeviceInfo hands_info; | Statement / continuation | Contributes booster::robot::b1::DeviceInfo hands_info; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | const int32_t hands_rc = | Statement / continuation | Contributes const int32_t hands_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | client.GetHands(hands_info); | Call, signature or argument list | Uses client.GetHands in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetHands |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | &lt;&lt; "GetHands rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetHands rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 162 | &lt;&lt; hands_rc | JSX or markup | Contributes &lt;&lt; hands_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 163 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | if (hands_rc != 0) | Branch, loop or handler | Controls the following block with if (hands_rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 166 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | &lt;&lt; "[BLOCKED] Unable to obtain " | JSX or markup | Contributes &lt;&lt; "[BLOCKED] Unable to obtain " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 | &lt;&lt; "installed hand catalog" | JSX or markup | Contributes &lt;&lt; "installed hand catalog" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 173 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | client.GetMode(mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | &lt;&lt; "GetMode rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetMode rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 182 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 183 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | if (mode_rc != 0) | Branch, loop or handler | Controls the following block with if (mode_rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | &lt;&lt; "[BLOCKED] Robot mode query failed" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] Robot mode query failed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 189 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | return 5; | Control transfer | Executes return 5; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 192 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 195 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | &lt;&lt; "[PASS] status-only probe" | JSX or markup | Contributes &lt;&lt; "[PASS] status-only probe" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | &lt;&lt; "[PASS] ControlGripper not sent" | JSX or markup | Contributes &lt;&lt; "[PASS] ControlGripper not sent" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 205 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | if (!compatible_confirmed) | Branch, loop or handler | Controls the following block with if (!compatible_confirmed). | Can change which calls and state updates execute. | Enclosing implementation |
| 208 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | &lt;&lt; "[BLOCKED] Physical execution requires " | JSX or markup | Contributes &lt;&lt; "[BLOCKED] Physical execution requires " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 211 | &lt;&lt; "--compatible-gripper-confirmed" | JSX or markup | Contributes &lt;&lt; "--compatible-gripper-confirmed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | return 6; | Control transfer | Executes return 6; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 215 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | booster::robot::b1::HandIndex hand_index; | Statement / continuation | Contributes booster::robot::b1::HandIndex hand_index; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | if (side == "left") | Branch, loop or handler | Controls the following block with if (side == "left"). | Can change which calls and state updates execute. | Enclosing implementation |
| 220 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 | hand_index = | Statement / continuation | Contributes hand_index = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | booster::robot::b1::kLeftHand; | Statement / continuation | Contributes booster::robot::b1::kLeftHand; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | else if (side == "right") | Branch, loop or handler | Controls the following block with else if (side == "right"). | Can change which calls and state updates execute. | Enclosing implementation |
| 225 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | hand_index = | Statement / continuation | Contributes hand_index = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | booster::robot::b1::kRightHand; | Statement / continuation | Contributes booster::robot::b1::kRightHand; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 230 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | &lt;&lt; "[BLOCKED] side must be left or right" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] side must be left or right" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | return 7; | Control transfer | Executes return 7; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | booster::robot::b1::GripperMotionParameter motion( | Call, signature or argument list | Uses motion in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | motion |
| 239 | position, | Statement / continuation | Contributes position, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | force, | Statement / continuation | Contributes force, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | speed); | Statement / continuation | Contributes speed); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | client.ControlGripper( | Call, signature or argument list | Uses client.ControlGripper in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ControlGripper |
| 245 | motion, | Statement / continuation | Contributes motion, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | booster::robot::b1:: | Statement / continuation | Contributes booster::robot::b1:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | GripperControlMode::kPosition, | Statement / continuation | Contributes GripperControlMode::kPosition, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | hand_index); | Statement / continuation | Contributes hand_index); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | &lt;&lt; "ControlGripper rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ControlGripper rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 252 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | if (rc != 0) | Branch, loop or handler | Controls the following block with if (rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 256 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | &lt;&lt; "[REAL ACTION NOT ACCEPTED]" | JSX or markup | Contributes &lt;&lt; "[REAL ACTION NOT ACCEPTED]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 259 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | return 8; | Control transfer | Executes return 8; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 262 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | &lt;&lt; "[PASS] ControlGripper request accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] ControlGripper request accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 266 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 269 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6837e0606af7c7"></a>

#### 10.1201 Booster_T2/tools/booster_real_head_control_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 264 lines.
- Role booster real head control probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <chrono>
    2  #include <cstdlib>
    3  #include <iostream>
    4  #include <string>
    5  #include <thread>
    6  
    7  #include <booster/robot/b1/b1_loco_client.hpp>
    8  #include <booster/robot/channel/channel_factory.hpp>
    9  #include <booster/robot/rpc/error.hpp>
   10  
   11  namespace {
   12  
   13  bool RpcOk(int32_t code)
   14  {
   15      return
   16          code ==
   17          booster::robot::kRpcStatusCodeSuccess;
   18  }
   19  
   20  }  // namespace
   21  
   22  int main(int argc, char** argv)
   23  {
   24      if (argc < 2)
   25      {
   26          std::cout
   27              << "Usage:\n"
   28              << "  "
   29              << argv[0]
   30              << " <network_interface> [domain_id] [--execute]\n\n"
   31              << "Default:\n"
   32              << "  service/status only\n\n"
   33              << "Physical head motion:\n"
   34              << "  add --execute\n";
   35  
   36          return 1;
   37      }
   38  
   39      const std::string interface =
   40          argv[1];
   41  
   42      const int domain_id =
   43          argc >= 3
   44              ? std::atoi(argv[2])
   45              : 0;
   46  
   47      bool execute = false;
   48  
   49      for (int i = 3; i < argc; ++i)
   50      {
   51          if (
   52              std::string(argv[i]) ==
   53              "--execute")
   54          {
   55              execute = true;
   56          }
   57      }
   58  
   59      /*
   60       * Application development-test targets only.
   61       *
   62       * They are intentionally small and are NOT claimed
   63       * to be T2 mechanical limits.
   64       */
   65      constexpr float kTestPitch =
   66          0.10F;
   67  
   68      constexpr float kTestYaw =
   69          0.15F;
   70  
   71      constexpr int kMoveTimeMs =
   72          1000;
   73  
   74      std::cout
   75          << "============================================================\n"
   76          << " BOOSTER T2 REAL HEAD CONTROL PROBE\n"
   77          << "============================================================\n"
   78          << "interface="
   79          << interface
   80          << "\n"
   81          << "domain_id="
   82          << domain_id
   83          << "\n"
   84          << "execute="
   85          << execute
   86          << "\n"
   87          << "test_pitch_rad="
   88          << kTestPitch
   89          << "\n"
   90          << "test_yaw_rad="
   91          << kTestYaw
   92          << "\n"
   93          << "test_time_ms="
   94          << kMoveTimeMs
   95          << "\n"
   96          << "t2_head_support_physical_validation=pending\n"
   97          << "zero_angle_physical_reference_validation=pending\n"
   98          << "hardware_head_limits=unknown_from_current_inspection\n"
   99          << "low_level_publishers=0\n"
  100          << "joint_ctrl_used=false\n"
  101          << "custom_head_controller=false\n"
  102          << "============================================================"
  103          << std::endl;
  104  
  105      booster::robot::ChannelFactory::Instance()->Init(
  106          domain_id,
  107          interface);
  108  
  109      booster::robot::b1::B1LocoClient client;
  110  
  111      client.Init();
  112  
  113      std::cout
  114          << "Waiting for Loco service..."
  115          << std::endl;
  116  
  117      if (!client.WaitForService(3000))
  118      {
  119          std::cout
  120              << "[REAL TEST NOT READY] "
  121              << "B1LocoClient service unavailable"
  122              << std::endl;
  123  
  124          return 2;
  125      }
  126  
  127      std::cout
  128          << "[PASS] B1LocoClient service available"
  129          << std::endl;
  130  
  131      booster::robot::b1::GetModeResponse mode;
  132  
  133      const int32_t mode_rc =
  134          client.GetMode(mode);
  135  
  136      std::cout
  137          << "get_mode_rpc_code="
  138          << mode_rc
  139          << std::endl;
  140  
  141      if (RpcOk(mode_rc))
  142      {
  143          std::cout
  144              << "current_mode="
  145              << static_cast<int>(
  146                     mode.mode_)
  147              << std::endl;
  148      }
  149  
  150      if (!execute)
  151      {
  152          std::cout
  153              << "[PASS] REAL DRY-RUN"
  154              << std::endl;
  155  
  156          std::cout
  157              << "head_commands_sent=0"
  158              << std::endl;
  159  
  160          return 0;
  161      }
  162  
  163      std::cout
  164          << "============================================================"
  165          << std::endl;
  166  
  167      std::cout
  168          << " PHYSICAL HEAD TEST ENABLED"
  169          << std::endl;
  170  
  171      std::cout
  172          << "============================================================"
  173          << std::endl;
  174  
  175      /*
  176       * No mode switch is performed here.
  177       *
  178       * Current local inspection did not establish a required
  179       * robot mode for RotateHeadWithTime().
  180       */
  181      std::cout
  182          << "Step 1: RotateHeadWithTime(test target)"
  183          << std::endl;
  184  
  185      const int32_t test_rc =
  186          client.RotateHeadWithTime(
  187              kTestPitch,
  188              kTestYaw,
  189              kMoveTimeMs);
  190  
  191      std::cout
  192          << "test_head_rpc_code="
  193          << test_rc
  194          << std::endl;
  195  
  196      if (!RpcOk(test_rc))
  197      {
  198          std::cerr
  199              << "[FAIL] RotateHeadWithTime test target"
  200              << std::endl;
  201  
  202          return 3;
  203      }
  204  
  205      std::this_thread::sleep_for(
  206          std::chrono::milliseconds(
  207              kMoveTimeMs + 500));
  208  
  209      /*
  210       * Command zero angles.
  211       *
  212       * We do NOT label this physically "center" until the
  213       * actual T2 zero-angle reference is observed.
  214       */
  215      std::cout
  216          << "Step 2: RotateHeadWithTime(0,0)"
  217          << std::endl;
  218  
  219      const int32_t zero_rc =
  220          client.RotateHeadWithTime(
  221              0.0F,
  222              0.0F,
  223              kMoveTimeMs);
  224  
  225      std::cout
  226          << "zero_angle_rpc_code="
  227          << zero_rc
  228          << std::endl;
  229  
  230      if (!RpcOk(zero_rc))
  231      {
  232          std::cerr
  233              << "[FAIL] zero-angle head command"
  234              << std::endl;
  235  
  236          return 4;
  237      }
  238  
  239      std::this_thread::sleep_for(
  240          std::chrono::milliseconds(
  241              kMoveTimeMs + 500));
  242  
  243      std::cout
  244          << "[PASS] test head target accepted"
  245          << std::endl;
  246  
  247      std::cout
  248          << "[PASS] zero-angle command accepted"
  249          << std::endl;
  250  
  251      std::cout
  252          << "[IMPORTANT] Verify physical pitch/yaw directions."
  253          << std::endl;
  254  
  255      std::cout
  256          << "[IMPORTANT] Verify physical zero-angle reference."
  257          << std::endl;
  258  
  259      std::cout
  260          << "[PASS] Section 18 real API path"
  261          << std::endl;
  262  
  263      return 0;
  264  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;cstdlib&gt; | Preprocessor directive | Applies #include &lt;cstdlib&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;booster/robot/rpc/error.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/error.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | bool RpcOk(int32_t code) | Call, signature or argument list | Uses RpcOk in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RpcOk |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | code == | Statement / continuation | Contributes code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | booster::robot::kRpcStatusCodeSuccess; | Statement / continuation | Contributes booster::robot::kRpcStatusCodeSuccess; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; "Default:\\n" | JSX or markup | Contributes &lt;&lt; "Default:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "  service/status only\\n\\n" | JSX or markup | Contributes &lt;&lt; " service/status only\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; "Physical head motion:\\n" | JSX or markup | Contributes &lt;&lt; "Physical head motion:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "  add --execute\\n"; | JSX or markup | Contributes &lt;&lt; " add --execute\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | ? std::atoi(argv[2]) | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 45 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | for (int i = 3; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 3; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 53 | "--execute") | Statement / continuation | Contributes "--execute") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | * Application development-test targets only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | * They are intentionally small and are NOT claimed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | * to be T2 mechanical limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | constexpr float kTestPitch = | Statement / continuation | Contributes constexpr float kTestPitch = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | 0.10F; | Statement / continuation | Contributes 0.10F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | constexpr float kTestYaw = | Statement / continuation | Contributes constexpr float kTestYaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | 0.15F; | Statement / continuation | Contributes 0.15F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | constexpr int kMoveTimeMs = | Statement / continuation | Contributes constexpr int kMoveTimeMs = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | &lt;&lt; " BOOSTER T2 REAL HEAD CONTROL PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL HEAD CONTROL PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; "execute=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | &lt;&lt; execute | JSX or markup | Contributes &lt;&lt; execute to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; "test_pitch_rad=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_pitch_rad=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | &lt;&lt; kTestPitch | JSX or markup | Contributes &lt;&lt; kTestPitch to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "test_yaw_rad=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_yaw_rad=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | &lt;&lt; kTestYaw | JSX or markup | Contributes &lt;&lt; kTestYaw to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; "test_time_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_time_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | &lt;&lt; kMoveTimeMs | JSX or markup | Contributes &lt;&lt; kMoveTimeMs to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; "t2_head_support_physical_validation=pending\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "t2_head_support_physical_validation=pending\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | &lt;&lt; "zero_angle_physical_reference_validation=pending\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "zero_angle_physical_reference_validation=pending\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | &lt;&lt; "hardware_head_limits=unknown_from_current_inspection\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hardware_head_limits=unknown_from_current_inspection\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | &lt;&lt; "low_level_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | &lt;&lt; "custom_head_controller=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_head_controller=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 106 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | &lt;&lt; "Waiting for Loco service..." | JSX or markup | Contributes &lt;&lt; "Waiting for Loco service..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | client.GetMode(mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | &lt;&lt; "get_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "get_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 138 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | if (RpcOk(mode_rc)) | Branch, loop or handler | Controls the following block with if (RpcOk(mode_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 142 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | &lt;&lt; "current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 145 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 146 | mode.mode_) | Statement / continuation | Contributes mode.mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | &lt;&lt; "[PASS] REAL DRY-RUN" | JSX or markup | Contributes &lt;&lt; "[PASS] REAL DRY-RUN" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | &lt;&lt; "head_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "head_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 158 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | &lt;&lt; " PHYSICAL HEAD TEST ENABLED" | JSX or markup | Contributes &lt;&lt; " PHYSICAL HEAD TEST ENABLED" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | * No mode switch is performed here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | * Current local inspection did not establish a required | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | * robot mode for RotateHeadWithTime(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 181 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | &lt;&lt; "Step 1: RotateHeadWithTime(test target)" | Call, signature or argument list | Uses RotateHeadWithTime in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RotateHeadWithTime |
| 183 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | const int32_t test_rc = | Statement / continuation | Contributes const int32_t test_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | client.RotateHeadWithTime( | Call, signature or argument list | Uses client.RotateHeadWithTime in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.RotateHeadWithTime |
| 187 | kTestPitch, | Statement / continuation | Contributes kTestPitch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | kTestYaw, | Statement / continuation | Contributes kTestYaw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | kMoveTimeMs); | Statement / continuation | Contributes kMoveTimeMs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | &lt;&lt; "test_head_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_head_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 193 | &lt;&lt; test_rc | JSX or markup | Contributes &lt;&lt; test_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | if (!RpcOk(test_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(test_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 197 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | &lt;&lt; "[FAIL] RotateHeadWithTime test target" | JSX or markup | Contributes &lt;&lt; "[FAIL] RotateHeadWithTime test target" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 203 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 206 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 207 | kMoveTimeMs + 500)); | Statement / continuation | Contributes kMoveTimeMs + 500)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 210 | * Command zero angles. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | * We do NOT label this physically "center" until the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 213 | * actual T2 zero-angle reference is observed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 214 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 215 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | &lt;&lt; "Step 2: RotateHeadWithTime(0,0)" | Call, signature or argument list | Uses RotateHeadWithTime in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RotateHeadWithTime |
| 217 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | const int32_t zero_rc = | Statement / continuation | Contributes const int32_t zero_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | client.RotateHeadWithTime( | Call, signature or argument list | Uses client.RotateHeadWithTime in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.RotateHeadWithTime |
| 221 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | kMoveTimeMs); | Statement / continuation | Contributes kMoveTimeMs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | &lt;&lt; "zero_angle_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "zero_angle_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 227 | &lt;&lt; zero_rc | JSX or markup | Contributes &lt;&lt; zero_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 228 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | if (!RpcOk(zero_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(zero_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 231 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | &lt;&lt; "[FAIL] zero-angle head command" | JSX or markup | Contributes &lt;&lt; "[FAIL] zero-angle head command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 237 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 240 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 241 | kMoveTimeMs + 500)); | Statement / continuation | Contributes kMoveTimeMs + 500)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | &lt;&lt; "[PASS] test head target accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] test head target accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | &lt;&lt; "[PASS] zero-angle command accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] zero-angle command accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 249 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | &lt;&lt; "[IMPORTANT] Verify physical pitch/yaw directions." | JSX or markup | Contributes &lt;&lt; "[IMPORTANT] Verify physical pitch/yaw directions." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | &lt;&lt; "[IMPORTANT] Verify physical zero-angle reference." | JSX or markup | Contributes &lt;&lt; "[IMPORTANT] Verify physical zero-angle reference." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 257 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | &lt;&lt; "[PASS] Section 18 real API path" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 18 real API path" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 264 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-764b4126c366d7"></a>

#### 10.1202 Booster_T2/tools/booster_real_imu_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 458 lines.
- Role booster real imu probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <atomic>
    2  #include <chrono>
    3  #include <cmath>
    4  #include <csignal>
    5  #include <cstdlib>
    6  #include <iomanip>
    7  #include <iostream>
    8  #include <mutex>
    9  #include <string>
   10  #include <thread>
   11  
   12  #include <booster/robot/channel/channel_factory.hpp>
   13  #include <booster/robot/channel/channel_subscriber.hpp>
   14  #include <booster/idl/b1/LowState.h>
   15  
   16  namespace {
   17  
   18  using booster::robot::ChannelFactory;
   19  using booster::robot::ChannelSubscriber;
   20  using booster_interface::msg::LowState;
   21  
   22  constexpr const char* kTopic =
   23      "rt/low_state";
   24  
   25  std::atomic<bool> g_running{true};
   26  
   27  std::atomic<uint64_t> g_count{0};
   28  
   29  std::mutex g_mutex;
   30  
   31  bool g_have_sample = false;
   32  
   33  double g_rpy[3] =
   34  {
   35      0.0, 0.0, 0.0
   36  };
   37  
   38  double g_gyro[3] =
   39  {
   40      0.0, 0.0, 0.0
   41  };
   42  
   43  double g_acc[3] =
   44  {
   45      0.0, 0.0, 0.0
   46  };
   47  
   48  double norm3(
   49      const double v[3])
   50  {
   51      return std::sqrt(
   52          v[0] * v[0] +
   53          v[1] * v[1] +
   54          v[2] * v[2]);
   55  }
   56  
   57  bool finite3(
   58      const double v[3])
   59  {
   60      return
   61          std::isfinite(v[0]) &&
   62          std::isfinite(v[1]) &&
   63          std::isfinite(v[2]);
   64  }
   65  
   66  void SignalHandler(int)
   67  {
   68      g_running = false;
   69  }
   70  
   71  void Handler(const void* msg)
   72  {
   73      if (msg == nullptr)
   74      {
   75          return;
   76      }
   77  
   78      const auto* low_state =
   79          static_cast<const LowState*>(
   80              msg);
   81  
   82      const auto& imu =
   83          low_state->imu_state();
   84  
   85      {
   86          std::lock_guard<std::mutex> lock(
   87              g_mutex);
   88  
   89          g_rpy[0] =
   90              imu.rpy()[0];
   91  
   92          g_rpy[1] =
   93              imu.rpy()[1];
   94  
   95          g_rpy[2] =
   96              imu.rpy()[2];
   97  
   98          g_gyro[0] =
   99              imu.gyro()[0];
  100  
  101          g_gyro[1] =
  102              imu.gyro()[1];
  103  
  104          g_gyro[2] =
  105              imu.gyro()[2];
  106  
  107          g_acc[0] =
  108              imu.acc()[0];
  109  
  110          g_acc[1] =
  111              imu.acc()[1];
  112  
  113          g_acc[2] =
  114              imu.acc()[2];
  115  
  116          g_have_sample = true;
  117      }
  118  
  119      ++g_count;
  120  }
  121  
  122  void PrintUsage(
  123      const char* executable)
  124  {
  125      std::cout
  126          << "Usage:\n"
  127          << "  "
  128          << executable
  129          << " <network_interface> [domain_id] [duration_seconds]\n\n"
  130  
  131          << "Example:\n"
  132          << "  "
  133          << executable
  134          << " eth0 0 10\n";
  135  }
  136  
  137  }  // namespace
  138  
  139  int main(
  140      int argc,
  141      char** argv)
  142  {
  143      if (argc < 2)
  144      {
  145          PrintUsage(argv[0]);
  146  
  147          return 1;
  148      }
  149  
  150      std::signal(
  151          SIGINT,
  152          SignalHandler);
  153  
  154      std::signal(
  155          SIGTERM,
  156          SignalHandler);
  157  
  158      const std::string network_interface =
  159          argv[1];
  160  
  161      int domain_id = 0;
  162  
  163      if (argc >= 3)
  164      {
  165          domain_id =
  166              std::atoi(argv[2]);
  167      }
  168  
  169      int duration_seconds = 10;
  170  
  171      if (argc >= 4)
  172      {
  173          duration_seconds =
  174              std::atoi(argv[3]);
  175      }
  176  
  177      if (network_interface.empty())
  178      {
  179          std::cerr
  180              << "[FAIL] empty network interface"
  181              << std::endl;
  182  
  183          return 1;
  184      }
  185  
  186      if (duration_seconds <= 0)
  187      {
  188          std::cerr
  189              << "[FAIL] duration must be > 0"
  190              << std::endl;
  191  
  192          return 1;
  193      }
  194  
  195      std::cout
  196          << "============================================================\n"
  197          << " BOOSTER T2 REAL IMU PROBE\n"
  198          << " READ ONLY\n"
  199          << "============================================================\n"
  200          << "topic="
  201          << kTopic
  202          << "\n"
  203          << "network_interface="
  204          << network_interface
  205          << "\n"
  206          << "domain_id="
  207          << domain_id
  208          << "\n"
  209          << "duration_seconds="
  210          << duration_seconds
  211          << "\n"
  212          << "publishers_created=0\n"
  213          << "LowCmd_sent=false\n"
  214          << "============================================================"
  215          << std::endl;
  216  
  217      ChannelFactory::Instance()->Init(
  218          domain_id,
  219          network_interface);
  220  
  221      ChannelSubscriber<LowState> subscriber(
  222          kTopic,
  223          Handler);
  224  
  225      subscriber.InitChannel();
  226  
  227      std::this_thread::sleep_for(
  228          std::chrono::seconds(1));
  229  
  230      const auto matched =
  231          subscriber.GetMatchedPublicationsCount();
  232  
  233      std::cout
  234          << "matched_writers="
  235          << matched
  236          << std::endl;
  237  
  238      const auto start =
  239          std::chrono::steady_clock::now();
  240  
  241      std::cout
  242          << "Collecting IMU data..."
  243          << std::endl;
  244  
  245      while (g_running)
  246      {
  247          const auto now =
  248              std::chrono::steady_clock::now();
  249  
  250          const double elapsed =
  251              std::chrono::duration<double>(
  252                  now - start).count();
  253  
  254          if (
  255              elapsed >=
  256              static_cast<double>(
  257                  duration_seconds))
  258          {
  259              break;
  260          }
  261  
  262          std::this_thread::sleep_for(
  263              std::chrono::milliseconds(100));
  264      }
  265  
  266      const auto end =
  267          std::chrono::steady_clock::now();
  268  
  269      const double elapsed =
  270          std::chrono::duration<double>(
  271              end - start).count();
  272  
  273      const uint64_t count =
  274          g_count.load();
  275  
  276      const double rate =
  277          elapsed > 0.0
  278              ? static_cast<double>(
  279                    count) /
  280                    elapsed
  281              : 0.0;
  282  
  283      std::cout
  284          << std::fixed
  285          << std::setprecision(6);
  286  
  287      std::cout
  288          << "============================================================"
  289          << std::endl;
  290  
  291      std::cout
  292          << " IMU RESULT"
  293          << std::endl;
  294  
  295      std::cout
  296          << "============================================================"
  297          << std::endl;
  298  
  299      std::cout
  300          << "interrupted="
  301          << (!g_running)
  302          << std::endl;
  303  
  304      std::cout
  305          << "message_count="
  306          << count
  307          << std::endl;
  308  
  309      std::cout
  310          << "rate_hz="
  311          << rate
  312          << std::endl;
  313  
  314      std::cout
  315          << "message_received="
  316          << g_have_sample
  317          << std::endl;
  318  
  319      bool finite = false;
  320  
  321      double gyro_norm = 0.0;
  322  
  323      double acc_norm = 0.0;
  324  
  325      {
  326          std::lock_guard<std::mutex> lock(
  327              g_mutex);
  328  
  329          if (g_have_sample)
  330          {
  331              std::cout
  332                  << "rpy="
  333                  << g_rpy[0]
  334                  << ","
  335                  << g_rpy[1]
  336                  << ","
  337                  << g_rpy[2]
  338                  << std::endl;
  339  
  340              std::cout
  341                  << "gyro="
  342                  << g_gyro[0]
  343                  << ","
  344                  << g_gyro[1]
  345                  << ","
  346                  << g_gyro[2]
  347                  << std::endl;
  348  
  349              std::cout
  350                  << "acc="
  351                  << g_acc[0]
  352                  << ","
  353                  << g_acc[1]
  354                  << ","
  355                  << g_acc[2]
  356                  << std::endl;
  357  
  358              finite =
  359                  finite3(g_rpy) &&
  360                  finite3(g_gyro) &&
  361                  finite3(g_acc);
  362  
  363              gyro_norm =
  364                  norm3(g_gyro);
  365  
  366              acc_norm =
  367                  norm3(g_acc);
  368  
  369              std::cout
  370                  << "finite="
  371                  << finite
  372                  << std::endl;
  373  
  374              std::cout
  375                  << "gyro_norm="
  376                  << gyro_norm
  377                  << std::endl;
  378  
  379              std::cout
  380                  << "acceleration_norm="
  381                  << acc_norm
  382                  << std::endl;
  383          }
  384      }
  385  
  386      std::cout
  387          << "publishers_created=0"
  388          << std::endl;
  389  
  390      std::cout
  391          << "LowCmd_sent=false"
  392          << std::endl;
  393  
  394      subscriber.CloseChannel();
  395  
  396      if (
  397          matched == 0 &&
  398          count == 0)
  399      {
  400          std::cerr
  401              << "[FAIL] No Booster LowState writer detected"
  402              << std::endl;
  403  
  404          return 2;
  405      }
  406  
  407      if (count == 0)
  408      {
  409          std::cerr
  410              << "[FAIL] No IMU samples received"
  411              << std::endl;
  412  
  413          return 3;
  414      }
  415  
  416      if (!finite)
  417      {
  418          std::cerr
  419              << "[FAIL] IMU contains non-finite data"
  420              << std::endl;
  421  
  422          return 4;
  423      }
  424  
  425      std::cout
  426          << "[PASS] LowState writer detected"
  427          << std::endl;
  428  
  429      std::cout
  430          << "[PASS] IMU samples received"
  431          << std::endl;
  432  
  433      std::cout
  434          << "[PASS] IMU rate measured"
  435          << std::endl;
  436  
  437      std::cout
  438          << "[PASS] RPY readable"
  439          << std::endl;
  440  
  441      std::cout
  442          << "[PASS] gyro readable"
  443          << std::endl;
  444  
  445      std::cout
  446          << "[PASS] acceleration readable"
  447          << std::endl;
  448  
  449      std::cout
  450          << "[PASS] finite-value validation"
  451          << std::endl;
  452  
  453      std::cout
  454          << "[PASS] Section 09 real IMU probe"
  455          << std::endl;
  456  
  457      return 0;
  458  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;atomic&gt; | Preprocessor directive | Applies #include &lt;atomic&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;csignal&gt; | Preprocessor directive | Applies #include &lt;csignal&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;cstdlib&gt; | Preprocessor directive | Applies #include &lt;cstdlib&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 | #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 14 | #include &lt;booster/idl/b1/LowState.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/LowState.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | using booster::robot::ChannelFactory; | Type, namespace or function declaration | Introduces using booster::robot::ChannelFactory;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | using booster::robot::ChannelSubscriber; | Type, namespace or function declaration | Introduces using booster::robot::ChannelSubscriber;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 | using booster_interface::msg::LowState; | Type, namespace or function declaration | Introduces using booster_interface::msg::LowState;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | constexpr const char* kTopic = | Statement / continuation | Contributes constexpr const char* kTopic = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | "rt/low_state"; | Statement / continuation | Contributes "rt/low_state"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | std::atomic&lt;bool&gt; g_running{true}; | Statement / continuation | Contributes std::atomic&lt;bool&gt; g_running{true}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | std::atomic&lt;uint64_t&gt; g_count{0}; | Statement / continuation | Contributes std::atomic&lt;uint64_t&gt; g_count{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | std::mutex g_mutex; | Statement / continuation | Contributes std::mutex g_mutex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | bool g_have_sample = false; | Assignment / declaration | Sets or initializes state with bool g_have_sample = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | double g_rpy[3] = | Statement / continuation | Contributes double g_rpy[3] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | 0.0, 0.0, 0.0 | Statement / continuation | Contributes 0.0, 0.0, 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | double g_gyro[3] = | Statement / continuation | Contributes double g_gyro[3] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | 0.0, 0.0, 0.0 | Statement / continuation | Contributes 0.0, 0.0, 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | double g_acc[3] = | Statement / continuation | Contributes double g_acc[3] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | 0.0, 0.0, 0.0 | Statement / continuation | Contributes 0.0, 0.0, 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | double norm3( | Call, signature or argument list | Uses norm3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | norm3 |
| 49 | const double v[3]) | Statement / continuation | Contributes const double v[3]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | return std::sqrt( | Control transfer | Executes return std::sqrt( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | v[0] * v[0] + | Statement / continuation | Contributes v[0] * v[0] + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | v[1] * v[1] + | Statement / continuation | Contributes v[1] * v[1] + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | v[2] * v[2]); | Statement / continuation | Contributes v[2] * v[2]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | bool finite3( | Call, signature or argument list | Uses finite3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | finite3 |
| 58 | const double v[3]) | Statement / continuation | Contributes const double v[3]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | std::isfinite(v[0]) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 62 | std::isfinite(v[1]) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 63 | std::isfinite(v[2]); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | void SignalHandler(int) | Call, signature or argument list | Uses SignalHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SignalHandler |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | g_running = false; | Assignment / declaration | Sets or initializes state with g_running = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | void Handler(const void* msg) | Call, signature or argument list | Uses Handler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Handler |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | if (msg == nullptr) | Branch, loop or handler | Controls the following block with if (msg == nullptr). | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | const auto* low_state = | Statement / continuation | Contributes const auto* low_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | static_cast&lt;const LowState*&gt;( | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 80 | msg); | Statement / continuation | Contributes msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | const auto& imu = | Statement / continuation | Contributes const auto& imu = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | low_state-&gt;imu_state(); | Call, signature or argument list | Uses &gt;imu_state in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;imu_state |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 87 | g_mutex); | Statement / continuation | Contributes g_mutex); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | g_rpy[0] = | Statement / continuation | Contributes g_rpy[0] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | imu.rpy()[0]; | Call, signature or argument list | Uses imu.rpy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.rpy |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | g_rpy[1] = | Statement / continuation | Contributes g_rpy[1] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | imu.rpy()[1]; | Call, signature or argument list | Uses imu.rpy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.rpy |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | g_rpy[2] = | Statement / continuation | Contributes g_rpy[2] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | imu.rpy()[2]; | Call, signature or argument list | Uses imu.rpy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.rpy |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | g_gyro[0] = | Statement / continuation | Contributes g_gyro[0] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | imu.gyro()[0]; | Call, signature or argument list | Uses imu.gyro in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.gyro |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | g_gyro[1] = | Statement / continuation | Contributes g_gyro[1] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | imu.gyro()[1]; | Call, signature or argument list | Uses imu.gyro in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.gyro |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | g_gyro[2] = | Statement / continuation | Contributes g_gyro[2] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | imu.gyro()[2]; | Call, signature or argument list | Uses imu.gyro in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.gyro |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | g_acc[0] = | Statement / continuation | Contributes g_acc[0] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | imu.acc()[0]; | Call, signature or argument list | Uses imu.acc in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.acc |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | g_acc[1] = | Statement / continuation | Contributes g_acc[1] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | imu.acc()[1]; | Call, signature or argument list | Uses imu.acc in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.acc |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | g_acc[2] = | Statement / continuation | Contributes g_acc[2] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | imu.acc()[2]; | Call, signature or argument list | Uses imu.acc in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.acc |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | g_have_sample = true; | Assignment / declaration | Sets or initializes state with g_have_sample = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | ++g_count; | Statement / continuation | Contributes ++g_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | void PrintUsage( | Call, signature or argument list | Uses PrintUsage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintUsage |
| 123 | const char* executable) | Statement / continuation | Contributes const char* executable) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; executable | JSX or markup | Contributes &lt;&lt; executable to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [duration_seconds]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [duration_seconds]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | &lt;&lt; "Example:\\n" | JSX or markup | Contributes &lt;&lt; "Example:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; executable | JSX or markup | Contributes &lt;&lt; executable to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | &lt;&lt; " eth0 0 10\\n"; | JSX or markup | Contributes &lt;&lt; " eth0 0 10\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 140 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | char** argv) | Statement / continuation | Contributes char** argv) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 144 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | PrintUsage(argv[0]); | Call, signature or argument list | Uses PrintUsage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintUsage |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | std::signal( | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 151 | SIGINT, | Statement / continuation | Contributes SIGINT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | SignalHandler); | Statement / continuation | Contributes SignalHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | std::signal( | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 155 | SIGTERM, | Statement / continuation | Contributes SIGTERM, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | SignalHandler); | Statement / continuation | Contributes SignalHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | const std::string network_interface = | Statement / continuation | Contributes const std::string network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | if (argc &gt;= 3) | Branch, loop or handler | Controls the following block with if (argc &gt;= 3). | Can change which calls and state updates execute. | Enclosing implementation |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | domain_id = | Statement / continuation | Contributes domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | std::atoi(argv[2]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 167 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | int duration_seconds = 10; | Assignment / declaration | Sets or initializes state with int duration_seconds = 10;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | if (argc &gt;= 4) | Branch, loop or handler | Controls the following block with if (argc &gt;= 4). | Can change which calls and state updates execute. | Enclosing implementation |
| 172 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | duration_seconds = | Statement / continuation | Contributes duration_seconds = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | std::atoi(argv[3]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 175 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | if (network_interface.empty()) | Branch, loop or handler | Controls the following block with if (network_interface.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | &lt;&lt; "[FAIL] empty network interface" | JSX or markup | Contributes &lt;&lt; "[FAIL] empty network interface" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 181 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | if (duration_seconds &lt;= 0) | Branch, loop or handler | Controls the following block with if (duration_seconds &lt;= 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 187 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | &lt;&lt; "[FAIL] duration must be &gt; 0" | JSX or markup | Contributes &lt;&lt; "[FAIL] duration must be &gt; 0" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | &lt;&lt; " BOOSTER T2 REAL IMU PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL IMU PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; " READ ONLY\\n" | JSX or markup | Contributes &lt;&lt; " READ ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | &lt;&lt; "topic=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "topic=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 201 | &lt;&lt; kTopic | JSX or markup | Contributes &lt;&lt; kTopic to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 | &lt;&lt; "network_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "network_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 204 | &lt;&lt; network_interface | JSX or markup | Contributes &lt;&lt; network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 205 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 | &lt;&lt; "duration_seconds=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_seconds=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 210 | &lt;&lt; duration_seconds | JSX or markup | Contributes &lt;&lt; duration_seconds to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 211 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 | &lt;&lt; "publishers_created=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 213 | &lt;&lt; "LowCmd_sent=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LowCmd_sent=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 214 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 215 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChannelFactory::Instance |
| 218 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | network_interface); | Statement / continuation | Contributes network_interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | ChannelSubscriber&lt;LowState&gt; subscriber( | Call, signature or argument list | Uses subscriber in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber |
| 222 | kTopic, | Statement / continuation | Contributes kTopic, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | Handler); | Statement / continuation | Contributes Handler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | subscriber.InitChannel(); | Call, signature or argument list | Uses subscriber.InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.InitChannel |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 228 | std::chrono::seconds(1)); | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | const auto matched = | Statement / continuation | Contributes const auto matched = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | subscriber.GetMatchedPublicationsCount(); | Call, signature or argument list | Uses subscriber.GetMatchedPublicationsCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.GetMatchedPublicationsCount |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | &lt;&lt; "matched_writers=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "matched_writers=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 235 | &lt;&lt; matched | JSX or markup | Contributes &lt;&lt; matched to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 236 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | const auto start = | Statement / continuation | Contributes const auto start = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | &lt;&lt; "Collecting IMU data..." | JSX or markup | Contributes &lt;&lt; "Collecting IMU data..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 243 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | while (g_running) | Branch, loop or handler | Controls the following block with while (g_running). | Can change which calls and state updates execute. | Enclosing implementation |
| 246 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | const auto now = | Statement / continuation | Contributes const auto now = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | const double elapsed = | Statement / continuation | Contributes const double elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 252 | now - start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 255 | elapsed &gt;= | Statement / continuation | Contributes elapsed &gt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | static_cast&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 257 | duration_seconds)) | Statement / continuation | Contributes duration_seconds)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 260 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 263 | std::chrono::milliseconds(100)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 264 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | const auto end = | Statement / continuation | Contributes const auto end = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | const double elapsed = | Statement / continuation | Contributes const double elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 271 | end - start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | const uint64_t count = | Statement / continuation | Contributes const uint64_t count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | g_count.load(); | Call, signature or argument list | Uses g_count.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_count.load |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | const double rate = | Statement / continuation | Contributes const double rate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | elapsed &gt; 0.0 | Statement / continuation | Contributes elapsed &gt; 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | ? static_cast&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 279 | count) / | Statement / continuation | Contributes count) / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | elapsed | Statement / continuation | Contributes elapsed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | : 0.0; | Statement / continuation | Contributes : 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 285 | &lt;&lt; std::setprecision(6); | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 289 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | &lt;&lt; " IMU RESULT" | JSX or markup | Contributes &lt;&lt; " IMU RESULT" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 293 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 297 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | &lt;&lt; "interrupted=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interrupted=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 301 | &lt;&lt; (!g_running) | JSX or markup | Contributes &lt;&lt; (!g_running) to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 302 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | &lt;&lt; "message_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 306 | &lt;&lt; count | JSX or markup | Contributes &lt;&lt; count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 307 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | &lt;&lt; "rate_hz=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rate_hz=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 311 | &lt;&lt; rate | JSX or markup | Contributes &lt;&lt; rate to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 312 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | &lt;&lt; "message_received=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message_received=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 316 | &lt;&lt; g_have_sample | JSX or markup | Contributes &lt;&lt; g_have_sample to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 317 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | double gyro_norm = 0.0; | Assignment / declaration | Sets or initializes state with double gyro_norm = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | double acc_norm = 0.0; | Assignment / declaration | Sets or initializes state with double acc_norm = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 326 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 327 | g_mutex); | Statement / continuation | Contributes g_mutex); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | if (g_have_sample) | Branch, loop or handler | Controls the following block with if (g_have_sample). | Can change which calls and state updates execute. | Enclosing implementation |
| 330 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | &lt;&lt; "rpy=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rpy=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 333 | &lt;&lt; g_rpy[0] | JSX or markup | Contributes &lt;&lt; g_rpy[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 334 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 335 | &lt;&lt; g_rpy[1] | JSX or markup | Contributes &lt;&lt; g_rpy[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 336 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 337 | &lt;&lt; g_rpy[2] | JSX or markup | Contributes &lt;&lt; g_rpy[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 338 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | &lt;&lt; "gyro=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "gyro=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 342 | &lt;&lt; g_gyro[0] | JSX or markup | Contributes &lt;&lt; g_gyro[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 343 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 344 | &lt;&lt; g_gyro[1] | JSX or markup | Contributes &lt;&lt; g_gyro[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 345 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 346 | &lt;&lt; g_gyro[2] | JSX or markup | Contributes &lt;&lt; g_gyro[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 347 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | &lt;&lt; "acc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "acc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 351 | &lt;&lt; g_acc[0] | JSX or markup | Contributes &lt;&lt; g_acc[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 352 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 353 | &lt;&lt; g_acc[1] | JSX or markup | Contributes &lt;&lt; g_acc[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 354 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 355 | &lt;&lt; g_acc[2] | JSX or markup | Contributes &lt;&lt; g_acc[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 356 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | finite = | Statement / continuation | Contributes finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | finite3(g_rpy) && | Call, signature or argument list | Uses finite3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | finite3 |
| 360 | finite3(g_gyro) && | Call, signature or argument list | Uses finite3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | finite3 |
| 361 | finite3(g_acc); | Call, signature or argument list | Uses finite3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | finite3 |
| 362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 363 | gyro_norm = | Statement / continuation | Contributes gyro_norm = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | norm3(g_gyro); | Call, signature or argument list | Uses norm3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | norm3 |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | acc_norm = | Statement / continuation | Contributes acc_norm = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | norm3(g_acc); | Call, signature or argument list | Uses norm3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | norm3 |
| 368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 369 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | &lt;&lt; "finite=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "finite=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 371 | &lt;&lt; finite | JSX or markup | Contributes &lt;&lt; finite to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 372 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | &lt;&lt; "gyro_norm=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "gyro_norm=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 376 | &lt;&lt; gyro_norm | JSX or markup | Contributes &lt;&lt; gyro_norm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 377 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | &lt;&lt; "acceleration_norm=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "acceleration_norm=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 381 | &lt;&lt; acc_norm | JSX or markup | Contributes &lt;&lt; acc_norm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 382 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 383 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 | &lt;&lt; "publishers_created=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 388 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 389 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 390 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | &lt;&lt; "LowCmd_sent=false" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LowCmd_sent=false". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 392 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 393 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 394 | subscriber.CloseChannel(); | Call, signature or argument list | Uses subscriber.CloseChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.CloseChannel |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 397 | matched == 0 && | Statement / continuation | Contributes matched == 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 398 | count == 0) | Statement / continuation | Contributes count == 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 399 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 400 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | &lt;&lt; "[FAIL] No Booster LowState writer detected" | JSX or markup | Contributes &lt;&lt; "[FAIL] No Booster LowState writer detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 402 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 405 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 | if (count == 0) | Branch, loop or handler | Controls the following block with if (count == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 408 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 409 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | &lt;&lt; "[FAIL] No IMU samples received" | JSX or markup | Contributes &lt;&lt; "[FAIL] No IMU samples received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 411 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 414 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 | if (!finite) | Branch, loop or handler | Controls the following block with if (!finite). | Can change which calls and state updates execute. | Enclosing implementation |
| 417 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 418 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 419 | &lt;&lt; "[FAIL] IMU contains non-finite data" | JSX or markup | Contributes &lt;&lt; "[FAIL] IMU contains non-finite data" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 420 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 423 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 426 | &lt;&lt; "[PASS] LowState writer detected" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState writer detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 427 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 428 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 429 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 430 | &lt;&lt; "[PASS] IMU samples received" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU samples received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 431 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 434 | &lt;&lt; "[PASS] IMU rate measured" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU rate measured" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 435 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | &lt;&lt; "[PASS] RPY readable" | JSX or markup | Contributes &lt;&lt; "[PASS] RPY readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 439 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | &lt;&lt; "[PASS] gyro readable" | JSX or markup | Contributes &lt;&lt; "[PASS] gyro readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 443 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 444 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 445 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | &lt;&lt; "[PASS] acceleration readable" | JSX or markup | Contributes &lt;&lt; "[PASS] acceleration readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 447 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 448 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 449 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 | &lt;&lt; "[PASS] finite-value validation" | JSX or markup | Contributes &lt;&lt; "[PASS] finite-value validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 451 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 452 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 453 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 454 | &lt;&lt; "[PASS] Section 09 real IMU probe" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 09 real IMU probe" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 455 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 456 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 457 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 458 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-9ddcf9a4643008"></a>

#### 10.1203 Booster_T2/tools/booster_real_keyboard_teleop_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 112 lines.
- Role booster real keyboard teleop probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/b1/b1_loco_client.hpp>
    5  #include <booster/robot/channel/channel_factory.hpp>
    6  #include <booster/robot/rpc/error.hpp>
    7  
    8  int main(
    9      int argc,
   10      char** argv)
   11  {
   12      if (argc < 2)
   13      {
   14          std::cout
   15              << "Usage: "
   16              << argv[0]
   17              << " <network_interface> [domain_id]"
   18              << std::endl;
   19  
   20          return 1;
   21      }
   22  
   23      const std::string interface =
   24          argv[1];
   25  
   26      const int domain_id =
   27          argc >= 3
   28              ? std::stoi(argv[2])
   29              : 0;
   30  
   31      std::cout
   32          << "============================================================\n"
   33          << " BOOSTER T2 SECTION 28 REAL KEYBOARD PROBE\n"
   34          << " STATUS ONLY — KEYBOARD MOTION DISABLED\n"
   35          << "============================================================\n"
   36          << "interface="
   37          << interface
   38          << "\n"
   39          << "domain_id="
   40          << domain_id
   41          << "\n"
   42          << "keyboard_motion_enabled=false\n"
   43          << "Move_called=false\n"
   44          << "MoveCommand_called=false\n"
   45          << "ChangeMode_called=false\n"
   46          << "motion_commands_sent=0\n"
   47          << "low_level_publishers=0\n"
   48          << "joint_ctrl_used=false\n"
   49          << "custom_gait=false\n"
   50          << "============================================================"
   51          << std::endl;
   52  
   53      booster::robot::ChannelFactory::Instance()->Init(
   54          domain_id,
   55          interface);
   56  
   57      booster::robot::b1::B1LocoClient client;
   58  
   59      client.Init();
   60  
   61      if (!client.WaitForService(3000))
   62      {
   63          std::cout
   64              << "[REAL TEST NOT READY] "
   65              << "B1LocoClient service unavailable"
   66              << std::endl;
   67  
   68          return 2;
   69      }
   70  
   71      std::cout
   72          << "[PASS] B1LocoClient service available"
   73          << std::endl;
   74  
   75      booster::robot::b1::GetModeResponse mode;
   76  
   77      const int32_t rc =
   78          client.GetMode(mode);
   79  
   80      std::cout
   81          << "GetMode rc="
   82          << rc
   83          << std::endl;
   84  
   85      if (
   86          rc !=
   87          booster::robot::
   88              kRpcStatusCodeSuccess)
   89      {
   90          std::cout
   91              << "[REVIEW] GetMode failed"
   92              << std::endl;
   93  
   94          return 3;
   95      }
   96  
   97      std::cout
   98          << "current_mode="
   99          << static_cast<int>(
  100                 mode.mode_)
  101          << std::endl;
  102  
  103      std::cout
  104          << "motion_commands_sent=0"
  105          << std::endl;
  106  
  107      std::cout
  108          << "[PASS] keyboard teleop readiness status"
  109          << std::endl;
  110  
  111      return 0;
  112  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/rpc/error.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/error.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | char** argv) | Statement / continuation | Contributes char** argv) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; " &lt;network_interface&gt; [domain_id]" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 29 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; " BOOSTER T2 SECTION 28 REAL KEYBOARD PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 SECTION 28 REAL KEYBOARD PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; " STATUS ONLY — KEYBOARD MOTION DISABLED\\n" | JSX or markup | Contributes &lt;&lt; " STATUS ONLY — KEYBOARD MOTION DISABLED\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; "keyboard_motion_enabled=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "keyboard_motion_enabled=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; "Move_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "Move_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | &lt;&lt; "MoveCommand_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "MoveCommand_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | &lt;&lt; "ChangeMode_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ChangeMode_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; "motion_commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; "low_level_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | &lt;&lt; "custom_gait=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_gait=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 54 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | client.GetMode(mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | &lt;&lt; "GetMode rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetMode rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | rc != | Statement / continuation | Contributes rc != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | booster::robot:: | Statement / continuation | Contributes booster::robot:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | kRpcStatusCodeSuccess) | Statement / continuation | Contributes kRpcStatusCodeSuccess) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | &lt;&lt; "[REVIEW] GetMode failed" | JSX or markup | Contributes &lt;&lt; "[REVIEW] GetMode failed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | &lt;&lt; "current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 100 | mode.mode_) | Statement / continuation | Contributes mode.mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | &lt;&lt; "[PASS] keyboard teleop readiness status" | JSX or markup | Contributes &lt;&lt; "[PASS] keyboard teleop readiness status" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-fd7892e254f0f3"></a>

#### 10.1204 Booster_T2/tools/booster_real_lateral_motion_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 396 lines.
- Role booster real lateral motion probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <chrono>
    2  #include <cstdlib>
    3  #include <iostream>
    4  #include <string>
    5  #include <thread>
    6  
    7  #include <booster/robot/b1/b1_loco_client.hpp>
    8  #include <booster/robot/channel/channel_factory.hpp>
    9  #include <booster/robot/rpc/error.hpp>
   10  
   11  namespace {
   12  
   13  bool RpcOk(int32_t code)
   14  {
   15      return
   16          code ==
   17          booster::robot::kRpcStatusCodeSuccess;
   18  }
   19  
   20  void PrintStatus(
   21      booster::robot::b1::B1LocoClient& client,
   22      const std::string& prefix)
   23  {
   24      booster::robot::b1::GetModeResponse mode;
   25      booster::robot::b1::GetStatusResponse status;
   26  
   27      const int32_t mode_rc =
   28          client.GetMode(mode);
   29  
   30      const int32_t status_rc =
   31          client.GetStatus(status);
   32  
   33      std::cout
   34          << prefix
   35          << ".get_mode_rc="
   36          << mode_rc
   37          << std::endl;
   38  
   39      if (RpcOk(mode_rc))
   40      {
   41          std::cout
   42              << prefix
   43              << ".mode="
   44              << static_cast<int>(
   45                     mode.mode_)
   46              << std::endl;
   47      }
   48  
   49      std::cout
   50          << prefix
   51          << ".get_status_rc="
   52          << status_rc
   53          << std::endl;
   54  
   55      if (RpcOk(status_rc))
   56      {
   57          std::cout
   58              << prefix
   59              << ".current_mode="
   60              << static_cast<int>(
   61                     status.current_mode_)
   62              << std::endl;
   63  
   64          std::cout
   65              << prefix
   66              << ".body_control="
   67              << static_cast<int>(
   68                     status.current_body_control_)
   69              << std::endl;
   70      }
   71  }
   72  
   73  }  // namespace
   74  
   75  int main(int argc, char** argv)
   76  {
   77      if (argc < 2)
   78      {
   79          std::cout
   80              << "Usage:\n"
   81              << "  "
   82              << argv[0]
   83              << " <network_interface> [domain_id] [--execute]\n";
   84  
   85          return 1;
   86      }
   87  
   88      const std::string interface =
   89          argv[1];
   90  
   91      const int domain_id =
   92          argc >= 3
   93              ? std::atoi(argv[2])
   94              : 0;
   95  
   96      bool execute = false;
   97  
   98      for (int i = 3; i < argc; ++i)
   99      {
  100          if (
  101              std::string(argv[i]) ==
  102              "--execute")
  103          {
  104              execute = true;
  105          }
  106      }
  107  
  108      constexpr float kTestSpeed =
  109          0.10F;
  110  
  111      constexpr int kMoveDurationMs =
  112          1000;
  113  
  114      std::cout
  115          << "============================================================\n"
  116          << " BOOSTER T2 REAL LATERAL MOTION PROBE\n"
  117          << "============================================================\n"
  118          << "interface="
  119          << interface
  120          << "\n"
  121          << "domain_id="
  122          << domain_id
  123          << "\n"
  124          << "execute="
  125          << execute
  126          << "\n"
  127          << "test_speed_mps="
  128          << kTestSpeed
  129          << "\n"
  130          << "test_duration_ms="
  131          << kMoveDurationMs
  132          << "\n"
  133          << "development_direction_mapping=+vy LEFT / -vy RIGHT\n"
  134          << "direction_mapping_physical_validation=pending\n"
  135          << "low_level_publishers=0\n"
  136          << "joint_ctrl_used=false\n"
  137          << "custom_gait=false\n"
  138          << "============================================================"
  139          << std::endl;
  140  
  141      booster::robot::ChannelFactory::Instance()->Init(
  142          domain_id,
  143          interface);
  144  
  145      booster::robot::b1::B1LocoClient client;
  146  
  147      client.Init();
  148  
  149      std::cout
  150          << "Waiting for Loco service..."
  151          << std::endl;
  152  
  153      if (!client.WaitForService(3000))
  154      {
  155          std::cout
  156              << "[REAL TEST NOT READY] "
  157              << "B1LocoClient service unavailable"
  158              << std::endl;
  159  
  160          return 2;
  161      }
  162  
  163      std::cout
  164          << "[PASS] B1LocoClient service available"
  165          << std::endl;
  166  
  167      PrintStatus(
  168          client,
  169          "before");
  170  
  171      if (!execute)
  172      {
  173          std::cout
  174              << "[PASS] REAL DRY-RUN"
  175              << std::endl;
  176  
  177          std::cout
  178              << "motion_commands_sent=0"
  179              << std::endl;
  180  
  181          return 0;
  182      }
  183  
  184      std::cout
  185          << "Step 1: ChangeMode(kWalking)"
  186          << std::endl;
  187  
  188      const int32_t walking_rc =
  189          client.ChangeMode(
  190              booster::robot::RobotMode::kWalking);
  191  
  192      std::cout
  193          << "walking_mode_rpc_code="
  194          << walking_rc
  195          << std::endl;
  196  
  197      if (!RpcOk(walking_rc))
  198      {
  199          std::cerr
  200              << "[FAIL] ChangeMode(kWalking)"
  201              << std::endl;
  202  
  203          return 3;
  204      }
  205  
  206      std::this_thread::sleep_for(
  207          std::chrono::milliseconds(1500));
  208  
  209      PrintStatus(
  210          client,
  211          "walking");
  212  
  213      /*
  214       * Development convention:
  215       * +vy intended LEFT.
  216       */
  217      std::cout
  218          << "Step 2: Move intended LEFT (+vy)"
  219          << std::endl;
  220  
  221      const int32_t left_rc =
  222          client.Move(
  223              0.0F,
  224              +kTestSpeed,
  225              0.0F);
  226  
  227      std::cout
  228          << "left_rpc_code="
  229          << left_rc
  230          << std::endl;
  231  
  232      if (!RpcOk(left_rc))
  233      {
  234          const int32_t stop_rc =
  235              client.Move(
  236                  0.0F,
  237                  0.0F,
  238                  0.0F);
  239  
  240          std::cerr
  241              << "stop_after_left_failure_rc="
  242              << stop_rc
  243              << std::endl;
  244  
  245          return 4;
  246      }
  247  
  248      std::this_thread::sleep_for(
  249          std::chrono::milliseconds(
  250              kMoveDurationMs));
  251  
  252      const int32_t left_stop_rc =
  253          client.Move(
  254              0.0F,
  255              0.0F,
  256              0.0F);
  257  
  258      std::cout
  259          << "left_stop_rpc_code="
  260          << left_stop_rc
  261          << std::endl;
  262  
  263      if (!RpcOk(left_stop_rc))
  264      {
  265          std::cerr
  266              << "[FAIL] left stop"
  267              << std::endl;
  268  
  269          return 5;
  270      }
  271  
  272      std::this_thread::sleep_for(
  273          std::chrono::milliseconds(1500));
  274  
  275      /*
  276       * Development convention:
  277       * -vy intended RIGHT.
  278       */
  279      std::cout
  280          << "Step 3: Move intended RIGHT (-vy)"
  281          << std::endl;
  282  
  283      const int32_t right_rc =
  284          client.Move(
  285              0.0F,
  286              -kTestSpeed,
  287              0.0F);
  288  
  289      std::cout
  290          << "right_rpc_code="
  291          << right_rc
  292          << std::endl;
  293  
  294      if (!RpcOk(right_rc))
  295      {
  296          const int32_t stop_rc =
  297              client.Move(
  298                  0.0F,
  299                  0.0F,
  300                  0.0F);
  301  
  302          std::cerr
  303              << "stop_after_right_failure_rc="
  304              << stop_rc
  305              << std::endl;
  306  
  307          return 6;
  308      }
  309  
  310      std::this_thread::sleep_for(
  311          std::chrono::milliseconds(
  312              kMoveDurationMs));
  313  
  314      const int32_t right_stop_rc =
  315          client.Move(
  316              0.0F,
  317              0.0F,
  318              0.0F);
  319  
  320      std::cout
  321          << "right_stop_rpc_code="
  322          << right_stop_rc
  323          << std::endl;
  324  
  325      if (!RpcOk(right_stop_rc))
  326      {
  327          std::cerr
  328              << "[FAIL] right stop"
  329              << std::endl;
  330  
  331          return 7;
  332      }
  333  
  334      std::this_thread::sleep_for(
  335          std::chrono::milliseconds(1000));
  336  
  337      PrintStatus(
  338          client,
  339          "after");
  340  
  341      std::cout
  342          << "Step 4: Return to kPrepare"
  343          << std::endl;
  344  
  345      const int32_t prepare_rc =
  346          client.ChangeMode(
  347              booster::robot::RobotMode::kPrepare);
  348  
  349      std::cout
  350          << "prepare_rpc_code="
  351          << prepare_rc
  352          << std::endl;
  353  
  354      if (!RpcOk(prepare_rc))
  355      {
  356          std::cerr
  357              << "[WARN] Could not return to kPrepare"
  358              << std::endl;
  359  
  360          return 8;
  361      }
  362  
  363      std::cout
  364          << "[PASS] walking mode accepted"
  365          << std::endl;
  366  
  367      std::cout
  368          << "[PASS] intended-left Move() accepted"
  369          << std::endl;
  370  
  371      std::cout
  372          << "[PASS] intended-left stop accepted"
  373          << std::endl;
  374  
  375      std::cout
  376          << "[PASS] intended-right Move() accepted"
  377          << std::endl;
  378  
  379      std::cout
  380          << "[PASS] intended-right stop accepted"
  381          << std::endl;
  382  
  383      std::cout
  384          << "[PASS] returned to kPrepare"
  385          << std::endl;
  386  
  387      std::cout
  388          << "[IMPORTANT] Physically confirm whether +vy is LEFT."
  389          << std::endl;
  390  
  391      std::cout
  392          << "[PASS] Section 14 real API path"
  393          << std::endl;
  394  
  395      return 0;
  396  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;cstdlib&gt; | Preprocessor directive | Applies #include &lt;cstdlib&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;booster/robot/rpc/error.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/error.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | bool RpcOk(int32_t code) | Call, signature or argument list | Uses RpcOk in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RpcOk |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | code == | Statement / continuation | Contributes code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | booster::robot::kRpcStatusCodeSuccess; | Statement / continuation | Contributes booster::robot::kRpcStatusCodeSuccess; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | void PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 21 | booster::robot::b1::B1LocoClient& client, | Statement / continuation | Contributes booster::robot::b1::B1LocoClient& client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | const std::string& prefix) | Statement / continuation | Contributes const std::string& prefix) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | booster::robot::b1::GetStatusResponse status; | Statement / continuation | Contributes booster::robot::b1::GetStatusResponse status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | client.GetMode(mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | const int32_t status_rc = | Statement / continuation | Contributes const int32_t status_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | client.GetStatus(status); | Call, signature or argument list | Uses client.GetStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetStatus |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; ".get_mode_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".get_mode_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | if (RpcOk(mode_rc)) | Branch, loop or handler | Controls the following block with if (RpcOk(mode_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; ".mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 45 | mode.mode_) | Statement / continuation | Contributes mode.mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; ".get_status_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".get_status_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | &lt;&lt; status_rc | JSX or markup | Contributes &lt;&lt; status_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if (RpcOk(status_rc)) | Branch, loop or handler | Controls the following block with if (RpcOk(status_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; ".current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 61 | status.current_mode_) | Statement / continuation | Contributes status.current_mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; ".body_control=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".body_control=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 68 | status.current_body_control_) | Statement / continuation | Contributes status.current_body_control_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute]\\n"; | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute]\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | ? std::atoi(argv[2]) | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 94 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | for (int i = 3; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 3; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 101 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 102 | "--execute") | Statement / continuation | Contributes "--execute") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | constexpr float kTestSpeed = | Statement / continuation | Contributes constexpr float kTestSpeed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | 0.10F; | Statement / continuation | Contributes 0.10F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | constexpr int kMoveDurationMs = | Statement / continuation | Contributes constexpr int kMoveDurationMs = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; " BOOSTER T2 REAL LATERAL MOTION PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL LATERAL MOTION PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 119 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; "execute=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | &lt;&lt; execute | JSX or markup | Contributes &lt;&lt; execute to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "test_speed_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_speed_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 | &lt;&lt; kTestSpeed | JSX or markup | Contributes &lt;&lt; kTestSpeed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; "test_duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 131 | &lt;&lt; kMoveDurationMs | JSX or markup | Contributes &lt;&lt; kMoveDurationMs to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; "development_direction_mapping=+vy LEFT / -vy RIGHT\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "development_direction_mapping=+vy LEFT / -vy RIGHT\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | &lt;&lt; "direction_mapping_physical_validation=pending\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "direction_mapping_physical_validation=pending\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 135 | &lt;&lt; "low_level_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 137 | &lt;&lt; "custom_gait=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_gait=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 138 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 142 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | &lt;&lt; "Waiting for Loco service..." | JSX or markup | Contributes &lt;&lt; "Waiting for Loco service..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 154 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 168 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | "before"); | Statement / continuation | Contributes "before"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 172 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | &lt;&lt; "[PASS] REAL DRY-RUN" | JSX or markup | Contributes &lt;&lt; "[PASS] REAL DRY-RUN" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 179 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | &lt;&lt; "Step 1: ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 186 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | const int32_t walking_rc = | Statement / continuation | Contributes const int32_t walking_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 190 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | &lt;&lt; "walking_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "walking_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 194 | &lt;&lt; walking_rc | JSX or markup | Contributes &lt;&lt; walking_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | if (!RpcOk(walking_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(walking_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 198 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | &lt;&lt; "[FAIL] ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 201 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 204 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 207 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 210 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | "walking"); | Statement / continuation | Contributes "walking"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 214 | * Development convention: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 215 | * +vy intended LEFT. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 216 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 217 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | &lt;&lt; "Step 2: Move intended LEFT (+vy)" | Call, signature or argument list | Uses LEFT in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LEFT |
| 219 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | const int32_t left_rc = | Statement / continuation | Contributes const int32_t left_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 223 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | +kTestSpeed, | Statement / continuation | Contributes +kTestSpeed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | &lt;&lt; "left_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "left_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 229 | &lt;&lt; left_rc | JSX or markup | Contributes &lt;&lt; left_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | if (!RpcOk(left_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(left_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 233 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | const int32_t stop_rc = | Statement / continuation | Contributes const int32_t stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 236 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | &lt;&lt; "stop_after_left_failure_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_after_left_failure_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 242 | &lt;&lt; stop_rc | JSX or markup | Contributes &lt;&lt; stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 243 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 246 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 249 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 250 | kMoveDurationMs)); | Statement / continuation | Contributes kMoveDurationMs)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | const int32_t left_stop_rc = | Statement / continuation | Contributes const int32_t left_stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 254 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | &lt;&lt; "left_stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "left_stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 260 | &lt;&lt; left_stop_rc | JSX or markup | Contributes &lt;&lt; left_stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | if (!RpcOk(left_stop_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(left_stop_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 264 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | &lt;&lt; "[FAIL] left stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] left stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 267 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | return 5; | Control transfer | Executes return 5; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 270 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 273 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 | * Development convention: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 | * -vy intended RIGHT. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 279 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | &lt;&lt; "Step 3: Move intended RIGHT (-vy)" | Call, signature or argument list | Uses RIGHT in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RIGHT |
| 281 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | const int32_t right_rc = | Statement / continuation | Contributes const int32_t right_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 285 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | -kTestSpeed, | Statement / continuation | Contributes -kTestSpeed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | &lt;&lt; "right_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "right_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 291 | &lt;&lt; right_rc | JSX or markup | Contributes &lt;&lt; right_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 292 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | if (!RpcOk(right_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(right_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 295 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 | const int32_t stop_rc = | Statement / continuation | Contributes const int32_t stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 298 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | &lt;&lt; "stop_after_right_failure_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_after_right_failure_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 304 | &lt;&lt; stop_rc | JSX or markup | Contributes &lt;&lt; stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 305 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | return 6; | Control transfer | Executes return 6; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 308 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 311 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 312 | kMoveDurationMs)); | Statement / continuation | Contributes kMoveDurationMs)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | const int32_t right_stop_rc = | Statement / continuation | Contributes const int32_t right_stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 316 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | &lt;&lt; "right_stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "right_stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 322 | &lt;&lt; right_stop_rc | JSX or markup | Contributes &lt;&lt; right_stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 323 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | if (!RpcOk(right_stop_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(right_stop_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 326 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | &lt;&lt; "[FAIL] right stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] right stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 329 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | return 7; | Control transfer | Executes return 7; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 332 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 335 | std::chrono::milliseconds(1000)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 338 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | "after"); | Statement / continuation | Contributes "after"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | &lt;&lt; "Step 4: Return to kPrepare" | JSX or markup | Contributes &lt;&lt; "Step 4: Return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 343 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | const int32_t prepare_rc = | Statement / continuation | Contributes const int32_t prepare_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 347 | booster::robot::RobotMode::kPrepare); | Statement / continuation | Contributes booster::robot::RobotMode::kPrepare); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | &lt;&lt; "prepare_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "prepare_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 351 | &lt;&lt; prepare_rc | JSX or markup | Contributes &lt;&lt; prepare_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 352 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | if (!RpcOk(prepare_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(prepare_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 355 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | &lt;&lt; "[WARN] Could not return to kPrepare" | JSX or markup | Contributes &lt;&lt; "[WARN] Could not return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 358 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | return 8; | Control transfer | Executes return 8; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 361 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 363 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | &lt;&lt; "[PASS] walking mode accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] walking mode accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 365 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | &lt;&lt; "[PASS] intended-left Move() accepted" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 369 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | &lt;&lt; "[PASS] intended-left stop accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] intended-left stop accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 373 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | &lt;&lt; "[PASS] intended-right Move() accepted" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 377 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | &lt;&lt; "[PASS] intended-right stop accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] intended-right stop accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 381 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 382 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 383 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | &lt;&lt; "[PASS] returned to kPrepare" | JSX or markup | Contributes &lt;&lt; "[PASS] returned to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 385 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 388 | &lt;&lt; "[IMPORTANT] Physically confirm whether +vy is LEFT." | JSX or markup | Contributes &lt;&lt; "[IMPORTANT] Physically confirm whether +vy is LEFT." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 389 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 391 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | &lt;&lt; "[PASS] Section 14 real API path" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 14 real API path" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 393 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 396 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

