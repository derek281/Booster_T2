# Source atlas · Part 78

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_077.md) · [Next part](part_079.md)

<a id="f-722bc0fded3140"></a>

#### 10.981 Booster_T2/src/core/booster_sdk_robot.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 330 lines.
- Role booster sdk robot — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_sdk_robot.hpp](part_075.md#f-b37410d3f4cd2b).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/booster_sdk_robot.hpp"
    2  
    3  #include <cmath>
    4  #include <iostream>
    5  
    6  #include <booster/robot/b1/b1_loco_client.hpp>
    7  #include <booster/robot/channel/channel_factory.hpp>
    8  #include <booster/robot/rpc/error.hpp>
    9  
   10  namespace booster_t2 {
   11  
   12  namespace {
   13  
   14  bool RpcOk(int32_t code)
   15  {
   16      return
   17          code ==
   18          booster::robot::kRpcStatusCodeSuccess;
   19  }
   20  
   21  }
   22  
   23  BoosterSdkRobot::BoosterSdkRobot() = default;
   24  
   25  BoosterSdkRobot::~BoosterSdkRobot()
   26  {
   27      shutdown();
   28  }
   29  
   30  bool BoosterSdkRobot::initialize(
   31      const RobotConfig& config)
   32  {
   33      config_ = config;
   34  
   35      state_.connected = false;
   36      state_.mode = "OFFLINE";
   37      state_.status = "HARDWARE_DISABLED";
   38  
   39      transport_initialized_ = false;
   40      loco_client_.reset();
   41  
   42      /*
   43       * Safe default:
   44       *
   45       * Do not create DDS transport or a vendor command client unless
   46       * hardware access was explicitly enabled in configuration.
   47       */
   48      if (!config_.enable_hardware)
   49      {
   50          std::cout
   51              << "[INFO] Booster hardware access disabled"
   52              << std::endl;
   53  
   54          std::cout
   55              << "[INFO] DDS transport was NOT initialized"
   56              << std::endl;
   57  
   58          return true;
   59      }
   60  
   61      if (config_.network_interface.empty())
   62      {
   63          std::cerr
   64              << "[BLOCKED] Booster network interface is empty"
   65              << std::endl;
   66  
   67          state_.status =
   68              "INVALID_NETWORK_INTERFACE";
   69  
   70          return false;
   71      }
   72  
   73      /*
   74       * Official Booster SDK transport.
   75       *
   76       * This does not itself command robot motion.
   77       */
   78      booster::robot::ChannelFactory::Instance()->Init(
   79          config_.domain_id,
   80          config_.network_interface);
   81  
   82      transport_initialized_ = true;
   83  
   84      loco_client_ =
   85          std::make_unique<
   86              booster::robot::b1::B1LocoClient>();
   87  
   88      loco_client_->Init();
   89  
   90      if (!loco_client_->WaitForService(3000))
   91      {
   92          std::cerr
   93              << "[BLOCKED] B1LocoClient service unavailable"
   94              << std::endl;
   95  
   96          state_.connected = false;
   97          state_.mode = "OFFLINE";
   98          state_.status = "LOCO_SERVICE_UNAVAILABLE";
   99  
  100          loco_client_.reset();
  101  
  102          return false;
  103      }
  104  
  105      /*
  106       * Read the factory controller mode as the initial connectivity
  107       * verification. No mode transition is requested here.
  108       */
  109      booster::robot::b1::GetModeResponse mode;
  110  
  111      const int32_t mode_rc =
  112          loco_client_->GetMode(mode);
  113  
  114      if (!RpcOk(mode_rc))
  115      {
  116          std::cerr
  117              << "[BLOCKED] Initial GetMode() failed: "
  118              << mode_rc
  119              << std::endl;
  120  
  121          state_.connected = false;
  122          state_.mode = "UNKNOWN";
  123          state_.status = "MODE_QUERY_FAILED";
  124  
  125          loco_client_.reset();
  126  
  127          return false;
  128      }
  129  
  130      state_.connected = true;
  131  
  132      state_.mode =
  133          std::to_string(
  134              static_cast<int>(
  135                  mode.mode_));
  136  
  137      state_.status =
  138          config_.enable_commands
  139              ? "CONNECTED_COMMANDS_CONFIGURED"
  140              : "CONNECTED_READ_ONLY";
  141  
  142      std::cout
  143          << "[PASS] Booster B1LocoClient connected"
  144          << std::endl;
  145  
  146      std::cout
  147          << "[INFO] Physical command configuration: "
  148          << (
  149              config_.enable_commands
  150                  ? "enabled"
  151                  : "disabled")
  152          << std::endl;
  153  
  154      return true;
  155  }
  156  
  157  bool BoosterSdkRobot::isConnected() const
  158  {
  159      return state_.connected;
  160  }
  161  
  162  RobotState BoosterSdkRobot::getState() const
  163  {
  164      return state_;
  165  }
  166  
  167  void BoosterSdkRobot::shutdown()
  168  {
  169      /*
  170       * Do not invent a vendor DDS shutdown primitive.
  171       *
  172       * The current local SDK contract used by this project establishes
  173       * ChannelFactory::Init(), but this stage does not claim a matching
  174       * transport teardown API.
  175       *
  176       * Dropping the command client prevents further calls through this
  177       * adapter. Process-global DDS ownership remains a process-lifecycle
  178       * concern.
  179       */
  180      loco_client_.reset();
  181  
  182      state_.connected = false;
  183  
  184      if (transport_initialized_)
  185      {
  186          transport_initialized_ = false;
  187      }
  188  
  189      if (state_.status != "HARDWARE_DISABLED")
  190      {
  191          state_.status = "SHUTDOWN";
  192      }
  193  }
  194  
  195  bool BoosterSdkRobot::commandsEnabled() const
  196  {
  197      return
  198          config_.enable_hardware &&
  199          config_.enable_commands &&
  200          transport_initialized_ &&
  201          state_.connected &&
  202          static_cast<bool>(loco_client_);
  203  }
  204  
  205  bool BoosterSdkRobot::stop()
  206  {
  207      if (!commandsEnabled())
  208      {
  209          std::cerr
  210              << "[BLOCKED] stop(): Booster command interface disabled"
  211              << std::endl;
  212  
  213          return false;
  214      }
  215  
  216      /*
  217       * Verified high-level locomotion stop contract:
  218       *
  219       * zero velocity through B1LocoClient::Move().
  220       *
  221       * No LowCmd, MotorCmd, joint or torque command is used.
  222       */
  223      const int32_t rc =
  224          loco_client_->Move(
  225              0.0F,
  226              0.0F,
  227              0.0F);
  228  
  229      if (!RpcOk(rc))
  230      {
  231          std::cerr
  232              << "[FAIL] Booster stop Move(0,0,0) rc="
  233              << rc
  234              << std::endl;
  235  
  236          return false;
  237      }
  238  
  239      return true;
  240  }
  241  
  242  bool BoosterSdkRobot::move(
  243      double vx,
  244      double vy,
  245      double vyaw)
  246  {
  247      if (!commandsEnabled())
  248      {
  249          std::cerr
  250              << "[BLOCKED] move(): Booster command interface disabled"
  251              << std::endl;
  252  
  253          return false;
  254      }
  255  
  256      if (
  257          !std::isfinite(vx) ||
  258          !std::isfinite(vy) ||
  259          !std::isfinite(vyaw))
  260      {
  261          std::cerr
  262              << "[BLOCKED] move(): non-finite velocity"
  263              << std::endl;
  264  
  265          return false;
  266      }
  267  
  268      /*
  269       * Thin official SDK adapter only.
  270       *
  271       * Authorization, deadman, command limits and watchdog logic belong
  272       * to the supervisory layers above this class.
  273       *
  274       * Do NOT add:
  275       *   LowCmd
  276       *   MotorCmd
  277       *   joint commands
  278       *   torque control
  279       *   gait generation
  280       *   balance control
  281       */
  282      const int32_t rc =
  283          loco_client_->Move(
  284              static_cast<float>(vx),
  285              static_cast<float>(vy),
  286              static_cast<float>(vyaw));
  287  
  288      if (!RpcOk(rc))
  289      {
  290          std::cerr
  291              << "[FAIL] Booster Move() rc="
  292              << rc
  293              << std::endl;
  294  
  295          /*
  296           * Best-effort high-level stop after a rejected/failed Move().
  297           */
  298          const int32_t stop_rc =
  299              loco_client_->Move(
  300                  0.0F,
  301                  0.0F,
  302                  0.0F);
  303  
  304          std::cerr
  305              << "[INFO] stop-after-failure rc="
  306              << stop_rc
  307              << std::endl;
  308  
  309          return false;
  310      }
  311  
  312      return true;
  313  }
  314  
  315  bool BoosterSdkRobot::hardwareEnabled() const
  316  {
  317      return config_.enable_hardware;
  318  }
  319  
  320  bool BoosterSdkRobot::sdkTransportInitialized() const
  321  {
  322      return transport_initialized_;
  323  }
  324  
  325  const RobotConfig& BoosterSdkRobot::config() const
  326  {
  327      return config_;
  328  }
  329  
  330  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/booster_sdk_robot.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_sdk_robot.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/robot/rpc/error.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/error.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | bool RpcOk(int32_t code) | Call, signature or argument list | Uses RpcOk in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RpcOk |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | code == | Statement / continuation | Contributes code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | booster::robot::kRpcStatusCodeSuccess; | Statement / continuation | Contributes booster::robot::kRpcStatusCodeSuccess; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | BoosterSdkRobot::BoosterSdkRobot() = default; | Assignment / declaration | Sets or initializes state with BoosterSdkRobot::BoosterSdkRobot() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | BoosterSdkRobot::~BoosterSdkRobot() | Call, signature or argument list | Uses BoosterSdkRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | shutdown(); | Call, signature or argument list | Uses shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | shutdown |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | bool BoosterSdkRobot::initialize( | Call, signature or argument list | Uses BoosterSdkRobot::initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::initialize |
| 31 | const RobotConfig& config) | Statement / continuation | Contributes const RobotConfig& config) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | config_ = config; | Assignment / declaration | Sets or initializes state with config_ = config;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | state_.connected = false; | Assignment / declaration | Sets or initializes state with state_.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | state_.mode = "OFFLINE"; | Assignment / declaration | Sets or initializes state with state_.mode = "OFFLINE";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | state_.status = "HARDWARE_DISABLED"; | Assignment / declaration | Sets or initializes state with state_.status = "HARDWARE_DISABLED";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | transport_initialized_ = false; | Assignment / declaration | Sets or initializes state with transport_initialized_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | loco_client_.reset(); | Call, signature or argument list | Uses loco_client_.reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loco_client_.reset |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | * Safe default: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | * Do not create DDS transport or a vendor command client unless | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * hardware access was explicitly enabled in configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | if (!config_.enable_hardware) | Branch, loop or handler | Controls the following block with if (!config_.enable_hardware). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | &lt;&lt; "[INFO] Booster hardware access disabled" | JSX or markup | Contributes &lt;&lt; "[INFO] Booster hardware access disabled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;&lt; "[INFO] DDS transport was NOT initialized" | JSX or markup | Contributes &lt;&lt; "[INFO] DDS transport was NOT initialized" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if (config_.network_interface.empty()) | Branch, loop or handler | Controls the following block with if (config_.network_interface.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "[BLOCKED] Booster network interface is empty" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] Booster network interface is empty" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | state_.status = | Statement / continuation | Contributes state_.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "INVALID_NETWORK_INTERFACE"; | Statement / continuation | Contributes "INVALID_NETWORK_INTERFACE"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | * Official Booster SDK transport. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | * This does not itself command robot motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 79 | config_.domain_id, | Statement / continuation | Contributes config_.domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | config_.network_interface); | Statement / continuation | Contributes config_.network_interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | transport_initialized_ = true; | Assignment / declaration | Sets or initializes state with transport_initialized_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | loco_client_ = | Statement / continuation | Contributes loco_client_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | std::make_unique&lt; | Statement / continuation | Contributes std::make_unique&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | booster::robot::b1::B1LocoClient&gt;(); | Call, signature or argument list | Uses booster::robot::b1::B1LocoClient&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::b1::B1LocoClient&gt; |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | loco_client_-&gt;Init(); | Call, signature or argument list | Uses &gt;Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;Init |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | if (!loco_client_-&gt;WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!loco_client_-&gt;WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | &lt;&lt; "[BLOCKED] B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | state_.connected = false; | Assignment / declaration | Sets or initializes state with state_.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | state_.mode = "OFFLINE"; | Assignment / declaration | Sets or initializes state with state_.mode = "OFFLINE";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | state_.status = "LOCO_SERVICE_UNAVAILABLE"; | Assignment / declaration | Sets or initializes state with state_.status = "LOCO_SERVICE_UNAVAILABLE";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | loco_client_.reset(); | Call, signature or argument list | Uses loco_client_.reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loco_client_.reset |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | * Read the factory controller mode as the initial connectivity | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | * verification. No mode transition is requested here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | loco_client_-&gt;GetMode(mode); | Call, signature or argument list | Uses &gt;GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;GetMode |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | if (!RpcOk(mode_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(mode_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | &lt;&lt; "[BLOCKED] Initial GetMode() failed: " | Call, signature or argument list | Uses GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GetMode |
| 118 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | state_.connected = false; | Assignment / declaration | Sets or initializes state with state_.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | state_.mode = "UNKNOWN"; | Assignment / declaration | Sets or initializes state with state_.mode = "UNKNOWN";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | state_.status = "MODE_QUERY_FAILED"; | Assignment / declaration | Sets or initializes state with state_.status = "MODE_QUERY_FAILED";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | loco_client_.reset(); | Call, signature or argument list | Uses loco_client_.reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loco_client_.reset |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | state_.connected = true; | Assignment / declaration | Sets or initializes state with state_.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | state_.mode = | Statement / continuation | Contributes state_.mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | std::to_string( | Call, signature or argument list | Uses std::to_string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::to_string |
| 134 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 135 | mode.mode_)); | Statement / continuation | Contributes mode.mode_)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | state_.status = | Statement / continuation | Contributes state_.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | config_.enable_commands | Statement / continuation | Contributes config_.enable_commands to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | ? "CONNECTED_COMMANDS_CONFIGURED" | Statement / continuation | Contributes ? "CONNECTED_COMMANDS_CONFIGURED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | : "CONNECTED_READ_ONLY"; | Statement / continuation | Contributes : "CONNECTED_READ_ONLY"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | &lt;&lt; "[PASS] Booster B1LocoClient connected" | JSX or markup | Contributes &lt;&lt; "[PASS] Booster B1LocoClient connected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | &lt;&lt; "[INFO] Physical command configuration: " | JSX or markup | Contributes &lt;&lt; "[INFO] Physical command configuration: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | config_.enable_commands | Statement / continuation | Contributes config_.enable_commands to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | ? "enabled" | Statement / continuation | Contributes ? "enabled" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | : "disabled") | Statement / continuation | Contributes : "disabled") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 155 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | bool BoosterSdkRobot::isConnected() const | Call, signature or argument list | Uses BoosterSdkRobot::isConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::isConnected |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | return state_.connected; | Control transfer | Executes return state_.connected; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 160 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | RobotState BoosterSdkRobot::getState() const | Call, signature or argument list | Uses BoosterSdkRobot::getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::getState |
| 163 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | return state_; | Control transfer | Executes return state_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | void BoosterSdkRobot::shutdown() | Call, signature or argument list | Uses BoosterSdkRobot::shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::shutdown |
| 168 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 170 | * Do not invent a vendor DDS shutdown primitive. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 171 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | * The current local SDK contract used by this project establishes | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | * ChannelFactory::Init(), but this stage does not claim a matching | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | * transport teardown API. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | * Dropping the command client prevents further calls through this | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 | * adapter. Process-global DDS ownership remains a process-lifecycle | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | * concern. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | loco_client_.reset(); | Call, signature or argument list | Uses loco_client_.reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loco_client_.reset |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | state_.connected = false; | Assignment / declaration | Sets or initializes state with state_.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | if (transport_initialized_) | Branch, loop or handler | Controls the following block with if (transport_initialized_). | Can change which calls and state updates execute. | Enclosing implementation |
| 185 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | transport_initialized_ = false; | Assignment / declaration | Sets or initializes state with transport_initialized_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 187 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | if (state_.status != "HARDWARE_DISABLED") | Branch, loop or handler | Controls the following block with if (state_.status != "HARDWARE_DISABLED"). | Can change which calls and state updates execute. | Enclosing implementation |
| 190 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | state_.status = "SHUTDOWN"; | Assignment / declaration | Sets or initializes state with state_.status = "SHUTDOWN";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 192 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | bool BoosterSdkRobot::commandsEnabled() const | Call, signature or argument list | Uses BoosterSdkRobot::commandsEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::commandsEnabled |
| 196 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | config_.enable_hardware && | Statement / continuation | Contributes config_.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | config_.enable_commands && | Statement / continuation | Contributes config_.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | transport_initialized_ && | Statement / continuation | Contributes transport_initialized_ && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | state_.connected && | Statement / continuation | Contributes state_.connected && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | static_cast&lt;bool&gt;(loco_client_); | Call, signature or argument list | Uses bool&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | bool&gt; |
| 203 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | bool BoosterSdkRobot::stop() | Call, signature or argument list | Uses BoosterSdkRobot::stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::stop |
| 206 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | if (!commandsEnabled()) | Branch, loop or handler | Controls the following block with if (!commandsEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 208 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | &lt;&lt; "[BLOCKED] stop(): Booster command interface disabled" | Call, signature or argument list | Uses stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop |
| 211 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 214 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 217 | * Verified high-level locomotion stop contract: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 218 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | * zero velocity through B1LocoClient::Move(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 220 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | * No LowCmd, MotorCmd, joint or torque command is used. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 222 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 223 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | loco_client_-&gt;Move( | Call, signature or argument list | Uses &gt;Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;Move |
| 225 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | if (!RpcOk(rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 230 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | &lt;&lt; "[FAIL] Booster stop Move(0,0,0) rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "[FAIL] Booster stop Move(0,0,0) rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 233 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 237 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 240 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | bool BoosterSdkRobot::move( | Call, signature or argument list | Uses BoosterSdkRobot::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::move |
| 243 | double vx, | Statement / continuation | Contributes double vx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | double vy, | Statement / continuation | Contributes double vy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | double vyaw) | Statement / continuation | Contributes double vyaw) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | if (!commandsEnabled()) | Branch, loop or handler | Controls the following block with if (!commandsEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 248 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | &lt;&lt; "[BLOCKED] move(): Booster command interface disabled" | Call, signature or argument list | Uses move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move |
| 251 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 254 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 257 | !std::isfinite(vx) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 258 | !std::isfinite(vy) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 259 | !std::isfinite(vyaw)) | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 260 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | &lt;&lt; "[BLOCKED] move(): non-finite velocity" | Call, signature or argument list | Uses move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move |
| 263 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 266 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 269 | * Thin official SDK adapter only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | * Authorization, deadman, command limits and watchdog logic belong | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | * to the supervisory layers above this class. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 273 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | * Do NOT add: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | *   LowCmd | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 | *   MotorCmd | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 | *   joint commands | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 | *   torque control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 279 | *   gait generation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 280 | *   balance control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 281 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 282 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | loco_client_-&gt;Move( | Call, signature or argument list | Uses &gt;Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;Move |
| 284 | static_cast&lt;float&gt;(vx), | Call, signature or argument list | Uses float&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt; |
| 285 | static_cast&lt;float&gt;(vy), | Call, signature or argument list | Uses float&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt; |
| 286 | static_cast&lt;float&gt;(vyaw)); | Call, signature or argument list | Uses float&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt; |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | if (!RpcOk(rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 289 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | &lt;&lt; "[FAIL] Booster Move() rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "[FAIL] Booster Move() rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 292 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 293 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 296 | * Best-effort high-level stop after a rejected/failed Move(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 297 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 298 | const int32_t stop_rc = | Statement / continuation | Contributes const int32_t stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | loco_client_-&gt;Move( | Call, signature or argument list | Uses &gt;Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;Move |
| 300 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | &lt;&lt; "[INFO] stop-after-failure rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "[INFO] stop-after-failure rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 306 | &lt;&lt; stop_rc | JSX or markup | Contributes &lt;&lt; stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 307 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 310 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 313 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | bool BoosterSdkRobot::hardwareEnabled() const | Call, signature or argument list | Uses BoosterSdkRobot::hardwareEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::hardwareEnabled |
| 316 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | return config_.enable_hardware; | Control transfer | Executes return config_.enable_hardware; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 318 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | bool BoosterSdkRobot::sdkTransportInitialized() const | Call, signature or argument list | Uses BoosterSdkRobot::sdkTransportInitialized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::sdkTransportInitialized |
| 321 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | return transport_initialized_; | Control transfer | Executes return transport_initialized_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 323 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | const RobotConfig& BoosterSdkRobot::config() const | Call, signature or argument list | Uses BoosterSdkRobot::config in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot::config |
| 326 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 | return config_; | Control transfer | Executes return config_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 328 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6188cec9571583"></a>

#### 10.982 Booster_T2/src/core/booster_t2_wrapper.cpp

- Package and format — · cpp · mode depends on caller. 559 lines.
- Role booster t2 wrapper — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_t2_wrapper.hpp](part_075.md#f-3993faa9c5616f).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/booster_t2_wrapper.hpp"
    2  
    3  #include <cmath>
    4  #include <utility>
    5  
    6  
    7  namespace booster_t2
    8  {
    9  
   10  
   11  BoosterT2Wrapper::BoosterT2Wrapper() = default;
   12  
   13  
   14  bool
   15  BoosterT2Wrapper::Initialize(
   16      const std::string& backend_name
   17  )
   18  {
   19      if(backend_name.empty())
   20      {
   21          return false;
   22      }
   23  
   24  
   25      backend_name_ =
   26          backend_name;
   27  
   28  
   29      initialized_ =
   30          true;
   31  
   32  
   33      execution_enabled_ =
   34          false;
   35  
   36  
   37      if(
   38          application_state_machine_.State() ==
   39          ApplicationState::STARTUP)
   40      {
   41          if(
   42              !application_state_machine_.TransitionTo(
   43                  ApplicationState::IDLE,
   44                  "wrapper initialized"))
   45          {
   46              initialized_ =
   47                  false;
   48  
   49              return false;
   50          }
   51      }
   52  
   53  
   54      return true;
   55  }
   56  
   57  
   58  bool
   59  BoosterT2Wrapper::SetExecutionEnabled(
   60      bool enabled
   61  )
   62  {
   63      if(!initialized_)
   64      {
   65          return false;
   66      }
   67  
   68  
   69      execution_enabled_ =
   70          enabled;
   71  
   72  
   73      return true;
   74  }
   75  
   76  
   77  bool
   78  BoosterT2Wrapper::ExecutionEnabled() const
   79  {
   80      return execution_enabled_;
   81  }
   82  
   83  
   84  bool
   85  BoosterT2Wrapper::SetApplicationState(
   86      ApplicationState state,
   87      const std::string& reason
   88  )
   89  {
   90      if(!initialized_)
   91      {
   92          return false;
   93      }
   94  
   95  
   96      return
   97          application_state_machine_.TransitionTo(
   98              state,
   99              reason);
  100  }
  101  
  102  
  103  ApplicationState
  104  BoosterT2Wrapper::ApplicationStateValue() const
  105  {
  106      return
  107          application_state_machine_.State();
  108  }
  109  
  110  
  111  void
  112  BoosterT2Wrapper::SetCapabilities(
  113      const WrapperCapabilities& capabilities
  114  )
  115  {
  116      capabilities_ =
  117          capabilities;
  118  }
  119  
  120  
  121  const WrapperCapabilities&
  122  BoosterT2Wrapper::Capabilities() const
  123  {
  124      return capabilities_;
  125  }
  126  
  127  
  128  void
  129  BoosterT2Wrapper::SetBackend(
  130      WrapperOperation operation,
  131      WrapperBackend backend
  132  )
  133  {
  134      switch(operation)
  135      {
  136          case WrapperOperation::STOP:
  137              stop_backend_ =
  138                  std::move(backend);
  139              return;
  140  
  141          case WrapperOperation::POSTURE:
  142              posture_backend_ =
  143                  std::move(backend);
  144              return;
  145  
  146          case WrapperOperation::LOCOMOTION:
  147              locomotion_backend_ =
  148                  std::move(backend);
  149              return;
  150  
  151          case WrapperOperation::BUILTIN_ACTION:
  152              builtin_action_backend_ =
  153                  std::move(backend);
  154              return;
  155  
  156          case WrapperOperation::HEAD:
  157              head_backend_ =
  158                  std::move(backend);
  159              return;
  160  
  161          case WrapperOperation::GRIPPER:
  162              gripper_backend_ =
  163                  std::move(backend);
  164              return;
  165  
  166          case WrapperOperation::DEXTEROUS_HAND:
  167              dexterous_hand_backend_ =
  168                  std::move(backend);
  169              return;
  170      }
  171  }
  172  
  173  
  174  WrapperOperationResult
  175  BoosterT2Wrapper::Request(
  176      const WrapperOperationRequest& request
  177  )
  178  {
  179      if(!initialized_)
  180      {
  181          return MakeResult(
  182              request.operation,
  183              WrapperResultCode::NOT_INITIALIZED,
  184              false,
  185              false,
  186              "wrapper not initialized");
  187      }
  188  
  189  
  190      if(
  191          request.operation !=
  192              WrapperOperation::STOP &&
  193          application_state_machine_.State() !=
  194              ApplicationState::ACTIVE)
  195      {
  196          return MakeResult(
  197              request.operation,
  198              WrapperResultCode::
  199                  APPLICATION_STATE_REJECTED,
  200              false,
  201              false,
  202              "application state is not ACTIVE");
  203      }
  204  
  205  
  206      if(
  207          request.operation !=
  208              WrapperOperation::STOP &&
  209          !CapabilityAvailable(
  210              request.operation))
  211      {
  212          return MakeResult(
  213              request.operation,
  214              WrapperResultCode::
  215                  BACKEND_UNAVAILABLE,
  216              false,
  217              false,
  218              "capability unavailable");
  219      }
  220  
  221  
  222      if(
  223          !std::isfinite(request.value_a) ||
  224          !std::isfinite(request.value_b) ||
  225          !std::isfinite(request.value_c))
  226      {
  227          return MakeResult(
  228              request.operation,
  229              WrapperResultCode::
  230                  INVALID_REQUEST,
  231              false,
  232              false,
  233              "non-finite request value");
  234      }
  235  
  236  
  237      if(!request.execute)
  238      {
  239          return MakeResult(
  240              request.operation,
  241              WrapperResultCode::SUCCESS,
  242              true,
  243              false,
  244              "validated dry-run request");
  245      }
  246  
  247  
  248      if(!execution_enabled_)
  249      {
  250          return MakeResult(
  251              request.operation,
  252              WrapperResultCode::
  253                  EXECUTION_DISABLED,
  254              false,
  255              false,
  256              "wrapper execution disabled");
  257      }
  258  
  259  
  260      WrapperBackend* backend =
  261          BackendFor(
  262              request.operation);
  263  
  264  
  265      if(
  266          backend == nullptr ||
  267          !(*backend))
  268      {
  269          return MakeResult(
  270              request.operation,
  271              WrapperResultCode::
  272                  BACKEND_UNAVAILABLE,
  273              false,
  274              false,
  275              "operation backend unavailable");
  276      }
  277  
  278  
  279      std::string reason;
  280  
  281  
  282      const bool backend_ok =
  283          (*backend)(
  284              request,
  285              reason);
  286  
  287  
  288      if(!backend_ok)
  289      {
  290          if(reason.empty())
  291          {
  292              reason =
  293                  "backend rejected request";
  294          }
  295  
  296  
  297          return MakeResult(
  298              request.operation,
  299              WrapperResultCode::
  300                  BACKEND_REJECTED,
  301              false,
  302              false,
  303              reason);
  304      }
  305  
  306  
  307      if(reason.empty())
  308      {
  309          reason =
  310              "backend accepted request";
  311      }
  312  
  313  
  314      return MakeResult(
  315          request.operation,
  316          WrapperResultCode::SUCCESS,
  317          true,
  318          true,
  319          reason);
  320  }
  321  
  322  
  323  WrapperStatusSnapshot
  324  BoosterT2Wrapper::Status() const
  325  {
  326      WrapperStatusSnapshot status;
  327  
  328  
  329      status.initialized =
  330          initialized_;
  331  
  332  
  333      status.execution_enabled =
  334          execution_enabled_;
  335  
  336  
  337      status.application_state =
  338          application_state_machine_.State();
  339  
  340  
  341      status.backend_name =
  342          backend_name_;
  343  
  344  
  345      status.operation_count =
  346          history_.size();
  347  
  348  
  349      return status;
  350  }
  351  
  352  
  353  const std::vector<WrapperOperationResult>&
  354  BoosterT2Wrapper::History() const
  355  {
  356      return history_;
  357  }
  358  
  359  
  360  bool
  361  BoosterT2Wrapper::Initialized() const
  362  {
  363      return initialized_;
  364  }
  365  
  366  
  367  const std::string&
  368  BoosterT2Wrapper::BackendName() const
  369  {
  370      return backend_name_;
  371  }
  372  
  373  
  374  const char*
  375  BoosterT2Wrapper::OperationName(
  376      WrapperOperation operation
  377  )
  378  {
  379      switch(operation)
  380      {
  381          case WrapperOperation::STOP:
  382              return "STOP";
  383  
  384          case WrapperOperation::POSTURE:
  385              return "POSTURE";
  386  
  387          case WrapperOperation::LOCOMOTION:
  388              return "LOCOMOTION";
  389  
  390          case WrapperOperation::BUILTIN_ACTION:
  391              return "BUILTIN_ACTION";
  392  
  393          case WrapperOperation::HEAD:
  394              return "HEAD";
  395  
  396          case WrapperOperation::GRIPPER:
  397              return "GRIPPER";
  398  
  399          case WrapperOperation::DEXTEROUS_HAND:
  400              return "DEXTEROUS_HAND";
  401      }
  402  
  403  
  404      return "UNKNOWN";
  405  }
  406  
  407  
  408  const char*
  409  BoosterT2Wrapper::ResultCodeName(
  410      WrapperResultCode code
  411  )
  412  {
  413      switch(code)
  414      {
  415          case WrapperResultCode::SUCCESS:
  416              return "SUCCESS";
  417  
  418          case WrapperResultCode::NOT_INITIALIZED:
  419              return "NOT_INITIALIZED";
  420  
  421          case WrapperResultCode::
  422              APPLICATION_STATE_REJECTED:
  423              return "APPLICATION_STATE_REJECTED";
  424  
  425          case WrapperResultCode::
  426              EXECUTION_DISABLED:
  427              return "EXECUTION_DISABLED";
  428  
  429          case WrapperResultCode::
  430              BACKEND_UNAVAILABLE:
  431              return "BACKEND_UNAVAILABLE";
  432  
  433          case WrapperResultCode::
  434              INVALID_REQUEST:
  435              return "INVALID_REQUEST";
  436  
  437          case WrapperResultCode::
  438              BACKEND_REJECTED:
  439              return "BACKEND_REJECTED";
  440      }
  441  
  442  
  443      return "UNKNOWN";
  444  }
  445  
  446  
  447  bool
  448  BoosterT2Wrapper::CapabilityAvailable(
  449      WrapperOperation operation
  450  ) const
  451  {
  452      switch(operation)
  453      {
  454          case WrapperOperation::STOP:
  455              return true;
  456  
  457          case WrapperOperation::POSTURE:
  458              return capabilities_.posture;
  459  
  460          case WrapperOperation::LOCOMOTION:
  461              return capabilities_.locomotion;
  462  
  463          case WrapperOperation::BUILTIN_ACTION:
  464              return capabilities_.builtin_action;
  465  
  466          case WrapperOperation::HEAD:
  467              return capabilities_.head;
  468  
  469          case WrapperOperation::GRIPPER:
  470              return capabilities_.gripper;
  471  
  472          case WrapperOperation::DEXTEROUS_HAND:
  473              return capabilities_.dexterous_hand;
  474      }
  475  
  476  
  477      return false;
  478  }
  479  
  480  
  481  WrapperBackend*
  482  BoosterT2Wrapper::BackendFor(
  483      WrapperOperation operation
  484  )
  485  {
  486      switch(operation)
  487      {
  488          case WrapperOperation::STOP:
  489              return &stop_backend_;
  490  
  491          case WrapperOperation::POSTURE:
  492              return &posture_backend_;
  493  
  494          case WrapperOperation::LOCOMOTION:
  495              return &locomotion_backend_;
  496  
  497          case WrapperOperation::BUILTIN_ACTION:
  498              return &builtin_action_backend_;
  499  
  500          case WrapperOperation::HEAD:
  501              return &head_backend_;
  502  
  503          case WrapperOperation::GRIPPER:
  504              return &gripper_backend_;
  505  
  506          case WrapperOperation::DEXTEROUS_HAND:
  507              return &dexterous_hand_backend_;
  508      }
  509  
  510  
  511      return nullptr;
  512  }
  513  
  514  
  515  WrapperOperationResult
  516  BoosterT2Wrapper::MakeResult(
  517      WrapperOperation operation,
  518      WrapperResultCode code,
  519      bool accepted,
  520      bool executed,
  521      const std::string& reason
  522  )
  523  {
  524      WrapperOperationResult result;
  525  
  526  
  527      result.sequence =
  528          ++operation_sequence_;
  529  
  530  
  531      result.operation =
  532          operation;
  533  
  534  
  535      result.code =
  536          code;
  537  
  538  
  539      result.accepted =
  540          accepted;
  541  
  542  
  543      result.executed =
  544          executed;
  545  
  546  
  547      result.reason =
  548          reason;
  549  
  550  
  551      history_.push_back(
  552          result);
  553  
  554  
  555      return result;
  556  }
  557  
  558  
  559  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/booster_t2_wrapper.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;utility&gt; | Preprocessor directive | Applies #include &lt;utility&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | BoosterT2Wrapper::BoosterT2Wrapper() = default; | Assignment / declaration | Sets or initializes state with BoosterT2Wrapper::BoosterT2Wrapper() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | BoosterT2Wrapper::Initialize( | Call, signature or argument list | Uses BoosterT2Wrapper::Initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::Initialize |
| 16 | const std::string& backend_name | Statement / continuation | Contributes const std::string& backend_name to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | if(backend_name.empty()) | Branch, loop or handler | Controls the following block with if(backend_name.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | backend_name_ = | Statement / continuation | Contributes backend_name_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | backend_name; | Statement / continuation | Contributes backend_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | initialized_ = | Statement / continuation | Contributes initialized_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | execution_enabled_ = | Statement / continuation | Contributes execution_enabled_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | application_state_machine_.State() == | Call, signature or argument list | Uses application_state_machine_.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | application_state_machine_.State |
| 39 | ApplicationState::STARTUP) | Statement / continuation | Contributes ApplicationState::STARTUP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | !application_state_machine_.TransitionTo( | Call, signature or argument list | Uses application_state_machine_.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | application_state_machine_.TransitionTo |
| 43 | ApplicationState::IDLE, | Statement / continuation | Contributes ApplicationState::IDLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "wrapper initialized")) | Statement / continuation | Contributes "wrapper initialized")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | initialized_ = | Statement / continuation | Contributes initialized_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | BoosterT2Wrapper::SetExecutionEnabled( | Call, signature or argument list | Uses BoosterT2Wrapper::SetExecutionEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::SetExecutionEnabled |
| 60 | bool enabled | Statement / continuation | Contributes bool enabled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | if(!initialized_) | Branch, loop or handler | Controls the following block with if(!initialized_). | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | execution_enabled_ = | Statement / continuation | Contributes execution_enabled_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | enabled; | Statement / continuation | Contributes enabled; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | BoosterT2Wrapper::ExecutionEnabled() const | Call, signature or argument list | Uses BoosterT2Wrapper::ExecutionEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::ExecutionEnabled |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | return execution_enabled_; | Control transfer | Executes return execution_enabled_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | BoosterT2Wrapper::SetApplicationState( | Call, signature or argument list | Uses BoosterT2Wrapper::SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::SetApplicationState |
| 86 | ApplicationState state, | Statement / continuation | Contributes ApplicationState state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | const std::string& reason | Statement / continuation | Contributes const std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | if(!initialized_) | Branch, loop or handler | Controls the following block with if(!initialized_). | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | application_state_machine_.TransitionTo( | Call, signature or argument list | Uses application_state_machine_.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | application_state_machine_.TransitionTo |
| 98 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | reason); | Statement / continuation | Contributes reason); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | ApplicationState | Statement / continuation | Contributes ApplicationState to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | BoosterT2Wrapper::ApplicationStateValue() const | Call, signature or argument list | Uses BoosterT2Wrapper::ApplicationStateValue in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::ApplicationStateValue |
| 105 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | application_state_machine_.State(); | Call, signature or argument list | Uses application_state_machine_.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | application_state_machine_.State |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | BoosterT2Wrapper::SetCapabilities( | Call, signature or argument list | Uses BoosterT2Wrapper::SetCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::SetCapabilities |
| 113 | const WrapperCapabilities& capabilities | Statement / continuation | Contributes const WrapperCapabilities& capabilities to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | capabilities_ = | Statement / continuation | Contributes capabilities_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | capabilities; | Statement / continuation | Contributes capabilities; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | const WrapperCapabilities& | Statement / continuation | Contributes const WrapperCapabilities& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | BoosterT2Wrapper::Capabilities() const | Call, signature or argument list | Uses BoosterT2Wrapper::Capabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::Capabilities |
| 123 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | return capabilities_; | Control transfer | Executes return capabilities_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | BoosterT2Wrapper::SetBackend( | Call, signature or argument list | Uses BoosterT2Wrapper::SetBackend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::SetBackend |
| 130 | WrapperOperation operation, | Statement / continuation | Contributes WrapperOperation operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | WrapperBackend backend | Statement / continuation | Contributes WrapperBackend backend to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | switch(operation) | Branch, loop or handler | Controls the following block with switch(operation). | Can change which calls and state updates execute. | Enclosing implementation |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | case WrapperOperation::STOP: | Branch, loop or handler | Controls the following block with case WrapperOperation::STOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 137 | stop_backend_ = | Statement / continuation | Contributes stop_backend_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | std::move(backend); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 139 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | case WrapperOperation::POSTURE: | Branch, loop or handler | Controls the following block with case WrapperOperation::POSTURE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 142 | posture_backend_ = | Statement / continuation | Contributes posture_backend_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | std::move(backend); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 144 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | case WrapperOperation::LOCOMOTION: | Branch, loop or handler | Controls the following block with case WrapperOperation::LOCOMOTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 147 | locomotion_backend_ = | Statement / continuation | Contributes locomotion_backend_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | std::move(backend); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 149 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | case WrapperOperation::BUILTIN_ACTION: | Branch, loop or handler | Controls the following block with case WrapperOperation::BUILTIN_ACTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 152 | builtin_action_backend_ = | Statement / continuation | Contributes builtin_action_backend_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | std::move(backend); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 154 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | case WrapperOperation::HEAD: | Branch, loop or handler | Controls the following block with case WrapperOperation::HEAD:. | Can change which calls and state updates execute. | Enclosing implementation |
| 157 | head_backend_ = | Statement / continuation | Contributes head_backend_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | std::move(backend); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 159 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | case WrapperOperation::GRIPPER: | Branch, loop or handler | Controls the following block with case WrapperOperation::GRIPPER:. | Can change which calls and state updates execute. | Enclosing implementation |
| 162 | gripper_backend_ = | Statement / continuation | Contributes gripper_backend_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | std::move(backend); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 164 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | case WrapperOperation::DEXTEROUS_HAND: | Branch, loop or handler | Controls the following block with case WrapperOperation::DEXTEROUS_HAND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 167 | dexterous_hand_backend_ = | Statement / continuation | Contributes dexterous_hand_backend_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | std::move(backend); | Call, signature or argument list | Uses std::move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::move |
| 169 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | WrapperOperationResult | Statement / continuation | Contributes WrapperOperationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | BoosterT2Wrapper::Request( | Call, signature or argument list | Uses BoosterT2Wrapper::Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::Request |
| 176 | const WrapperOperationRequest& request | Statement / continuation | Contributes const WrapperOperationRequest& request to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | if(!initialized_) | Branch, loop or handler | Controls the following block with if(!initialized_). | Can change which calls and state updates execute. | Enclosing implementation |
| 180 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 182 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | WrapperResultCode::NOT_INITIALIZED, | Statement / continuation | Contributes WrapperResultCode::NOT_INITIALIZED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | "wrapper not initialized"); | Statement / continuation | Contributes "wrapper not initialized"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 191 | request.operation != | Statement / continuation | Contributes request.operation != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | WrapperOperation::STOP && | Statement / continuation | Contributes WrapperOperation::STOP && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | application_state_machine_.State() != | Call, signature or argument list | Uses application_state_machine_.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | application_state_machine_.State |
| 194 | ApplicationState::ACTIVE) | Statement / continuation | Contributes ApplicationState::ACTIVE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 197 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | APPLICATION_STATE_REJECTED, | Statement / continuation | Contributes APPLICATION_STATE_REJECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | "application state is not ACTIVE"); | Statement / continuation | Contributes "application state is not ACTIVE"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 207 | request.operation != | Statement / continuation | Contributes request.operation != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | WrapperOperation::STOP && | Statement / continuation | Contributes WrapperOperation::STOP && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | !CapabilityAvailable( | Call, signature or argument list | Uses CapabilityAvailable in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CapabilityAvailable |
| 210 | request.operation)) | Statement / continuation | Contributes request.operation)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 213 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | BACKEND_UNAVAILABLE, | Statement / continuation | Contributes BACKEND_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | "capability unavailable"); | Statement / continuation | Contributes "capability unavailable"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 223 | !std::isfinite(request.value_a) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 224 | !std::isfinite(request.value_b) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 225 | !std::isfinite(request.value_c)) | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 226 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 228 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | INVALID_REQUEST, | Statement / continuation | Contributes INVALID_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | "non-finite request value"); | Statement / continuation | Contributes "non-finite request value"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | if(!request.execute) | Branch, loop or handler | Controls the following block with if(!request.execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 240 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | WrapperResultCode::SUCCESS, | Statement / continuation | Contributes WrapperResultCode::SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | "validated dry-run request"); | Statement / continuation | Contributes "validated dry-run request"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | if(!execution_enabled_) | Branch, loop or handler | Controls the following block with if(!execution_enabled_). | Can change which calls and state updates execute. | Enclosing implementation |
| 249 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 251 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | EXECUTION_DISABLED, | Statement / continuation | Contributes EXECUTION_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | "wrapper execution disabled"); | Statement / continuation | Contributes "wrapper execution disabled"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | WrapperBackend* backend = | Statement / continuation | Contributes WrapperBackend* backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | BackendFor( | Call, signature or argument list | Uses BackendFor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BackendFor |
| 262 | request.operation); | Statement / continuation | Contributes request.operation); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 266 | backend == nullptr \|\| | Statement / continuation | Contributes backend == nullptr \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | !(*backend)) | Statement / continuation | Contributes !(*backend)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 270 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | BACKEND_UNAVAILABLE, | Statement / continuation | Contributes BACKEND_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | "operation backend unavailable"); | Statement / continuation | Contributes "operation backend unavailable"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | const bool backend_ok = | Statement / continuation | Contributes const bool backend_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | (*backend)( | Statement / continuation | Contributes (*backend)( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | reason); | Statement / continuation | Contributes reason); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | if(!backend_ok) | Branch, loop or handler | Controls the following block with if(!backend_ok). | Can change which calls and state updates execute. | Enclosing implementation |
| 289 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | if(reason.empty()) | Branch, loop or handler | Controls the following block with if(reason.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 291 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | "backend rejected request"; | Statement / continuation | Contributes "backend rejected request"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 298 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | BACKEND_REJECTED, | Statement / continuation | Contributes BACKEND_REJECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | reason); | Statement / continuation | Contributes reason); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | if(reason.empty()) | Branch, loop or handler | Controls the following block with if(reason.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 308 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | "backend accepted request"; | Statement / continuation | Contributes "backend accepted request"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | return MakeResult( | Control transfer | Executes return MakeResult( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 315 | request.operation, | Statement / continuation | Contributes request.operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | WrapperResultCode::SUCCESS, | Statement / continuation | Contributes WrapperResultCode::SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | reason); | Statement / continuation | Contributes reason); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | WrapperStatusSnapshot | Statement / continuation | Contributes WrapperStatusSnapshot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | BoosterT2Wrapper::Status() const | Call, signature or argument list | Uses BoosterT2Wrapper::Status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::Status |
| 325 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 326 | WrapperStatusSnapshot status; | Statement / continuation | Contributes WrapperStatusSnapshot status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | status.initialized = | Statement / continuation | Contributes status.initialized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | initialized_; | Statement / continuation | Contributes initialized_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | status.execution_enabled = | Statement / continuation | Contributes status.execution_enabled = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | execution_enabled_; | Statement / continuation | Contributes execution_enabled_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | status.application_state = | Statement / continuation | Contributes status.application_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | application_state_machine_.State(); | Call, signature or argument list | Uses application_state_machine_.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | application_state_machine_.State |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | status.backend_name = | Statement / continuation | Contributes status.backend_name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | backend_name_; | Statement / continuation | Contributes backend_name_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | status.operation_count = | Statement / continuation | Contributes status.operation_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | history_.size(); | Call, signature or argument list | Uses history_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | history_.size |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 350 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | const std::vector&lt;WrapperOperationResult&gt;& | Statement / continuation | Contributes const std::vector&lt;WrapperOperationResult&gt;& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | BoosterT2Wrapper::History() const | Call, signature or argument list | Uses BoosterT2Wrapper::History in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::History |
| 355 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 | return history_; | Control transfer | Executes return history_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 357 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 358 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | BoosterT2Wrapper::Initialized() const | Call, signature or argument list | Uses BoosterT2Wrapper::Initialized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::Initialized |
| 362 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 363 | return initialized_; | Control transfer | Executes return initialized_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 364 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 | const std::string& | Statement / continuation | Contributes const std::string& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | BoosterT2Wrapper::BackendName() const | Call, signature or argument list | Uses BoosterT2Wrapper::BackendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::BackendName |
| 369 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 | return backend_name_; | Control transfer | Executes return backend_name_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 371 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | BoosterT2Wrapper::OperationName( | Call, signature or argument list | Uses BoosterT2Wrapper::OperationName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::OperationName |
| 376 | WrapperOperation operation | Statement / continuation | Contributes WrapperOperation operation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 378 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 379 | switch(operation) | Branch, loop or handler | Controls the following block with switch(operation). | Can change which calls and state updates execute. | Enclosing implementation |
| 380 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 381 | case WrapperOperation::STOP: | Branch, loop or handler | Controls the following block with case WrapperOperation::STOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 382 | return "STOP"; | Control transfer | Executes return "STOP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 383 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 384 | case WrapperOperation::POSTURE: | Branch, loop or handler | Controls the following block with case WrapperOperation::POSTURE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 385 | return "POSTURE"; | Control transfer | Executes return "POSTURE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | case WrapperOperation::LOCOMOTION: | Branch, loop or handler | Controls the following block with case WrapperOperation::LOCOMOTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 388 | return "LOCOMOTION"; | Control transfer | Executes return "LOCOMOTION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 389 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 390 | case WrapperOperation::BUILTIN_ACTION: | Branch, loop or handler | Controls the following block with case WrapperOperation::BUILTIN_ACTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 391 | return "BUILTIN_ACTION"; | Control transfer | Executes return "BUILTIN_ACTION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | case WrapperOperation::HEAD: | Branch, loop or handler | Controls the following block with case WrapperOperation::HEAD:. | Can change which calls and state updates execute. | Enclosing implementation |
| 394 | return "HEAD"; | Control transfer | Executes return "HEAD"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | case WrapperOperation::GRIPPER: | Branch, loop or handler | Controls the following block with case WrapperOperation::GRIPPER:. | Can change which calls and state updates execute. | Enclosing implementation |
| 397 | return "GRIPPER"; | Control transfer | Executes return "GRIPPER"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 398 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 399 | case WrapperOperation::DEXTEROUS_HAND: | Branch, loop or handler | Controls the following block with case WrapperOperation::DEXTEROUS_HAND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 400 | return "DEXTEROUS_HAND"; | Control transfer | Executes return "DEXTEROUS_HAND"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 401 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 405 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 | BoosterT2Wrapper::ResultCodeName( | Call, signature or argument list | Uses BoosterT2Wrapper::ResultCodeName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::ResultCodeName |
| 410 | WrapperResultCode code | Statement / continuation | Contributes WrapperResultCode code to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 412 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 | switch(code) | Branch, loop or handler | Controls the following block with switch(code). | Can change which calls and state updates execute. | Enclosing implementation |
| 414 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 415 | case WrapperResultCode::SUCCESS: | Branch, loop or handler | Controls the following block with case WrapperResultCode::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 416 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 417 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 418 | case WrapperResultCode::NOT_INITIALIZED: | Branch, loop or handler | Controls the following block with case WrapperResultCode::NOT_INITIALIZED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 419 | return "NOT_INITIALIZED"; | Control transfer | Executes return "NOT_INITIALIZED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 420 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 421 | case WrapperResultCode:: | Branch, loop or handler | Controls the following block with case WrapperResultCode::. | Can change which calls and state updates execute. | Enclosing implementation |
| 422 | APPLICATION_STATE_REJECTED: | Statement / continuation | Contributes APPLICATION_STATE_REJECTED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 | return "APPLICATION_STATE_REJECTED"; | Control transfer | Executes return "APPLICATION_STATE_REJECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | case WrapperResultCode:: | Branch, loop or handler | Controls the following block with case WrapperResultCode::. | Can change which calls and state updates execute. | Enclosing implementation |
| 426 | EXECUTION_DISABLED: | Statement / continuation | Contributes EXECUTION_DISABLED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | return "EXECUTION_DISABLED"; | Control transfer | Executes return "EXECUTION_DISABLED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 428 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 429 | case WrapperResultCode:: | Branch, loop or handler | Controls the following block with case WrapperResultCode::. | Can change which calls and state updates execute. | Enclosing implementation |
| 430 | BACKEND_UNAVAILABLE: | Statement / continuation | Contributes BACKEND_UNAVAILABLE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | return "BACKEND_UNAVAILABLE"; | Control transfer | Executes return "BACKEND_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 | case WrapperResultCode:: | Branch, loop or handler | Controls the following block with case WrapperResultCode::. | Can change which calls and state updates execute. | Enclosing implementation |
| 434 | INVALID_REQUEST: | Statement / continuation | Contributes INVALID_REQUEST: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 435 | return "INVALID_REQUEST"; | Control transfer | Executes return "INVALID_REQUEST"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | case WrapperResultCode:: | Branch, loop or handler | Controls the following block with case WrapperResultCode::. | Can change which calls and state updates execute. | Enclosing implementation |
| 438 | BACKEND_REJECTED: | Statement / continuation | Contributes BACKEND_REJECTED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | return "BACKEND_REJECTED"; | Control transfer | Executes return "BACKEND_REJECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 440 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 441 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 443 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 444 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 445 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 446 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 447 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | BoosterT2Wrapper::CapabilityAvailable( | Call, signature or argument list | Uses BoosterT2Wrapper::CapabilityAvailable in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::CapabilityAvailable |
| 449 | WrapperOperation operation | Statement / continuation | Contributes WrapperOperation operation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 | ) const | Statement / continuation | Contributes ) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 451 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 452 | switch(operation) | Branch, loop or handler | Controls the following block with switch(operation). | Can change which calls and state updates execute. | Enclosing implementation |
| 453 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 454 | case WrapperOperation::STOP: | Branch, loop or handler | Controls the following block with case WrapperOperation::STOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 455 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 456 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 457 | case WrapperOperation::POSTURE: | Branch, loop or handler | Controls the following block with case WrapperOperation::POSTURE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 458 | return capabilities_.posture; | Control transfer | Executes return capabilities_.posture; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 459 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 460 | case WrapperOperation::LOCOMOTION: | Branch, loop or handler | Controls the following block with case WrapperOperation::LOCOMOTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 461 | return capabilities_.locomotion; | Control transfer | Executes return capabilities_.locomotion; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 462 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 463 | case WrapperOperation::BUILTIN_ACTION: | Branch, loop or handler | Controls the following block with case WrapperOperation::BUILTIN_ACTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 464 | return capabilities_.builtin_action; | Control transfer | Executes return capabilities_.builtin_action; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 465 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 466 | case WrapperOperation::HEAD: | Branch, loop or handler | Controls the following block with case WrapperOperation::HEAD:. | Can change which calls and state updates execute. | Enclosing implementation |
| 467 | return capabilities_.head; | Control transfer | Executes return capabilities_.head; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 468 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 469 | case WrapperOperation::GRIPPER: | Branch, loop or handler | Controls the following block with case WrapperOperation::GRIPPER:. | Can change which calls and state updates execute. | Enclosing implementation |
| 470 | return capabilities_.gripper; | Control transfer | Executes return capabilities_.gripper; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 471 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 472 | case WrapperOperation::DEXTEROUS_HAND: | Branch, loop or handler | Controls the following block with case WrapperOperation::DEXTEROUS_HAND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 473 | return capabilities_.dexterous_hand; | Control transfer | Executes return capabilities_.dexterous_hand; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 474 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 475 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 476 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 477 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 478 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 479 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 480 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 481 | WrapperBackend* | Statement / continuation | Contributes WrapperBackend* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 482 | BoosterT2Wrapper::BackendFor( | Call, signature or argument list | Uses BoosterT2Wrapper::BackendFor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::BackendFor |
| 483 | WrapperOperation operation | Statement / continuation | Contributes WrapperOperation operation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 484 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 485 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 486 | switch(operation) | Branch, loop or handler | Controls the following block with switch(operation). | Can change which calls and state updates execute. | Enclosing implementation |
| 487 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 488 | case WrapperOperation::STOP: | Branch, loop or handler | Controls the following block with case WrapperOperation::STOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 489 | return &stop_backend_; | Control transfer | Executes return &stop_backend_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 490 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 491 | case WrapperOperation::POSTURE: | Branch, loop or handler | Controls the following block with case WrapperOperation::POSTURE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 492 | return &posture_backend_; | Control transfer | Executes return &posture_backend_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 493 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 494 | case WrapperOperation::LOCOMOTION: | Branch, loop or handler | Controls the following block with case WrapperOperation::LOCOMOTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 495 | return &locomotion_backend_; | Control transfer | Executes return &locomotion_backend_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 496 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 497 | case WrapperOperation::BUILTIN_ACTION: | Branch, loop or handler | Controls the following block with case WrapperOperation::BUILTIN_ACTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 498 | return &builtin_action_backend_; | Control transfer | Executes return &builtin_action_backend_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 499 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 500 | case WrapperOperation::HEAD: | Branch, loop or handler | Controls the following block with case WrapperOperation::HEAD:. | Can change which calls and state updates execute. | Enclosing implementation |
| 501 | return &head_backend_; | Control transfer | Executes return &head_backend_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 502 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 503 | case WrapperOperation::GRIPPER: | Branch, loop or handler | Controls the following block with case WrapperOperation::GRIPPER:. | Can change which calls and state updates execute. | Enclosing implementation |
| 504 | return &gripper_backend_; | Control transfer | Executes return &gripper_backend_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 505 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 506 | case WrapperOperation::DEXTEROUS_HAND: | Branch, loop or handler | Controls the following block with case WrapperOperation::DEXTEROUS_HAND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 507 | return &dexterous_hand_backend_; | Control transfer | Executes return &dexterous_hand_backend_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 508 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 509 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 510 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 511 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 512 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 513 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 514 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 515 | WrapperOperationResult | Statement / continuation | Contributes WrapperOperationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 516 | BoosterT2Wrapper::MakeResult( | Call, signature or argument list | Uses BoosterT2Wrapper::MakeResult in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::MakeResult |
| 517 | WrapperOperation operation, | Statement / continuation | Contributes WrapperOperation operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 518 | WrapperResultCode code, | Statement / continuation | Contributes WrapperResultCode code, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 519 | bool accepted, | Statement / continuation | Contributes bool accepted, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 520 | bool executed, | Statement / continuation | Contributes bool executed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 521 | const std::string& reason | Statement / continuation | Contributes const std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 522 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 523 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 524 | WrapperOperationResult result; | Statement / continuation | Contributes WrapperOperationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 525 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 526 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 527 | result.sequence = | Statement / continuation | Contributes result.sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 528 | ++operation_sequence_; | Statement / continuation | Contributes ++operation_sequence_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 529 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 530 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 531 | result.operation = | Statement / continuation | Contributes result.operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 532 | operation; | Statement / continuation | Contributes operation; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 533 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 534 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 535 | result.code = | Statement / continuation | Contributes result.code = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 536 | code; | Statement / continuation | Contributes code; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 537 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 538 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 539 | result.accepted = | Statement / continuation | Contributes result.accepted = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 540 | accepted; | Statement / continuation | Contributes accepted; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 541 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 542 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 543 | result.executed = | Statement / continuation | Contributes result.executed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 544 | executed; | Statement / continuation | Contributes executed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 545 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 546 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 547 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 548 | reason; | Statement / continuation | Contributes reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 549 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 550 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 551 | history_.push_back( | Call, signature or argument list | Uses history_.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | history_.push_back |
| 552 | result); | Statement / continuation | Contributes result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 553 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 554 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 555 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 556 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 557 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 558 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 559 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e79ecffcb051fe"></a>

#### 10.983 Booster_T2/src/core/booster_t2_wrapper_formatter.cpp

- Package and format — · cpp · mode depends on caller. 177 lines.
- Role booster t2 wrapper formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_t2_wrapper_formatter.hpp](part_075.md#f-f642e0f782461a).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/booster_t2_wrapper_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  
    6  namespace booster_t2
    7  {
    8  
    9  
   10  namespace
   11  {
   12  
   13  
   14  std::string EscapeJson(
   15      const std::string& input
   16  )
   17  {
   18      std::ostringstream out;
   19  
   20  
   21      for(const char c : input)
   22      {
   23          switch(c)
   24          {
   25              case '\\':
   26                  out << "\\\\";
   27                  break;
   28  
   29              case '"':
   30                  out << "\\\"";
   31                  break;
   32  
   33              case '\n':
   34                  out << "\\n";
   35                  break;
   36  
   37              case '\r':
   38                  out << "\\r";
   39                  break;
   40  
   41              case '\t':
   42                  out << "\\t";
   43                  break;
   44  
   45              default:
   46                  out << c;
   47                  break;
   48          }
   49      }
   50  
   51  
   52      return out.str();
   53  }
   54  
   55  
   56  const char*
   57  BoolString(
   58      bool value
   59  )
   60  {
   61      return value
   62          ? "true"
   63          : "false";
   64  }
   65  
   66  
   67  }
   68  
   69  
   70  std::string
   71  BoosterT2WrapperFormatter::FormatStatus(
   72      const WrapperStatusSnapshot& status
   73  )
   74  {
   75      std::ostringstream out;
   76  
   77  
   78      out
   79          << "{"
   80          << "\"initialized\":"
   81          << BoolString(status.initialized)
   82          << ","
   83          << "\"execution_enabled\":"
   84          << BoolString(status.execution_enabled)
   85          << ","
   86          << "\"application_state\":\""
   87          << ApplicationStateMachine::StateName(
   88                 status.application_state)
   89          << "\","
   90          << "\"backend_name\":\""
   91          << EscapeJson(
   92                 status.backend_name)
   93          << "\","
   94          << "\"operation_count\":"
   95          << status.operation_count
   96          << "}";
   97  
   98  
   99      return out.str();
  100  }
  101  
  102  
  103  std::string
  104  BoosterT2WrapperFormatter::FormatCapabilities(
  105      const WrapperCapabilities& capabilities
  106  )
  107  {
  108      std::ostringstream out;
  109  
  110  
  111      out
  112          << "{"
  113          << "\"read_only_state\":"
  114          << BoolString(capabilities.read_only_state)
  115          << ","
  116          << "\"posture\":"
  117          << BoolString(capabilities.posture)
  118          << ","
  119          << "\"locomotion\":"
  120          << BoolString(capabilities.locomotion)
  121          << ","
  122          << "\"builtin_action\":"
  123          << BoolString(capabilities.builtin_action)
  124          << ","
  125          << "\"head\":"
  126          << BoolString(capabilities.head)
  127          << ","
  128          << "\"gripper\":"
  129          << BoolString(capabilities.gripper)
  130          << ","
  131          << "\"dexterous_hand\":"
  132          << BoolString(capabilities.dexterous_hand)
  133          << "}";
  134  
  135  
  136      return out.str();
  137  }
  138  
  139  
  140  std::string
  141  BoosterT2WrapperFormatter::FormatResult(
  142      const WrapperOperationResult& result
  143  )
  144  {
  145      std::ostringstream out;
  146  
  147  
  148      out
  149          << "{"
  150          << "\"sequence\":"
  151          << result.sequence
  152          << ","
  153          << "\"operation\":\""
  154          << BoosterT2Wrapper::OperationName(
  155                 result.operation)
  156          << "\","
  157          << "\"code\":\""
  158          << BoosterT2Wrapper::ResultCodeName(
  159                 result.code)
  160          << "\","
  161          << "\"accepted\":"
  162          << BoolString(result.accepted)
  163          << ","
  164          << "\"executed\":"
  165          << BoolString(result.executed)
  166          << ","
  167          << "\"reason\":\""
  168          << EscapeJson(result.reason)
  169          << "\""
  170          << "}";
  171  
  172  
  173      return out.str();
  174  }
  175  
  176  
  177  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/booster_t2_wrapper_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace | Statement / continuation | Contributes namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | std::string EscapeJson( | Call, signature or argument list | Uses EscapeJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EscapeJson |
| 15 | const std::string& input | Statement / continuation | Contributes const std::string& input to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | for(const char c : input) | Branch, loop or handler | Controls the following block with for(const char c : input). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | switch(c) | Branch, loop or handler | Controls the following block with switch(c). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | case '\\\\': | Branch, loop or handler | Controls the following block with case '\\\\':. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | out &lt;&lt; "\\\\\\\\"; | Statement / continuation | Contributes out &lt;&lt; "\\\\\\\\"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | case '"': | Branch, loop or handler | Controls the following block with case '"':. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | out &lt;&lt; "\\\\\\""; | Statement / continuation | Contributes out &lt;&lt; "\\\\\\""; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | case '\\n': | Branch, loop or handler | Controls the following block with case '\\n':. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | out &lt;&lt; "\\\\n"; | Statement / continuation | Contributes out &lt;&lt; "\\\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case '\\r': | Branch, loop or handler | Controls the following block with case '\\r':. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | out &lt;&lt; "\\\\r"; | Statement / continuation | Contributes out &lt;&lt; "\\\\r"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | case '\\t': | Branch, loop or handler | Controls the following block with case '\\t':. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | out &lt;&lt; "\\\\t"; | Statement / continuation | Contributes out &lt;&lt; "\\\\t"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | out &lt;&lt; c; | Statement / continuation | Contributes out &lt;&lt; c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | BoolString( | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 58 | bool value | Statement / continuation | Contributes bool value to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | return value | Control transfer | Executes return value to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | : "false"; | Statement / continuation | Contributes : "false"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | BoosterT2WrapperFormatter::FormatStatus( | Call, signature or argument list | Uses BoosterT2WrapperFormatter::FormatStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2WrapperFormatter::FormatStatus |
| 72 | const WrapperStatusSnapshot& status | Statement / continuation | Contributes const WrapperStatusSnapshot& status to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "\\"initialized\\":" | JSX or markup | Contributes &lt;&lt; "\\"initialized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; BoolString(status.initialized) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 82 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; "\\"execution_enabled\\":" | JSX or markup | Contributes &lt;&lt; "\\"execution_enabled\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; BoolString(status.execution_enabled) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 85 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "\\"application_state\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"application_state\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; ApplicationStateMachine::StateName( | Call, signature or argument list | Uses ApplicationStateMachine::StateName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine::StateName |
| 88 | status.application_state) | Statement / continuation | Contributes status.application_state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "\\"backend_name\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend_name\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; EscapeJson( | Call, signature or argument list | Uses EscapeJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EscapeJson |
| 92 | status.backend_name) | Statement / continuation | Contributes status.backend_name) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; "\\"operation_count\\":" | JSX or markup | Contributes &lt;&lt; "\\"operation_count\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; status.operation_count | JSX or markup | Contributes &lt;&lt; status.operation_count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | BoosterT2WrapperFormatter::FormatCapabilities( | Call, signature or argument list | Uses BoosterT2WrapperFormatter::FormatCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2WrapperFormatter::FormatCapabilities |
| 105 | const WrapperCapabilities& capabilities | Statement / continuation | Contributes const WrapperCapabilities& capabilities to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; "\\"read_only_state\\":" | JSX or markup | Contributes &lt;&lt; "\\"read_only_state\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; BoolString(capabilities.read_only_state) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 115 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; "\\"posture\\":" | JSX or markup | Contributes &lt;&lt; "\\"posture\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; BoolString(capabilities.posture) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 118 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "\\"locomotion\\":" | JSX or markup | Contributes &lt;&lt; "\\"locomotion\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; BoolString(capabilities.locomotion) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 121 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; "\\"builtin_action\\":" | JSX or markup | Contributes &lt;&lt; "\\"builtin_action\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; BoolString(capabilities.builtin_action) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 124 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; "\\"head\\":" | JSX or markup | Contributes &lt;&lt; "\\"head\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; BoolString(capabilities.head) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 127 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; "\\"gripper\\":" | JSX or markup | Contributes &lt;&lt; "\\"gripper\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | &lt;&lt; BoolString(capabilities.gripper) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 130 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; "\\"dexterous_hand\\":" | JSX or markup | Contributes &lt;&lt; "\\"dexterous_hand\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; BoolString(capabilities.dexterous_hand) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 133 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 137 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | BoosterT2WrapperFormatter::FormatResult( | Call, signature or argument list | Uses BoosterT2WrapperFormatter::FormatResult in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2WrapperFormatter::FormatResult |
| 142 | const WrapperOperationResult& result | Statement / continuation | Contributes const WrapperOperationResult& result to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 | &lt;&lt; "\\"sequence\\":" | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; result.sequence | JSX or markup | Contributes &lt;&lt; result.sequence to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; "\\"operation\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"operation\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; BoosterT2Wrapper::OperationName( | Call, signature or argument list | Uses BoosterT2Wrapper::OperationName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::OperationName |
| 155 | result.operation) | Statement / continuation | Contributes result.operation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; "\\"code\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"code\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | &lt;&lt; BoosterT2Wrapper::ResultCodeName( | Call, signature or argument list | Uses BoosterT2Wrapper::ResultCodeName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper::ResultCodeName |
| 159 | result.code) | Statement / continuation | Contributes result.code) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | &lt;&lt; "\\"accepted\\":" | JSX or markup | Contributes &lt;&lt; "\\"accepted\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 | &lt;&lt; BoolString(result.accepted) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 163 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 | &lt;&lt; "\\"executed\\":" | JSX or markup | Contributes &lt;&lt; "\\"executed\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; BoolString(result.executed) | Call, signature or argument list | Uses BoolString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolString |
| 166 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | &lt;&lt; "\\"reason\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"reason\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 | &lt;&lt; EscapeJson(result.reason) | Call, signature or argument list | Uses EscapeJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EscapeJson |
| 169 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-86530f3120a72a"></a>

#### 10.984 Booster_T2/src/core/builtin_action.cpp

- Package and format — · cpp · mode depends on caller. 62 lines.
- Role builtin action — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/builtin_action.hpp](part_075.md#f-469d02cffc841e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/builtin_action.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* builtinActionTypeToString(
    6      BuiltinActionType type)
    7  {
    8      switch (type)
    9      {
   10          case BuiltinActionType::NONE:
   11              return "NONE";
   12  
   13          case BuiltinActionType::WAVE_HAND:
   14              return "WAVE_HAND";
   15  
   16          case BuiltinActionType::HANDSHAKE:
   17              return "HANDSHAKE";
   18  
   19          case BuiltinActionType::HAND_ON_CHEST_GREETING:
   20              return "HAND_ON_CHEST_GREETING";
   21  
   22          case BuiltinActionType::BOW_AND_ARROW:
   23              return "BOW_AND_ARROW";
   24  
   25          case BuiltinActionType::CHARLESTON_DANCE:
   26              return "CHARLESTON_DANCE";
   27      }
   28  
   29      return "UNKNOWN";
   30  }
   31  
   32  const char* builtinActionStatusToString(
   33      BuiltinActionStatus status)
   34  {
   35      switch (status)
   36      {
   37          case BuiltinActionStatus::UNKNOWN:
   38              return "UNKNOWN";
   39  
   40          case BuiltinActionStatus::READY:
   41              return "READY";
   42  
   43          case BuiltinActionStatus::BLOCKED:
   44              return "BLOCKED";
   45  
   46          case BuiltinActionStatus::SUCCESS:
   47              return "SUCCESS";
   48  
   49          case BuiltinActionStatus::SERVICE_UNAVAILABLE:
   50              return "SERVICE_UNAVAILABLE";
   51  
   52          case BuiltinActionStatus::RPC_ERROR:
   53              return "RPC_ERROR";
   54  
   55          case BuiltinActionStatus::NOT_IMPLEMENTED:
   56              return "NOT_IMPLEMENTED";
   57      }
   58  
   59      return "UNKNOWN";
   60  }
   61  
   62  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/builtin_action.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* builtinActionTypeToString( | Call, signature or argument list | Uses builtinActionTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builtinActionTypeToString |
| 6 | BuiltinActionType type) | Statement / continuation | Contributes BuiltinActionType type) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (type) | Branch, loop or handler | Controls the following block with switch (type). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case BuiltinActionType::NONE: | Branch, loop or handler | Controls the following block with case BuiltinActionType::NONE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "NONE"; | Control transfer | Executes return "NONE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case BuiltinActionType::WAVE_HAND: | Branch, loop or handler | Controls the following block with case BuiltinActionType::WAVE_HAND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "WAVE_HAND"; | Control transfer | Executes return "WAVE_HAND"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case BuiltinActionType::HANDSHAKE: | Branch, loop or handler | Controls the following block with case BuiltinActionType::HANDSHAKE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "HANDSHAKE"; | Control transfer | Executes return "HANDSHAKE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case BuiltinActionType::HAND_ON_CHEST_GREETING: | Branch, loop or handler | Controls the following block with case BuiltinActionType::HAND_ON_CHEST_GREETING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "HAND_ON_CHEST_GREETING"; | Control transfer | Executes return "HAND_ON_CHEST_GREETING"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case BuiltinActionType::BOW_AND_ARROW: | Branch, loop or handler | Controls the following block with case BuiltinActionType::BOW_AND_ARROW:. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | return "BOW_AND_ARROW"; | Control transfer | Executes return "BOW_AND_ARROW"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | case BuiltinActionType::CHARLESTON_DANCE: | Branch, loop or handler | Controls the following block with case BuiltinActionType::CHARLESTON_DANCE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | return "CHARLESTON_DANCE"; | Control transfer | Executes return "CHARLESTON_DANCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | const char* builtinActionStatusToString( | Call, signature or argument list | Uses builtinActionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builtinActionStatusToString |
| 33 | BuiltinActionStatus status) | Statement / continuation | Contributes BuiltinActionStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | case BuiltinActionStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case BuiltinActionStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | case BuiltinActionStatus::READY: | Branch, loop or handler | Controls the following block with case BuiltinActionStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | case BuiltinActionStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case BuiltinActionStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | case BuiltinActionStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case BuiltinActionStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | case BuiltinActionStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case BuiltinActionStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | case BuiltinActionStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case BuiltinActionStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | case BuiltinActionStatus::NOT_IMPLEMENTED: | Branch, loop or handler | Controls the following block with case BuiltinActionStatus::NOT_IMPLEMENTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | return "NOT_IMPLEMENTED"; | Control transfer | Executes return "NOT_IMPLEMENTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-3683ddd9c6a350"></a>

#### 10.985 Booster_T2/src/core/builtin_action_formatter.cpp

- Package and format — · cpp · mode depends on caller. 83 lines.
- Role builtin action formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/builtin_action_formatter.hpp](part_075.md#f-7d66c2d83c3f25).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/builtin_action_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string
    8  BuiltinActionFormatter::toText(
    9      const BuiltinActionResult& result) const
   10  {
   11      std::ostringstream out;
   12  
   13      out
   14          << "type="
   15          << builtinActionTypeToString(result.type)
   16          << "\n"
   17  
   18          << "status="
   19          << builtinActionStatusToString(result.status)
   20          << "\n"
   21  
   22          << "authorized="
   23          << (result.authorized ? "true" : "false")
   24          << "\n"
   25  
   26          << "sent="
   27          << (result.sent ? "true" : "false")
   28          << "\n"
   29  
   30          << "rpc_code="
   31          << result.rpc_code
   32          << "\n"
   33  
   34          << "backend="
   35          << result.backend
   36          << "\n"
   37  
   38          << "message="
   39          << result.message
   40          << "\n";
   41  
   42      return out.str();
   43  }
   44  
   45  std::string
   46  BuiltinActionFormatter::toJson(
   47      const BuiltinActionResult& result) const
   48  {
   49      std::ostringstream out;
   50  
   51      out
   52          << "{"
   53  
   54          << "\"type\":\""
   55          << builtinActionTypeToString(result.type)
   56          << "\","
   57  
   58          << "\"status\":\""
   59          << builtinActionStatusToString(result.status)
   60          << "\","
   61  
   62          << "\"authorized\":"
   63          << (result.authorized ? "true" : "false")
   64          << ","
   65  
   66          << "\"sent\":"
   67          << (result.sent ? "true" : "false")
   68          << ","
   69  
   70          << "\"rpc_code\":"
   71          << result.rpc_code
   72          << ","
   73  
   74          << "\"backend\":\""
   75          << result.backend
   76          << "\""
   77  
   78          << "}";
   79  
   80      return out.str();
   81  }
   82  
   83  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/builtin_action_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | BuiltinActionFormatter::toText( | Call, signature or argument list | Uses BuiltinActionFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BuiltinActionFormatter::toText |
| 9 | const BuiltinActionResult& result) const | Statement / continuation | Contributes const BuiltinActionResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "type=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "type=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | &lt;&lt; builtinActionTypeToString(result.type) | Call, signature or argument list | Uses builtinActionTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builtinActionTypeToString |
| 16 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; builtinActionStatusToString(result.status) | Call, signature or argument list | Uses builtinActionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builtinActionStatusToString |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; (result.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; (result.sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; result.rpc_code | JSX or markup | Contributes &lt;&lt; result.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; result.backend | JSX or markup | Contributes &lt;&lt; result.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; result.message | JSX or markup | Contributes &lt;&lt; result.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | BuiltinActionFormatter::toJson( | Call, signature or argument list | Uses BuiltinActionFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BuiltinActionFormatter::toJson |
| 47 | const BuiltinActionResult& result) const | Statement / continuation | Contributes const BuiltinActionResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | &lt;&lt; "\\"type\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"type\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;&lt; builtinActionTypeToString(result.type) | Call, signature or argument list | Uses builtinActionTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builtinActionTypeToString |
| 56 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; builtinActionStatusToString(result.status) | Call, signature or argument list | Uses builtinActionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builtinActionStatusToString |
| 60 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | &lt;&lt; "\\"authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 | &lt;&lt; (result.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | &lt;&lt; "\\"sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | &lt;&lt; (result.sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | &lt;&lt; "\\"rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;&lt; result.rpc_code | JSX or markup | Contributes &lt;&lt; result.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | &lt;&lt; "\\"backend\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | &lt;&lt; result.backend | JSX or markup | Contributes &lt;&lt; result.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-271e29b61cfdb9"></a>

#### 10.986 Booster_T2/src/core/builtin_action_gate.cpp

- Package and format — · cpp · mode depends on caller. 15 lines.
- Role builtin action gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/builtin_action_gate.hpp](part_075.md#f-1b20d6874bbb56).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/builtin_action_gate.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool BuiltinActionGate::authorize(
    6      const BuiltinActionRequest& request) const
    7  {
    8      return
    9          request.type != BuiltinActionType::NONE &&
   10          request.enable_hardware &&
   11          request.enable_commands &&
   12          request.explicit_execute;
   13  }
   14  
   15  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/builtin_action_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool BuiltinActionGate::authorize( | Call, signature or argument list | Uses BuiltinActionGate::authorize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BuiltinActionGate::authorize |
| 6 | const BuiltinActionRequest& request) const | Statement / continuation | Contributes const BuiltinActionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | request.type != BuiltinActionType::NONE && | Statement / continuation | Contributes request.type != BuiltinActionType::NONE && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | request.enable_hardware && | Statement / continuation | Contributes request.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | request.enable_commands && | Statement / continuation | Contributes request.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | request.explicit_execute; | Statement / continuation | Contributes request.explicit_execute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6e849246cf0e4f"></a>

#### 10.987 Booster_T2/src/core/builtin_action_service.cpp

- Package and format — · cpp · mode depends on caller. 13 lines.
- Role builtin action service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/builtin_action_service.hpp](part_075.md#f-1b9ec43d2fd040).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/builtin_action_service.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  BuiltinActionResult
    6  BuiltinActionService::execute(
    7      BuiltinActionController& controller,
    8      const BuiltinActionRequest& request) const
    9  {
   10      return controller.execute(request);
   11  }
   12  
   13  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/builtin_action_service.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | BuiltinActionResult | Statement / continuation | Contributes BuiltinActionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | BuiltinActionService::execute( | Call, signature or argument list | Uses BuiltinActionService::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BuiltinActionService::execute |
| 7 | BuiltinActionController& controller, | Statement / continuation | Contributes BuiltinActionController& controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | const BuiltinActionRequest& request) const | Statement / continuation | Contributes const BuiltinActionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-aad9a742eda6d8"></a>

#### 10.988 Booster_T2/src/core/builtin_action_store.cpp

- Package and format — · cpp · mode depends on caller. 21 lines.
- Role builtin action store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/builtin_action_store.hpp](part_075.md#f-73941afd3bb083).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/builtin_action_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void BuiltinActionStore::update(
    6      const BuiltinActionResult& result)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      result_ = result;
   11  }
   12  
   13  BuiltinActionResult
   14  BuiltinActionStore::snapshot() const
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      return result_;
   19  }
   20  
   21  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/builtin_action_store.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void BuiltinActionStore::update( | Call, signature or argument list | Uses BuiltinActionStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BuiltinActionStore::update |
| 6 | const BuiltinActionResult& result) | Statement / continuation | Contributes const BuiltinActionResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | BuiltinActionResult | Statement / continuation | Contributes BuiltinActionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | BuiltinActionStore::snapshot() const | Call, signature or argument list | Uses BuiltinActionStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BuiltinActionStore::snapshot |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7a6aee6e967e90"></a>

#### 10.989 Booster_T2/src/core/config_loader.cpp

- Package and format — · cpp · mode depends on caller. 248 lines.
- Role config loader — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/config_loader.hpp](part_075.md#f-5bd36cbef09891).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/config_loader.hpp"
    2  
    3  #include <algorithm>
    4  #include <cctype>
    5  #include <fstream>
    6  #include <map>
    7  #include <sstream>
    8  
    9  namespace booster_t2 {
   10  
   11  std::string ConfigLoader::trim(
   12      const std::string& value)
   13  {
   14      const auto first =
   15          std::find_if_not(
   16              value.begin(),
   17              value.end(),
   18              [](unsigned char c)
   19              {
   20                  return std::isspace(c);
   21              });
   22  
   23      const auto last =
   24          std::find_if_not(
   25              value.rbegin(),
   26              value.rend(),
   27              [](unsigned char c)
   28              {
   29                  return std::isspace(c);
   30              }).base();
   31  
   32      if (first >= last)
   33      {
   34          return {};
   35      }
   36  
   37      return std::string(first, last);
   38  }
   39  
   40  bool ConfigLoader::parseBool(
   41      const std::string& value,
   42      bool& result)
   43  {
   44      if (value == "true" ||
   45          value == "1" ||
   46          value == "yes")
   47      {
   48          result = true;
   49          return true;
   50      }
   51  
   52      if (value == "false" ||
   53          value == "0" ||
   54          value == "no")
   55      {
   56          result = false;
   57          return true;
   58      }
   59  
   60      return false;
   61  }
   62  
   63  bool ConfigLoader::load(
   64      const std::string& path,
   65      StartupProfile profile,
   66      ProfileConfig& result,
   67      std::string& error) const
   68  {
   69      std::ifstream file(path);
   70  
   71      if (!file)
   72      {
   73          error =
   74              "Cannot open configuration file: " +
   75              path;
   76  
   77          return false;
   78      }
   79  
   80      const std::string target_section =
   81          toString(profile);
   82  
   83      std::string current_section;
   84  
   85      std::map<std::string, std::string> values;
   86  
   87      std::string line;
   88  
   89      while (std::getline(file, line))
   90      {
   91          line = trim(line);
   92  
   93          if (line.empty())
   94          {
   95              continue;
   96          }
   97  
   98          if (line[0] == '#')
   99          {
  100              continue;
  101          }
  102  
  103          if (
  104              line.front() == '[' &&
  105              line.back() == ']')
  106          {
  107              current_section =
  108                  trim(
  109                      line.substr(
  110                          1,
  111                          line.size() - 2));
  112  
  113              continue;
  114          }
  115  
  116          if (current_section != target_section)
  117          {
  118              continue;
  119          }
  120  
  121          const auto pos =
  122              line.find('=');
  123  
  124          if (pos == std::string::npos)
  125          {
  126              continue;
  127          }
  128  
  129          const auto key =
  130              trim(line.substr(0, pos));
  131  
  132          const auto value =
  133              trim(line.substr(pos + 1));
  134  
  135          values[key] = value;
  136      }
  137  
  138      if (values.empty())
  139      {
  140          error =
  141              "Profile not found: " +
  142              target_section;
  143  
  144          return false;
  145      }
  146  
  147      result = ProfileConfig{};
  148  
  149      result.profile = profile;
  150  
  151      result.robot.network_interface =
  152          values["network_interface"];
  153  
  154      result.robot.robot_name =
  155          values["robot_name"];
  156  
  157      try
  158      {
  159          result.robot.domain_id =
  160              std::stoi(
  161                  values["domain_id"]);
  162      }
  163      catch (...)
  164      {
  165          error =
  166              "Invalid domain_id in profile: " +
  167              target_section;
  168  
  169          return false;
  170      }
  171  
  172      if (!parseBool(
  173              values["enable_hardware"],
  174              result.robot.enable_hardware))
  175      {
  176          error =
  177              "Invalid enable_hardware value";
  178  
  179          return false;
  180      }
  181  
  182      if (!parseBool(
  183              values["enable_commands"],
  184              result.robot.enable_commands))
  185      {
  186          error =
  187              "Invalid enable_commands value";
  188  
  189          return false;
  190      }
  191  
  192      /*
  193       * Safety contract:
  194       *
  195       * MOCK:
  196       *   hardware OFF
  197       *   commands OFF
  198       *
  199       * REAL_READONLY:
  200       *   hardware ON
  201       *   commands OFF
  202       *
  203       * REAL_COMMAND:
  204       *   hardware ON
  205       *   commands ON
  206       *
  207       * The real-command profile is parsed here but
  208       * execution remains blocked elsewhere until
  209       * physical robot validation is complete.
  210       */
  211  
  212      if (
  213          profile == StartupProfile::MOCK &&
  214          (result.robot.enable_hardware ||
  215           result.robot.enable_commands))
  216      {
  217          error =
  218              "mock profile must disable hardware and commands";
  219  
  220          return false;
  221      }
  222  
  223      if (
  224          profile == StartupProfile::REAL_READONLY &&
  225          (!result.robot.enable_hardware ||
  226           result.robot.enable_commands))
  227      {
  228          error =
  229              "real-readonly must enable hardware and disable commands";
  230  
  231          return false;
  232      }
  233  
  234      if (
  235          profile == StartupProfile::REAL_COMMAND &&
  236          (!result.robot.enable_hardware ||
  237           !result.robot.enable_commands))
  238      {
  239          error =
  240              "real-command must enable hardware and commands";
  241  
  242          return false;
  243      }
  244  
  245      return true;
  246  }
  247  
  248  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/config_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/config_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;algorithm&gt; | Preprocessor directive | Applies #include &lt;algorithm&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cctype&gt; | Preprocessor directive | Applies #include &lt;cctype&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;fstream&gt; | Preprocessor directive | Applies #include &lt;fstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;map&gt; | Preprocessor directive | Applies #include &lt;map&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | std::string ConfigLoader::trim( | Call, signature or argument list | Uses ConfigLoader::trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ConfigLoader::trim |
| 12 | const std::string& value) | Statement / continuation | Contributes const std::string& value) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | const auto first = | Statement / continuation | Contributes const auto first = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | std::find_if_not( | Call, signature or argument list | Uses std::find_if_not in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::find_if_not |
| 16 | value.begin(), | Call, signature or argument list | Uses value.begin in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | value.begin |
| 17 | value.end(), | Call, signature or argument list | Uses value.end in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | value.end |
| 18 | [](unsigned char c) | Statement / continuation | Contributes [](unsigned char c) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | return std::isspace(c); | Control transfer | Executes return std::isspace(c); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const auto last = | Statement / continuation | Contributes const auto last = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | std::find_if_not( | Call, signature or argument list | Uses std::find_if_not in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::find_if_not |
| 25 | value.rbegin(), | Call, signature or argument list | Uses value.rbegin in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | value.rbegin |
| 26 | value.rend(), | Call, signature or argument list | Uses value.rend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | value.rend |
| 27 | [](unsigned char c) | Statement / continuation | Contributes [](unsigned char c) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | return std::isspace(c); | Control transfer | Executes return std::isspace(c); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | }).base(); | Call, signature or argument list | Uses .base in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .base |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | if (first &gt;= last) | Branch, loop or handler | Controls the following block with if (first &gt;= last). | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | return {}; | Control transfer | Executes return {}; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | return std::string(first, last); | Control transfer | Executes return std::string(first, last); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool ConfigLoader::parseBool( | Call, signature or argument list | Uses ConfigLoader::parseBool in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ConfigLoader::parseBool |
| 41 | const std::string& value, | Statement / continuation | Contributes const std::string& value, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | bool& result) | Statement / continuation | Contributes bool& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | if (value == "true" \|\| | Branch, loop or handler | Controls the following block with if (value == "true" \|\|. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | value == "1" \|\| | Statement / continuation | Contributes value == "1" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | value == "yes") | Statement / continuation | Contributes value == "yes") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | result = true; | Assignment / declaration | Sets or initializes state with result = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | if (value == "false" \|\| | Branch, loop or handler | Controls the following block with if (value == "false" \|\|. | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | value == "0" \|\| | Statement / continuation | Contributes value == "0" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | value == "no") | Statement / continuation | Contributes value == "no") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | result = false; | Assignment / declaration | Sets or initializes state with result = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | bool ConfigLoader::load( | Call, signature or argument list | Uses ConfigLoader::load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ConfigLoader::load |
| 64 | const std::string& path, | Statement / continuation | Contributes const std::string& path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | StartupProfile profile, | Statement / continuation | Contributes StartupProfile profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | ProfileConfig& result, | Statement / continuation | Contributes ProfileConfig& result, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | std::string& error) const | Statement / continuation | Contributes std::string& error) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | std::ifstream file(path); | Call, signature or argument list | Uses file in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | file |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | if (!file) | Branch, loop or handler | Controls the following block with if (!file). | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | error = | Statement / continuation | Contributes error = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "Cannot open configuration file: " + | Statement / continuation | Contributes "Cannot open configuration file: " + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | path; | Statement / continuation | Contributes path; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | const std::string target_section = | Statement / continuation | Contributes const std::string target_section = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | toString(profile); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | std::string current_section; | Statement / continuation | Contributes std::string current_section; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | std::map&lt;std::string, std::string&gt; values; | Statement / continuation | Contributes std::map&lt;std::string, std::string&gt; values; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | std::string line; | Statement / continuation | Contributes std::string line; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | while (std::getline(file, line)) | Branch, loop or handler | Controls the following block with while (std::getline(file, line)). | Can change which calls and state updates execute. | Enclosing implementation |
| 90 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | line = trim(line); | Assignment / declaration | Sets or initializes state with line = trim(line);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | if (line.empty()) | Branch, loop or handler | Controls the following block with if (line.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | if (line[0] == '#') | Branch, loop or handler | Controls the following block with if (line[0] == '#'). | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | line.front() == '[' && | Call, signature or argument list | Uses line.front in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.front |
| 105 | line.back() == ']') | Call, signature or argument list | Uses line.back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.back |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | current_section = | Statement / continuation | Contributes current_section = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | trim( | Call, signature or argument list | Uses trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trim |
| 109 | line.substr( | Call, signature or argument list | Uses line.substr in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.substr |
| 110 | 1, | Statement / continuation | Contributes 1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | line.size() - 2)); | Call, signature or argument list | Uses line.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | line.size |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 114 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | if (current_section != target_section) | Branch, loop or handler | Controls the following block with if (current_section != target_section). | Can change which calls and state updates execute. | Enclosing implementation |
| 117 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | const auto pos = | Statement / continuation | Contributes const auto pos = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | line.find('='); | Assignment / declaration | Sets or initializes state with line.find('=');. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | if (pos == std::string::npos) | Branch, loop or handler | Controls the following block with if (pos == std::string::npos). | Can change which calls and state updates execute. | Enclosing implementation |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | const auto key = | Statement / continuation | Contributes const auto key = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | trim(line.substr(0, pos)); | Call, signature or argument list | Uses trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trim |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | const auto value = | Statement / continuation | Contributes const auto value = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | trim(line.substr(pos + 1)); | Call, signature or argument list | Uses trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trim |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | values[key] = value; | Assignment / declaration | Sets or initializes state with values[key] = value;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | if (values.empty()) | Branch, loop or handler | Controls the following block with if (values.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 139 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | error = | Statement / continuation | Contributes error = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | "Profile not found: " + | Statement / continuation | Contributes "Profile not found: " + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | target_section; | Statement / continuation | Contributes target_section; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | result = ProfileConfig{}; | Assignment / declaration | Sets or initializes state with result = ProfileConfig{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | result.profile = profile; | Assignment / declaration | Sets or initializes state with result.profile = profile;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | result.robot.network_interface = | Statement / continuation | Contributes result.robot.network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | values["network_interface"]; | Statement / continuation | Contributes values["network_interface"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | result.robot.robot_name = | Statement / continuation | Contributes result.robot.robot_name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | values["robot_name"]; | Statement / continuation | Contributes values["robot_name"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | try | Branch, loop or handler | Controls the following block with try. | Can change which calls and state updates execute. | Enclosing implementation |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | result.robot.domain_id = | Statement / continuation | Contributes result.robot.domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | std::stoi( | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 161 | values["domain_id"]); | Statement / continuation | Contributes values["domain_id"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | catch (...) | Branch, loop or handler | Controls the following block with catch (...). | Can change which calls and state updates execute. | Enclosing implementation |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | error = | Statement / continuation | Contributes error = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | "Invalid domain_id in profile: " + | Statement / continuation | Contributes "Invalid domain_id in profile: " + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | target_section; | Statement / continuation | Contributes target_section; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | if (!parseBool( | Branch, loop or handler | Controls the following block with if (!parseBool(. | Can change which calls and state updates execute. | Enclosing implementation |
| 173 | values["enable_hardware"], | Statement / continuation | Contributes values["enable_hardware"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | result.robot.enable_hardware)) | Statement / continuation | Contributes result.robot.enable_hardware)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | error = | Statement / continuation | Contributes error = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | "Invalid enable_hardware value"; | Statement / continuation | Contributes "Invalid enable_hardware value"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 180 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | if (!parseBool( | Branch, loop or handler | Controls the following block with if (!parseBool(. | Can change which calls and state updates execute. | Enclosing implementation |
| 183 | values["enable_commands"], | Statement / continuation | Contributes values["enable_commands"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | result.robot.enable_commands)) | Statement / continuation | Contributes result.robot.enable_commands)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | error = | Statement / continuation | Contributes error = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | "Invalid enable_commands value"; | Statement / continuation | Contributes "Invalid enable_commands value"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 190 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 | * Safety contract: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 194 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | * MOCK: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 196 | *   hardware OFF | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 197 | *   commands OFF | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 198 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | * REAL_READONLY: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 | *   hardware ON | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 201 | *   commands OFF | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 202 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | * REAL_COMMAND: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 | *   hardware ON | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 205 | *   commands ON | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 206 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | * The real-command profile is parsed here but | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 208 | * execution remains blocked elsewhere until | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | * physical robot validation is complete. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 210 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 213 | profile == StartupProfile::MOCK && | Statement / continuation | Contributes profile == StartupProfile::MOCK && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | (result.robot.enable_hardware \|\| | Statement / continuation | Contributes (result.robot.enable_hardware \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | result.robot.enable_commands)) | Statement / continuation | Contributes result.robot.enable_commands)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | error = | Statement / continuation | Contributes error = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | "mock profile must disable hardware and commands"; | Statement / continuation | Contributes "mock profile must disable hardware and commands"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 221 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 224 | profile == StartupProfile::REAL_READONLY && | Statement / continuation | Contributes profile == StartupProfile::REAL_READONLY && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | (!result.robot.enable_hardware \|\| | Statement / continuation | Contributes (!result.robot.enable_hardware \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | result.robot.enable_commands)) | Statement / continuation | Contributes result.robot.enable_commands)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | error = | Statement / continuation | Contributes error = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | "real-readonly must enable hardware and disable commands"; | Statement / continuation | Contributes "real-readonly must enable hardware and disable commands"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 232 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 235 | profile == StartupProfile::REAL_COMMAND && | Statement / continuation | Contributes profile == StartupProfile::REAL_COMMAND && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | (!result.robot.enable_hardware \|\| | Statement / continuation | Contributes (!result.robot.enable_hardware \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | !result.robot.enable_commands)) | Statement / continuation | Contributes !result.robot.enable_commands)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | error = | Statement / continuation | Contributes error = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | "real-command must enable hardware and commands"; | Statement / continuation | Contributes "real-command must enable hardware and commands"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 243 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 246 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7920da17eb2ec7"></a>

#### 10.990 Booster_T2/src/core/dexterous_hand.cpp

- Package and format — · cpp · mode depends on caller. 121 lines.
- Role dexterous hand — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand.hpp](part_075.md#f-bde38354c9eeba).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/dexterous_hand.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  dexterousSideToString(
    7      DexterousSide side)
    8  {
    9      switch (side)
   10      {
   11          case DexterousSide::LEFT:
   12              return "LEFT";
   13  
   14          case DexterousSide::RIGHT:
   15              return "RIGHT";
   16      }
   17  
   18      return "UNKNOWN";
   19  }
   20  
   21  const char*
   22  dexterousHandTypeToString(
   23      DexterousHandType type)
   24  {
   25      switch (type)
   26      {
   27          case DexterousHandType::INSPIRE:
   28              return "INSPIRE";
   29  
   30          case DexterousHandType::INSPIRE_TOUCH:
   31              return "INSPIRE_TOUCH";
   32  
   33          case DexterousHandType::REVO:
   34              return "REVO";
   35  
   36          case DexterousHandType::UNKNOWN:
   37              return "UNKNOWN";
   38      }
   39  
   40      return "UNKNOWN";
   41  }
   42  
   43  const char*
   44  dexterousStatusToString(
   45      DexterousStatus status)
   46  {
   47      switch (status)
   48      {
   49          case DexterousStatus::UNKNOWN:
   50              return "UNKNOWN";
   51  
   52          case DexterousStatus::READY:
   53              return "READY";
   54  
   55          case DexterousStatus::BLOCKED:
   56              return "BLOCKED";
   57  
   58          case DexterousStatus::SUCCESS:
   59              return "SUCCESS";
   60  
   61          case DexterousStatus::INVALID_AXIS_COUNT:
   62              return "INVALID_AXIS_COUNT";
   63  
   64          case DexterousStatus::INVALID_SEQUENCE:
   65              return "INVALID_SEQUENCE";
   66  
   67          case DexterousStatus::INVALID_ANGLE:
   68              return "INVALID_ANGLE";
   69  
   70          case DexterousStatus::SERVICE_UNAVAILABLE:
   71              return "SERVICE_UNAVAILABLE";
   72  
   73          case DexterousStatus::HARDWARE_UNAVAILABLE:
   74              return "HARDWARE_UNAVAILABLE";
   75  
   76          case DexterousStatus::HAND_TYPE_UNVERIFIED:
   77              return "HAND_TYPE_UNVERIFIED";
   78  
   79          case DexterousStatus::DAMPING_MODE:
   80              return "DAMPING_MODE";
   81  
   82          case DexterousStatus::RPC_ERROR:
   83              return "RPC_ERROR";
   84      }
   85  
   86      return "UNKNOWN";
   87  }
   88  
   89  DexterousCommand
   90  makeOfficialInspireGraspProfile(
   91      DexterousSide side)
   92  {
   93      DexterousCommand command;
   94  
   95      command.side = side;
   96      command.hand_type =
   97          DexterousHandType::INSPIRE;
   98  
   99      command.axes.clear();
  100  
  101      for (int32_t seq = 0; seq < 6; ++seq)
  102      {
  103          DexterousAxisCommand axis;
  104  
  105          axis.seq = seq;
  106  
  107          /*
  108           * Values copied from Booster's official
  109           * HandGrasp() SDK example.
  110           */
  111          axis.angle = 350;
  112          axis.force = 400;
  113          axis.speed = 800;
  114  
  115          command.axes.push_back(axis);
  116      }
  117  
  118      return command;
  119  }
  120  
  121  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/dexterous_hand.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | dexterousSideToString( | Call, signature or argument list | Uses dexterousSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousSideToString |
| 7 | DexterousSide side) | Statement / continuation | Contributes DexterousSide side) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (side) | Branch, loop or handler | Controls the following block with switch (side). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case DexterousSide::LEFT: | Branch, loop or handler | Controls the following block with case DexterousSide::LEFT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "LEFT"; | Control transfer | Executes return "LEFT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case DexterousSide::RIGHT: | Branch, loop or handler | Controls the following block with case DexterousSide::RIGHT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "RIGHT"; | Control transfer | Executes return "RIGHT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | dexterousHandTypeToString( | Call, signature or argument list | Uses dexterousHandTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousHandTypeToString |
| 23 | DexterousHandType type) | Statement / continuation | Contributes DexterousHandType type) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | switch (type) | Branch, loop or handler | Controls the following block with switch (type). | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | case DexterousHandType::INSPIRE: | Branch, loop or handler | Controls the following block with case DexterousHandType::INSPIRE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | return "INSPIRE"; | Control transfer | Executes return "INSPIRE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | case DexterousHandType::INSPIRE_TOUCH: | Branch, loop or handler | Controls the following block with case DexterousHandType::INSPIRE_TOUCH:. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | return "INSPIRE_TOUCH"; | Control transfer | Executes return "INSPIRE_TOUCH"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | case DexterousHandType::REVO: | Branch, loop or handler | Controls the following block with case DexterousHandType::REVO:. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | return "REVO"; | Control transfer | Executes return "REVO"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | case DexterousHandType::UNKNOWN: | Branch, loop or handler | Controls the following block with case DexterousHandType::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | dexterousStatusToString( | Call, signature or argument list | Uses dexterousStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousStatusToString |
| 45 | DexterousStatus status) | Statement / continuation | Contributes DexterousStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | case DexterousStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case DexterousStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | case DexterousStatus::READY: | Branch, loop or handler | Controls the following block with case DexterousStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | case DexterousStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case DexterousStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | case DexterousStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case DexterousStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | case DexterousStatus::INVALID_AXIS_COUNT: | Branch, loop or handler | Controls the following block with case DexterousStatus::INVALID_AXIS_COUNT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | return "INVALID_AXIS_COUNT"; | Control transfer | Executes return "INVALID_AXIS_COUNT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | case DexterousStatus::INVALID_SEQUENCE: | Branch, loop or handler | Controls the following block with case DexterousStatus::INVALID_SEQUENCE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | return "INVALID_SEQUENCE"; | Control transfer | Executes return "INVALID_SEQUENCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | case DexterousStatus::INVALID_ANGLE: | Branch, loop or handler | Controls the following block with case DexterousStatus::INVALID_ANGLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | return "INVALID_ANGLE"; | Control transfer | Executes return "INVALID_ANGLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | case DexterousStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case DexterousStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 71 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | case DexterousStatus::HARDWARE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case DexterousStatus::HARDWARE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | return "HARDWARE_UNAVAILABLE"; | Control transfer | Executes return "HARDWARE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | case DexterousStatus::HAND_TYPE_UNVERIFIED: | Branch, loop or handler | Controls the following block with case DexterousStatus::HAND_TYPE_UNVERIFIED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 77 | return "HAND_TYPE_UNVERIFIED"; | Control transfer | Executes return "HAND_TYPE_UNVERIFIED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | case DexterousStatus::DAMPING_MODE: | Branch, loop or handler | Controls the following block with case DexterousStatus::DAMPING_MODE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | return "DAMPING_MODE"; | Control transfer | Executes return "DAMPING_MODE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | case DexterousStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case DexterousStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | DexterousCommand | Statement / continuation | Contributes DexterousCommand to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | makeOfficialInspireGraspProfile( | Call, signature or argument list | Uses makeOfficialInspireGraspProfile in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeOfficialInspireGraspProfile |
| 91 | DexterousSide side) | Statement / continuation | Contributes DexterousSide side) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | DexterousCommand command; | Statement / continuation | Contributes DexterousCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | command.side = side; | Assignment / declaration | Sets or initializes state with command.side = side;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | command.hand_type = | Statement / continuation | Contributes command.hand_type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | DexterousHandType::INSPIRE; | Statement / continuation | Contributes DexterousHandType::INSPIRE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | command.axes.clear(); | Call, signature or argument list | Uses command.axes.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | command.axes.clear |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | for (int32_t seq = 0; seq &lt; 6; ++seq) | Branch, loop or handler | Controls the following block with for (int32_t seq = 0; seq &lt; 6; ++seq). | Can change which calls and state updates execute. | Enclosing implementation |
| 102 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | DexterousAxisCommand axis; | Statement / continuation | Contributes DexterousAxisCommand axis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | axis.seq = seq; | Assignment / declaration | Sets or initializes state with axis.seq = seq;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | * Values copied from Booster's official | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | * HandGrasp() SDK example. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | axis.angle = 350; | Assignment / declaration | Sets or initializes state with axis.angle = 350;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | axis.force = 400; | Assignment / declaration | Sets or initializes state with axis.force = 400;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 113 | axis.speed = 800; | Assignment / declaration | Sets or initializes state with axis.speed = 800;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | command.axes.push_back(axis); | Call, signature or argument list | Uses command.axes.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | command.axes.push_back |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | return command; | Control transfer | Executes return command; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-bd814bd10ba18b"></a>

#### 10.991 Booster_T2/src/core/dexterous_hand_formatter.cpp

- Package and format — · cpp · mode depends on caller. 142 lines.
- Role dexterous hand formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand_formatter.hpp](part_075.md#f-37e65d90f1263a).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/dexterous_hand_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string
    8  DexterousHandFormatter::toText(
    9      const DexterousResult& result) const
   10  {
   11      std::ostringstream out;
   12  
   13      out
   14          << "status="
   15          << dexterousStatusToString(result.status)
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
   27          << dexterousSideToString(
   28                 result.command.side)
   29          << "\n"
   30  
   31          << "hand_type="
   32          << dexterousHandTypeToString(
   33                 result.command.hand_type)
   34          << "\n"
   35  
   36          << "axis_count="
   37          << result.command.axes.size()
   38          << "\n";
   39  
   40      for (const auto& axis : result.command.axes)
   41      {
   42          out
   43              << "axis["
   44              << axis.seq
   45              << "] angle="
   46              << axis.angle
   47              << " force="
   48              << axis.force
   49              << " speed="
   50              << axis.speed
   51              << "\n";
   52      }
   53  
   54      out
   55          << "rpc_code="
   56          << result.rpc_code
   57          << "\n"
   58  
   59          << "backend="
   60          << result.backend
   61          << "\n"
   62  
   63          << "reason="
   64          << result.reason
   65          << "\n";
   66  
   67      return out.str();
   68  }
   69  
   70  std::string
   71  DexterousHandFormatter::toJson(
   72      const DexterousResult& result) const
   73  {
   74      std::ostringstream out;
   75  
   76      out
   77          << "{"
   78  
   79          << "\"status\":\""
   80          << dexterousStatusToString(
   81                 result.status)
   82          << "\","
   83  
   84          << "\"authorized\":"
   85          << (result.authorized ? "true" : "false")
   86          << ","
   87  
   88          << "\"sent\":"
   89          << (result.sent ? "true" : "false")
   90          << ","
   91  
   92          << "\"side\":\""
   93          << dexterousSideToString(
   94                 result.command.side)
   95          << "\","
   96  
   97          << "\"hand_type\":\""
   98          << dexterousHandTypeToString(
   99                 result.command.hand_type)
  100          << "\","
  101  
  102          << "\"axes\":[";
  103  
  104      for (
  105          std::size_t i = 0;
  106          i < result.command.axes.size();
  107          ++i)
  108      {
  109          if (i != 0)
  110          {
  111              out << ",";
  112          }
  113  
  114          const auto& axis =
  115              result.command.axes[i];
  116  
  117          out
  118              << "{"
  119              << "\"seq\":"
  120              << axis.seq
  121              << ","
  122              << "\"angle\":"
  123              << axis.angle
  124              << ","
  125              << "\"force\":"
  126              << axis.force
  127              << ","
  128              << "\"speed\":"
  129              << axis.speed
  130              << "}";
  131      }
  132  
  133      out
  134          << "],"
  135          << "\"rpc_code\":"
  136          << result.rpc_code
  137          << "}";
  138  
  139      return out.str();
  140  }
  141  
  142  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/dexterous_hand_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | DexterousHandFormatter::toText( | Call, signature or argument list | Uses DexterousHandFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DexterousHandFormatter::toText |
| 9 | const DexterousResult& result) const | Statement / continuation | Contributes const DexterousResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | &lt;&lt; dexterousStatusToString(result.status) | Call, signature or argument list | Uses dexterousStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousStatusToString |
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
| 27 | &lt;&lt; dexterousSideToString( | Call, signature or argument list | Uses dexterousSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousSideToString |
| 28 | result.command.side) | Statement / continuation | Contributes result.command.side) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | &lt;&lt; "hand_type=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "hand_type=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | &lt;&lt; dexterousHandTypeToString( | Call, signature or argument list | Uses dexterousHandTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousHandTypeToString |
| 33 | result.command.hand_type) | Statement / continuation | Contributes result.command.hand_type) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | &lt;&lt; "axis_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "axis_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; result.command.axes.size() | Call, signature or argument list | Uses result.command.axes.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.command.axes.size |
| 38 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | for (const auto& axis : result.command.axes) | Branch, loop or handler | Controls the following block with for (const auto& axis : result.command.axes). | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | &lt;&lt; "axis[" | JSX or markup | Contributes &lt;&lt; "axis[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; axis.seq | JSX or markup | Contributes &lt;&lt; axis.seq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; "] angle=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "] angle=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; axis.angle | JSX or markup | Contributes &lt;&lt; axis.angle to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; " force=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " force=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;&lt; axis.force | JSX or markup | Contributes &lt;&lt; axis.force to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; " speed=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " speed=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | &lt;&lt; axis.speed | JSX or markup | Contributes &lt;&lt; axis.speed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;&lt; "rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | &lt;&lt; result.rpc_code | JSX or markup | Contributes &lt;&lt; result.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | &lt;&lt; result.backend | JSX or markup | Contributes &lt;&lt; result.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | &lt;&lt; "reason=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reason=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | &lt;&lt; result.reason | JSX or markup | Contributes &lt;&lt; result.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | DexterousHandFormatter::toJson( | Call, signature or argument list | Uses DexterousHandFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DexterousHandFormatter::toJson |
| 72 | const DexterousResult& result) const | Statement / continuation | Contributes const DexterousResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; dexterousStatusToString( | Call, signature or argument list | Uses dexterousStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousStatusToString |
| 81 | result.status) | Statement / continuation | Contributes result.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | &lt;&lt; "\\"authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; (result.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | &lt;&lt; "\\"sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; (result.sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | &lt;&lt; "\\"side\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"side\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; dexterousSideToString( | Call, signature or argument list | Uses dexterousSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousSideToString |
| 94 | result.command.side) | Statement / continuation | Contributes result.command.side) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | &lt;&lt; "\\"hand_type\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"hand_type\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; dexterousHandTypeToString( | Call, signature or argument list | Uses dexterousHandTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousHandTypeToString |
| 99 | result.command.hand_type) | Statement / continuation | Contributes result.command.hand_type) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | &lt;&lt; "\\"axes\\":["; | JSX or markup | Contributes &lt;&lt; "\\"axes\\":["; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 105 | std::size_t i = 0; | Assignment / declaration | Sets or initializes state with std::size_t i = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | i &lt; result.command.axes.size(); | Call, signature or argument list | Uses result.command.axes.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.command.axes.size |
| 107 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | const auto& axis = | Statement / continuation | Contributes const auto& axis = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | result.command.axes[i]; | Statement / continuation | Contributes result.command.axes[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "\\"seq\\":" | JSX or markup | Contributes &lt;&lt; "\\"seq\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; axis.seq | JSX or markup | Contributes &lt;&lt; axis.seq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; "\\"angle\\":" | JSX or markup | Contributes &lt;&lt; "\\"angle\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; axis.angle | JSX or markup | Contributes &lt;&lt; axis.angle to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; "\\"force\\":" | JSX or markup | Contributes &lt;&lt; "\\"force\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; axis.force | JSX or markup | Contributes &lt;&lt; axis.force to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; "\\"speed\\":" | JSX or markup | Contributes &lt;&lt; "\\"speed\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | &lt;&lt; axis.speed | JSX or markup | Contributes &lt;&lt; axis.speed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; "\\"rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; result.rpc_code | JSX or markup | Contributes &lt;&lt; result.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 140 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2d47d8c35a72d1"></a>

#### 10.992 Booster_T2/src/core/dexterous_hand_gate.cpp

- Package and format — · cpp · mode depends on caller. 57 lines.
- Role dexterous hand gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand_gate.hpp](part_075.md#f-7a21853faf3286), [Booster_T2/include/booster_t2/dexterous_hand_validator.hpp](part_075.md#f-e0e7299f408b57).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/dexterous_hand_gate.hpp"
    2  
    3  #include "booster_t2/dexterous_hand_validator.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  DexterousStatus
    8  DexterousHandGate::evaluate(
    9      const DexterousRequest& request) const
   10  {
   11      DexterousHandValidator validator;
   12  
   13      const auto validation =
   14          validator.validate(request.command);
   15  
   16      if (validation != DexterousStatus::READY)
   17      {
   18          return validation;
   19      }
   20  
   21      if (
   22          !request.hardware_enabled ||
   23          !request.commands_enabled ||
   24          !request.explicit_execute)
   25      {
   26          return DexterousStatus::BLOCKED;
   27      }
   28  
   29      if (!request.service_available)
   30      {
   31          return DexterousStatus::
   32              SERVICE_UNAVAILABLE;
   33      }
   34  
   35      if (
   36          !request.hand_catalog_available ||
   37          !request.compatible_hand_confirmed)
   38      {
   39          return DexterousStatus::
   40              HARDWARE_UNAVAILABLE;
   41      }
   42  
   43      if (!request.mode_query_valid)
   44      {
   45          return DexterousStatus::BLOCKED;
   46      }
   47  
   48      if (request.damping_mode)
   49      {
   50          return DexterousStatus::
   51              DAMPING_MODE;
   52      }
   53  
   54      return DexterousStatus::READY;
   55  }
   56  
   57  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/dexterous_hand_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/dexterous_hand_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | DexterousStatus | Statement / continuation | Contributes DexterousStatus to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | DexterousHandGate::evaluate( | Call, signature or argument list | Uses DexterousHandGate::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DexterousHandGate::evaluate |
| 9 | const DexterousRequest& request) const | Statement / continuation | Contributes const DexterousRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | DexterousHandValidator validator; | Statement / continuation | Contributes DexterousHandValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | validator.validate(request.command); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | if (validation != DexterousStatus::READY) | Branch, loop or handler | Controls the following block with if (validation != DexterousStatus::READY). | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | return validation; | Control transfer | Executes return validation; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | !request.hardware_enabled \|\| | Statement / continuation | Contributes !request.hardware_enabled \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | !request.commands_enabled \|\| | Statement / continuation | Contributes !request.commands_enabled \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | !request.explicit_execute) | Statement / continuation | Contributes !request.explicit_execute) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | return DexterousStatus::BLOCKED; | Control transfer | Executes return DexterousStatus::BLOCKED; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | if (!request.service_available) | Branch, loop or handler | Controls the following block with if (!request.service_available). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | SERVICE_UNAVAILABLE; | Statement / continuation | Contributes SERVICE_UNAVAILABLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | !request.hand_catalog_available \|\| | Statement / continuation | Contributes !request.hand_catalog_available \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | !request.compatible_hand_confirmed) | Statement / continuation | Contributes !request.compatible_hand_confirmed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | HARDWARE_UNAVAILABLE; | Statement / continuation | Contributes HARDWARE_UNAVAILABLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | if (!request.mode_query_valid) | Branch, loop or handler | Controls the following block with if (!request.mode_query_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | return DexterousStatus::BLOCKED; | Control transfer | Executes return DexterousStatus::BLOCKED; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | if (request.damping_mode) | Branch, loop or handler | Controls the following block with if (request.damping_mode). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | DAMPING_MODE; | Statement / continuation | Contributes DAMPING_MODE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return DexterousStatus::READY; | Control transfer | Executes return DexterousStatus::READY; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-00ebe45b488b16"></a>

#### 10.993 Booster_T2/src/core/dexterous_hand_service.cpp

- Package and format — · cpp · mode depends on caller. 13 lines.
- Role dexterous hand service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand_service.hpp](part_075.md#f-a3770a818da147).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/dexterous_hand_service.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  DexterousResult
    6  DexterousHandService::execute(
    7      DexterousHandController& controller,
    8      const DexterousRequest& request) const
    9  {
   10      return controller.execute(request);
   11  }
   12  
   13  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/dexterous_hand_service.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | DexterousResult | Statement / continuation | Contributes DexterousResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | DexterousHandService::execute( | Call, signature or argument list | Uses DexterousHandService::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DexterousHandService::execute |
| 7 | DexterousHandController& controller, | Statement / continuation | Contributes DexterousHandController& controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | const DexterousRequest& request) const | Statement / continuation | Contributes const DexterousRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-78820a701b8ebe"></a>

#### 10.994 Booster_T2/src/core/dexterous_hand_store.cpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role dexterous hand store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand_store.hpp](part_075.md#f-4b2d9fa7331b34).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/dexterous_hand_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void
    6  DexterousHandStore::update(
    7      const DexterousResult& result)
    8  {
    9      std::lock_guard<std::mutex> lock(mutex_);
   10  
   11      result_ = result;
   12  }
   13  
   14  DexterousResult
   15  DexterousHandStore::snapshot() const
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
| 1 | #include "booster_t2/dexterous_hand_store.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | DexterousHandStore::update( | Call, signature or argument list | Uses DexterousHandStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DexterousHandStore::update |
| 7 | const DexterousResult& result) | Statement / continuation | Contributes const DexterousResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | DexterousResult | Statement / continuation | Contributes DexterousResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | DexterousHandStore::snapshot() const | Call, signature or argument list | Uses DexterousHandStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DexterousHandStore::snapshot |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-98eeeaa0798c50"></a>

#### 10.995 Booster_T2/src/core/dexterous_hand_validator.cpp

- Package and format — · cpp · mode depends on caller. 104 lines.
- Role dexterous hand validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand_validator.hpp](part_075.md#f-e0e7299f408b57).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/dexterous_hand_validator.hpp"
    2  
    3  #include <array>
    4  
    5  namespace booster_t2 {
    6  
    7  DexterousStatus
    8  DexterousHandValidator::validate(
    9      const DexterousCommand& command) const
   10  {
   11      /*
   12       * This Section 23 implementation is intentionally
   13       * restricted to the verified Inspire/RH56 contract.
   14       *
   15       * Inspire Touch and Revo exist in the enum, but their
   16       * physical command conventions were not established
   17       * by the Section 23 inspection output.
   18       */
   19      if (
   20          command.hand_type !=
   21          DexterousHandType::INSPIRE)
   22      {
   23          return DexterousStatus::
   24              HAND_TYPE_UNVERIFIED;
   25      }
   26  
   27      /*
   28       * Official Booster examples use seq 0..5.
   29       */
   30      if (command.axes.size() != 6)
   31      {
   32          return DexterousStatus::
   33              INVALID_AXIS_COUNT;
   34      }
   35  
   36      std::array<bool, 6> seen{
   37          false,
   38          false,
   39          false,
   40          false,
   41          false,
   42          false
   43      };
   44  
   45      for (const auto& axis : command.axes)
   46      {
   47          if (
   48              axis.seq < 0 ||
   49              axis.seq > 5)
   50          {
   51              return DexterousStatus::
   52                  INVALID_SEQUENCE;
   53          }
   54  
   55          if (seen[axis.seq])
   56          {
   57              return DexterousStatus::
   58                  INVALID_SEQUENCE;
   59          }
   60  
   61          seen[axis.seq] = true;
   62  
   63          /*
   64           * The local SDK explicitly documents
   65           * Inspire RH56 angle scale as 0..1000.
   66           */
   67          if (
   68              axis.angle < 0 ||
   69              axis.angle > 1000)
   70          {
   71              return DexterousStatus::
   72                  INVALID_ANGLE;
   73          }
   74  
   75          /*
   76           * Do NOT invent generic force/speed ranges here.
   77           *
   78           * Section 23 physical execution uses only the
   79           * official Booster example profile:
   80           *
   81           * force = 400
   82           * speed = 800
   83           */
   84          if (
   85              axis.force != 400 ||
   86              axis.speed != 800)
   87          {
   88              return DexterousStatus::BLOCKED;
   89          }
   90      }
   91  
   92      for (bool present : seen)
   93      {
   94          if (!present)
   95          {
   96              return DexterousStatus::
   97                  INVALID_SEQUENCE;
   98          }
   99      }
  100  
  101      return DexterousStatus::READY;
  102  }
  103  
  104  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/dexterous_hand_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;array&gt; | Preprocessor directive | Applies #include &lt;array&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | DexterousStatus | Statement / continuation | Contributes DexterousStatus to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | DexterousHandValidator::validate( | Call, signature or argument list | Uses DexterousHandValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DexterousHandValidator::validate |
| 9 | const DexterousCommand& command) const | Statement / continuation | Contributes const DexterousCommand& command) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | * This Section 23 implementation is intentionally | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * restricted to the verified Inspire/RH56 contract. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | * Inspire Touch and Revo exist in the enum, but their | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | * physical command conventions were not established | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * by the Section 23 inspection output. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | command.hand_type != | Statement / continuation | Contributes command.hand_type != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | DexterousHandType::INSPIRE) | Statement / continuation | Contributes DexterousHandType::INSPIRE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | HAND_TYPE_UNVERIFIED; | Statement / continuation | Contributes HAND_TYPE_UNVERIFIED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * Official Booster examples use seq 0..5. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | if (command.axes.size() != 6) | Branch, loop or handler | Controls the following block with if (command.axes.size() != 6). | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | INVALID_AXIS_COUNT; | Statement / continuation | Contributes INVALID_AXIS_COUNT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | std::array&lt;bool, 6&gt; seen{ | Statement / continuation | Contributes std::array&lt;bool, 6&gt; seen{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | for (const auto& axis : command.axes) | Branch, loop or handler | Controls the following block with for (const auto& axis : command.axes). | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | axis.seq &lt; 0 \|\| | Statement / continuation | Contributes axis.seq &lt; 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | axis.seq &gt; 5) | Statement / continuation | Contributes axis.seq &gt; 5) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | INVALID_SEQUENCE; | Statement / continuation | Contributes INVALID_SEQUENCE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if (seen[axis.seq]) | Branch, loop or handler | Controls the following block with if (seen[axis.seq]). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 | INVALID_SEQUENCE; | Statement / continuation | Contributes INVALID_SEQUENCE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | seen[axis.seq] = true; | Assignment / declaration | Sets or initializes state with seen[axis.seq] = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | * The local SDK explicitly documents | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | * Inspire RH56 angle scale as 0..1000. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | axis.angle &lt; 0 \|\| | Statement / continuation | Contributes axis.angle &lt; 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | axis.angle &gt; 1000) | Statement / continuation | Contributes axis.angle &gt; 1000) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | INVALID_ANGLE; | Statement / continuation | Contributes INVALID_ANGLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | * Do NOT invent generic force/speed ranges here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | * Section 23 physical execution uses only the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | * official Booster example profile: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | * force = 400 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * speed = 800 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | axis.force != 400 \|\| | Statement / continuation | Contributes axis.force != 400 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | axis.speed != 800) | Statement / continuation | Contributes axis.speed != 800) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | return DexterousStatus::BLOCKED; | Control transfer | Executes return DexterousStatus::BLOCKED; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | for (bool present : seen) | Branch, loop or handler | Controls the following block with for (bool present : seen). | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | if (!present) | Branch, loop or handler | Controls the following block with if (!present). | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | return DexterousStatus:: | Control transfer | Executes return DexterousStatus:: to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | INVALID_SEQUENCE; | Statement / continuation | Contributes INVALID_SEQUENCE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | return DexterousStatus::READY; | Control transfer | Executes return DexterousStatus::READY; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-0bbe101d3c7f53"></a>

#### 10.996 Booster_T2/src/core/diagnostics.cpp

- Package and format — · cpp · mode depends on caller. 109 lines.
- Role diagnostics — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/diagnostics.hpp](part_075.md#f-40c10200704f03).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/diagnostics.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  DiagnosticsSnapshot DiagnosticsBuilder::build(
    9      const RobotState& state,
   10      const RobotHealth& health,
   11      uint64_t now_ns) const
   12  {
   13      DiagnosticsSnapshot snapshot;
   14  
   15      snapshot.timestamp_ns = now_ns;
   16  
   17      snapshot.connected = state.connected;
   18  
   19      snapshot.mode = state.mode;
   20      snapshot.robot_status = state.status;
   21  
   22      snapshot.overall_health =
   23          toString(health.overall);
   24  
   25      snapshot.imu_health =
   26          toString(health.imu.status);
   27  
   28      snapshot.battery_health =
   29          toString(health.battery.status);
   30  
   31      snapshot.odometry_health =
   32          toString(health.odometry.status);
   33  
   34      snapshot.fall_health =
   35          toString(health.fall.status);
   36  
   37      snapshot.remote_health =
   38          toString(health.remote_controller.status);
   39  
   40      snapshot.joints_health =
   41          toString(health.joints.status);
   42  
   43      snapshot.joint_count =
   44          state.joints.size();
   45  
   46      snapshot.battery_percentage =
   47          state.battery.percentage;
   48  
   49      snapshot.fallen =
   50          state.fall.fallen;
   51  
   52      return snapshot;
   53  }
   54  
   55  std::string DiagnosticsBuilder::toText(
   56      const DiagnosticsSnapshot& s) const
   57  {
   58      std::ostringstream out;
   59  
   60      out
   61          << "timestamp_ns=" << s.timestamp_ns << "\n"
   62          << "connected=" << (s.connected ? "true" : "false") << "\n"
   63          << "mode=" << s.mode << "\n"
   64          << "robot_status=" << s.robot_status << "\n"
   65          << "overall_health=" << s.overall_health << "\n"
   66          << "imu_health=" << s.imu_health << "\n"
   67          << "battery_health=" << s.battery_health << "\n"
   68          << "odometry_health=" << s.odometry_health << "\n"
   69          << "fall_health=" << s.fall_health << "\n"
   70          << "remote_health=" << s.remote_health << "\n"
   71          << "joints_health=" << s.joints_health << "\n"
   72          << "joint_count=" << s.joint_count << "\n"
   73          << "battery_percentage="
   74          << std::fixed << std::setprecision(1)
   75          << s.battery_percentage << "\n"
   76          << "fallen=" << (s.fallen ? "true" : "false") << "\n";
   77  
   78      return out.str();
   79  }
   80  
   81  std::string DiagnosticsBuilder::toJson(
   82      const DiagnosticsSnapshot& s) const
   83  {
   84      std::ostringstream out;
   85  
   86      out
   87          << "{"
   88          << "\"timestamp_ns\":" << s.timestamp_ns << ","
   89          << "\"connected\":" << (s.connected ? "true" : "false") << ","
   90          << "\"mode\":\"" << s.mode << "\","
   91          << "\"robot_status\":\"" << s.robot_status << "\","
   92          << "\"overall_health\":\"" << s.overall_health << "\","
   93          << "\"imu_health\":\"" << s.imu_health << "\","
   94          << "\"battery_health\":\"" << s.battery_health << "\","
   95          << "\"odometry_health\":\"" << s.odometry_health << "\","
   96          << "\"fall_health\":\"" << s.fall_health << "\","
   97          << "\"remote_health\":\"" << s.remote_health << "\","
   98          << "\"joints_health\":\"" << s.joints_health << "\","
   99          << "\"joint_count\":" << s.joint_count << ","
  100          << "\"battery_percentage\":"
  101          << std::fixed << std::setprecision(1)
  102          << s.battery_percentage << ","
  103          << "\"fallen\":" << (s.fallen ? "true" : "false")
  104          << "}";
  105  
  106      return out.str();
  107  }
  108  
  109  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/diagnostics.hpp" | Preprocessor directive | Applies #include "booster_t2/diagnostics.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | DiagnosticsSnapshot DiagnosticsBuilder::build( | Call, signature or argument list | Uses DiagnosticsBuilder::build in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DiagnosticsBuilder::build |
| 9 | const RobotState& state, | Statement / continuation | Contributes const RobotState& state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | const RobotHealth& health, | Statement / continuation | Contributes const RobotHealth& health, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | uint64_t now_ns) const | Statement / continuation | Contributes uint64_t now_ns) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | DiagnosticsSnapshot snapshot; | Statement / continuation | Contributes DiagnosticsSnapshot snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | snapshot.timestamp_ns = now_ns; | Assignment / declaration | Sets or initializes state with snapshot.timestamp_ns = now_ns;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | snapshot.connected = state.connected; | Assignment / declaration | Sets or initializes state with snapshot.connected = state.connected;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | snapshot.mode = state.mode; | Assignment / declaration | Sets or initializes state with snapshot.mode = state.mode;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | snapshot.robot_status = state.status; | Assignment / declaration | Sets or initializes state with snapshot.robot_status = state.status;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | snapshot.overall_health = | Statement / continuation | Contributes snapshot.overall_health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | toString(health.overall); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | snapshot.imu_health = | Statement / continuation | Contributes snapshot.imu_health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | toString(health.imu.status); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | snapshot.battery_health = | Statement / continuation | Contributes snapshot.battery_health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | toString(health.battery.status); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | snapshot.odometry_health = | Statement / continuation | Contributes snapshot.odometry_health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | toString(health.odometry.status); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | snapshot.fall_health = | Statement / continuation | Contributes snapshot.fall_health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | toString(health.fall.status); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | snapshot.remote_health = | Statement / continuation | Contributes snapshot.remote_health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | toString(health.remote_controller.status); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | snapshot.joints_health = | Statement / continuation | Contributes snapshot.joints_health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | toString(health.joints.status); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | snapshot.joint_count = | Statement / continuation | Contributes snapshot.joint_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | state.joints.size(); | Call, signature or argument list | Uses state.joints.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.joints.size |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | snapshot.battery_percentage = | Statement / continuation | Contributes snapshot.battery_percentage = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | state.battery.percentage; | Statement / continuation | Contributes state.battery.percentage; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | snapshot.fallen = | Statement / continuation | Contributes snapshot.fallen = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | state.fall.fallen; | Statement / continuation | Contributes state.fall.fallen; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | return snapshot; | Control transfer | Executes return snapshot; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | std::string DiagnosticsBuilder::toText( | Call, signature or argument list | Uses DiagnosticsBuilder::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DiagnosticsBuilder::toText |
| 56 | const DiagnosticsSnapshot& s) const | Statement / continuation | Contributes const DiagnosticsSnapshot& s) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; "timestamp_ns=" &lt;&lt; s.timestamp_ns &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "timestamp_ns=" &lt;&lt; s.timestamp_ns &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | &lt;&lt; "connected=" &lt;&lt; (s.connected ? "true" : "false") &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "connected=" &lt;&lt; (s.connected ? "true" : "false") &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; "mode=" &lt;&lt; s.mode &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mode=" &lt;&lt; s.mode &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | &lt;&lt; "robot_status=" &lt;&lt; s.robot_status &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_status=" &lt;&lt; s.robot_status &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | &lt;&lt; "overall_health=" &lt;&lt; s.overall_health &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "overall_health=" &lt;&lt; s.overall_health &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | &lt;&lt; "imu_health=" &lt;&lt; s.imu_health &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "imu_health=" &lt;&lt; s.imu_health &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | &lt;&lt; "battery_health=" &lt;&lt; s.battery_health &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "battery_health=" &lt;&lt; s.battery_health &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | &lt;&lt; "odometry_health=" &lt;&lt; s.odometry_health &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "odometry_health=" &lt;&lt; s.odometry_health &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | &lt;&lt; "fall_health=" &lt;&lt; s.fall_health &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "fall_health=" &lt;&lt; s.fall_health &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | &lt;&lt; "remote_health=" &lt;&lt; s.remote_health &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "remote_health=" &lt;&lt; s.remote_health &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | &lt;&lt; "joints_health=" &lt;&lt; s.joints_health &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joints_health=" &lt;&lt; s.joints_health &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | &lt;&lt; "joint_count=" &lt;&lt; s.joint_count &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_count=" &lt;&lt; s.joint_count &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; "battery_percentage=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "battery_percentage=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | &lt;&lt; std::fixed &lt;&lt; std::setprecision(1) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 75 | &lt;&lt; s.battery_percentage &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; s.battery_percentage &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | &lt;&lt; "fallen=" &lt;&lt; (s.fallen ? "true" : "false") &lt;&lt; "\\n"; | Assignment / declaration | Sets or initializes state with &lt;&lt; "fallen=" &lt;&lt; (s.fallen ? "true" : "false") &lt;&lt; "\\n";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | std::string DiagnosticsBuilder::toJson( | Call, signature or argument list | Uses DiagnosticsBuilder::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DiagnosticsBuilder::toJson |
| 82 | const DiagnosticsSnapshot& s) const | Statement / continuation | Contributes const DiagnosticsSnapshot& s) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; "\\"timestamp_ns\\":" &lt;&lt; s.timestamp_ns &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"timestamp_ns\\":" &lt;&lt; s.timestamp_ns &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; "\\"connected\\":" &lt;&lt; (s.connected ? "true" : "false") &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"connected\\":" &lt;&lt; (s.connected ? "true" : "false") &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "\\"mode\\":\\"" &lt;&lt; s.mode &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"mode\\":\\"" &lt;&lt; s.mode &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; "\\"robot_status\\":\\"" &lt;&lt; s.robot_status &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"robot_status\\":\\"" &lt;&lt; s.robot_status &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; "\\"overall_health\\":\\"" &lt;&lt; s.overall_health &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"overall_health\\":\\"" &lt;&lt; s.overall_health &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; "\\"imu_health\\":\\"" &lt;&lt; s.imu_health &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"imu_health\\":\\"" &lt;&lt; s.imu_health &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; "\\"battery_health\\":\\"" &lt;&lt; s.battery_health &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"battery_health\\":\\"" &lt;&lt; s.battery_health &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; "\\"odometry_health\\":\\"" &lt;&lt; s.odometry_health &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"odometry_health\\":\\"" &lt;&lt; s.odometry_health &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; "\\"fall_health\\":\\"" &lt;&lt; s.fall_health &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"fall_health\\":\\"" &lt;&lt; s.fall_health &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; "\\"remote_health\\":\\"" &lt;&lt; s.remote_health &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"remote_health\\":\\"" &lt;&lt; s.remote_health &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; "\\"joints_health\\":\\"" &lt;&lt; s.joints_health &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"joints_health\\":\\"" &lt;&lt; s.joints_health &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "\\"joint_count\\":" &lt;&lt; s.joint_count &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "\\"joint_count\\":" &lt;&lt; s.joint_count &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; "\\"battery_percentage\\":" | JSX or markup | Contributes &lt;&lt; "\\"battery_percentage\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;&lt; std::fixed &lt;&lt; std::setprecision(1) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 102 | &lt;&lt; s.battery_percentage &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; s.battery_percentage &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "\\"fallen\\":" &lt;&lt; (s.fallen ? "true" : "false") | JSX or markup | Contributes &lt;&lt; "\\"fallen\\":" &lt;&lt; (s.fallen ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-16087f2b46c70c"></a>

#### 10.997 Booster_T2/src/core/discovery.cpp

- Package and format — · cpp · mode depends on caller. 35 lines.
- Role discovery — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/discovery.hpp](part_075.md#f-a3c97b8f504bfd).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/discovery.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* discoveryStatusToString(
    6      DiscoveryStatus status)
    7  {
    8      switch (status)
    9      {
   10          case DiscoveryStatus::UNKNOWN:
   11              return "UNKNOWN";
   12  
   13          case DiscoveryStatus::FOUND:
   14              return "FOUND";
   15  
   16          case DiscoveryStatus::NOT_FOUND:
   17              return "NOT_FOUND";
   18  
   19          case DiscoveryStatus::TIMEOUT:
   20              return "TIMEOUT";
   21  
   22          case DiscoveryStatus::HARDWARE_PENDING:
   23              return "HARDWARE_PENDING";
   24  
   25          case DiscoveryStatus::CONFIG_ERROR:
   26              return "CONFIG_ERROR";
   27  
   28          case DiscoveryStatus::ERROR:
   29              return "ERROR";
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
| 1 | #include "booster_t2/discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* discoveryStatusToString( | Call, signature or argument list | Uses discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discoveryStatusToString |
| 6 | DiscoveryStatus status) | Statement / continuation | Contributes DiscoveryStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case DiscoveryStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case DiscoveryStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case DiscoveryStatus::FOUND: | Branch, loop or handler | Controls the following block with case DiscoveryStatus::FOUND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "FOUND"; | Control transfer | Executes return "FOUND"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case DiscoveryStatus::NOT_FOUND: | Branch, loop or handler | Controls the following block with case DiscoveryStatus::NOT_FOUND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "NOT_FOUND"; | Control transfer | Executes return "NOT_FOUND"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case DiscoveryStatus::TIMEOUT: | Branch, loop or handler | Controls the following block with case DiscoveryStatus::TIMEOUT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "TIMEOUT"; | Control transfer | Executes return "TIMEOUT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case DiscoveryStatus::HARDWARE_PENDING: | Branch, loop or handler | Controls the following block with case DiscoveryStatus::HARDWARE_PENDING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | return "HARDWARE_PENDING"; | Control transfer | Executes return "HARDWARE_PENDING"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | case DiscoveryStatus::CONFIG_ERROR: | Branch, loop or handler | Controls the following block with case DiscoveryStatus::CONFIG_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | return "CONFIG_ERROR"; | Control transfer | Executes return "CONFIG_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | case DiscoveryStatus::ERROR: | Branch, loop or handler | Controls the following block with case DiscoveryStatus::ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | return "ERROR"; | Control transfer | Executes return "ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f62809fd617578"></a>

#### 10.998 Booster_T2/src/core/discovery_formatter.cpp

- Package and format — · cpp · mode depends on caller. 135 lines.
- Role discovery formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/discovery_formatter.hpp](part_075.md#f-7f161c823f2637).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/discovery_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string DiscoveryFormatter::toText(
    8      const DiscoveryResult& r) const
    9  {
   10      std::ostringstream out;
   11  
   12      out
   13          << "status="
   14          << discoveryStatusToString(r.status)
   15          << "\n"
   16  
   17          << "backend="
   18          << r.backend
   19          << "\n"
   20  
   21          << "message="
   22          << r.message
   23          << "\n"
   24  
   25          << "robot_valid="
   26          << (r.robot.valid ? "true" : "false")
   27          << "\n"
   28  
   29          << "robot_name="
   30          << r.robot.robot_name
   31          << "\n"
   32  
   33          << "model="
   34          << r.robot.model
   35          << "\n"
   36  
   37          << "serial_number="
   38          << r.robot.serial_number
   39          << "\n"
   40  
   41          << "software_version="
   42          << r.robot.software_version
   43          << "\n"
   44  
   45          << "sdk_compatible_version="
   46          << r.robot.sdk_compatible_version
   47          << "\n"
   48  
   49          << "network_interface="
   50          << r.robot.network_interface
   51          << "\n"
   52  
   53          << "robot_address="
   54          << r.robot.robot_address
   55          << "\n"
   56  
   57          << "domain_id="
   58          << r.robot.domain_id
   59          << "\n"
   60  
   61          << "duration_ns="
   62          << r.duration_ns
   63          << "\n";
   64  
   65      return out.str();
   66  }
   67  
   68  std::string DiscoveryFormatter::toJson(
   69      const DiscoveryResult& r) const
   70  {
   71      std::ostringstream out;
   72  
   73      out
   74          << "{"
   75  
   76          << "\"status\":\""
   77          << discoveryStatusToString(r.status)
   78          << "\","
   79  
   80          << "\"backend\":\""
   81          << r.backend
   82          << "\","
   83  
   84          << "\"message\":\""
   85          << r.message
   86          << "\","
   87  
   88          << "\"robot\":{"
   89  
   90          << "\"valid\":"
   91          << (r.robot.valid ? "true" : "false")
   92          << ","
   93  
   94          << "\"robot_name\":\""
   95          << r.robot.robot_name
   96          << "\","
   97  
   98          << "\"model\":\""
   99          << r.robot.model
  100          << "\","
  101  
  102          << "\"serial_number\":\""
  103          << r.robot.serial_number
  104          << "\","
  105  
  106          << "\"software_version\":\""
  107          << r.robot.software_version
  108          << "\","
  109  
  110          << "\"sdk_compatible_version\":\""
  111          << r.robot.sdk_compatible_version
  112          << "\","
  113  
  114          << "\"network_interface\":\""
  115          << r.robot.network_interface
  116          << "\","
  117  
  118          << "\"robot_address\":\""
  119          << r.robot.robot_address
  120          << "\","
  121  
  122          << "\"domain_id\":"
  123          << r.robot.domain_id
  124  
  125          << "},"
  126  
  127          << "\"duration_ns\":"
  128          << r.duration_ns
  129  
  130          << "}";
  131  
  132      return out.str();
  133  }
  134  
  135  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/discovery_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string DiscoveryFormatter::toText( | Call, signature or argument list | Uses DiscoveryFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DiscoveryFormatter::toText |
| 8 | const DiscoveryResult& r) const | Statement / continuation | Contributes const DiscoveryResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | &lt;&lt; discoveryStatusToString(r.status) | Call, signature or argument list | Uses discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discoveryStatusToString |
| 15 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | &lt;&lt; r.message | JSX or markup | Contributes &lt;&lt; r.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | &lt;&lt; "robot_valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | &lt;&lt; (r.robot.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.robot.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | &lt;&lt; "robot_name=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_name=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | &lt;&lt; r.robot.robot_name | JSX or markup | Contributes &lt;&lt; r.robot.robot_name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | &lt;&lt; "model=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "model=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;&lt; r.robot.model | JSX or markup | Contributes &lt;&lt; r.robot.model to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | &lt;&lt; "serial_number=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial_number=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | &lt;&lt; r.robot.serial_number | JSX or markup | Contributes &lt;&lt; r.robot.serial_number to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | &lt;&lt; "software_version=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "software_version=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | &lt;&lt; r.robot.software_version | JSX or markup | Contributes &lt;&lt; r.robot.software_version to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | &lt;&lt; "sdk_compatible_version=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "sdk_compatible_version=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; r.robot.sdk_compatible_version | JSX or markup | Contributes &lt;&lt; r.robot.sdk_compatible_version to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | &lt;&lt; "network_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "network_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | &lt;&lt; r.robot.network_interface | JSX or markup | Contributes &lt;&lt; r.robot.network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | &lt;&lt; "robot_address=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_address=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | &lt;&lt; r.robot.robot_address | JSX or markup | Contributes &lt;&lt; r.robot.robot_address to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | &lt;&lt; r.robot.domain_id | JSX or markup | Contributes &lt;&lt; r.robot.domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | &lt;&lt; "duration_ns=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ns=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | &lt;&lt; r.duration_ns | JSX or markup | Contributes &lt;&lt; r.duration_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::string DiscoveryFormatter::toJson( | Call, signature or argument list | Uses DiscoveryFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DiscoveryFormatter::toJson |
| 69 | const DiscoveryResult& r) const | Statement / continuation | Contributes const DiscoveryResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; discoveryStatusToString(r.status) | Call, signature or argument list | Uses discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discoveryStatusToString |
| 78 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | &lt;&lt; "\\"backend\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | &lt;&lt; "\\"message\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"message\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; r.message | JSX or markup | Contributes &lt;&lt; r.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | &lt;&lt; "\\"robot\\":{" | JSX or markup | Contributes &lt;&lt; "\\"robot\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; (r.robot.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.robot.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | &lt;&lt; "\\"robot_name\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"robot_name\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; r.robot.robot_name | JSX or markup | Contributes &lt;&lt; r.robot.robot_name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | &lt;&lt; "\\"model\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"model\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; r.robot.model | JSX or markup | Contributes &lt;&lt; r.robot.model to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | &lt;&lt; "\\"serial_number\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"serial_number\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; r.robot.serial_number | JSX or markup | Contributes &lt;&lt; r.robot.serial_number to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | &lt;&lt; "\\"software_version\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"software_version\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; r.robot.software_version | JSX or markup | Contributes &lt;&lt; r.robot.software_version to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | &lt;&lt; "\\"sdk_compatible_version\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"sdk_compatible_version\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; r.robot.sdk_compatible_version | JSX or markup | Contributes &lt;&lt; r.robot.sdk_compatible_version to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | &lt;&lt; "\\"network_interface\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"network_interface\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; r.robot.network_interface | JSX or markup | Contributes &lt;&lt; r.robot.network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | &lt;&lt; "\\"robot_address\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"robot_address\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; r.robot.robot_address | JSX or markup | Contributes &lt;&lt; r.robot.robot_address to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | &lt;&lt; "\\"domain_id\\":" | JSX or markup | Contributes &lt;&lt; "\\"domain_id\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; r.robot.domain_id | JSX or markup | Contributes &lt;&lt; r.robot.domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | &lt;&lt; "\\"duration_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; r.duration_ns | JSX or markup | Contributes &lt;&lt; r.duration_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-0c5d36c1e9a90b"></a>

#### 10.999 Booster_T2/src/core/discovery_service.cpp

- Package and format — · cpp · mode depends on caller. 74 lines.
- Role discovery service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_discovery.hpp](part_075.md#f-74ba4c9cc609d7), [Booster_T2/include/booster_t2/discovery_service.hpp](part_075.md#f-d832b04501c7c8), [Booster_T2/include/booster_t2/mock_discovery.hpp](part_075.md#f-a25b2b593a8a94).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/discovery_service.hpp"
    2  
    3  #include "booster_t2/booster_discovery.hpp"
    4  #include "booster_t2/mock_discovery.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  std::unique_ptr<DiscoveryInterface>
    9  DiscoveryService::createBackend(
   10      StartupProfile profile) const
   11  {
   12      if (
   13          profile ==
   14          StartupProfile::MOCK)
   15      {
   16          return
   17              std::make_unique<MockDiscovery>();
   18      }
   19  
   20      if (
   21          profile ==
   22          StartupProfile::REAL_READONLY)
   23      {
   24          return
   25              std::make_unique<BoosterDiscovery>();
   26      }
   27  
   28      /*
   29       * real-command discovery is intentionally rejected.
   30       *
   31       * Physical discovery must first be validated using
   32       * real-readonly.
   33       */
   34  
   35      return nullptr;
   36  }
   37  
   38  DiscoveryResult DiscoveryService::discover(
   39      StartupProfile profile,
   40      const DiscoveryOptions& options) const
   41  {
   42      DiscoveryResult result;
   43  
   44      if (
   45          profile ==
   46          StartupProfile::REAL_COMMAND)
   47      {
   48          result.status =
   49              DiscoveryStatus::CONFIG_ERROR;
   50  
   51          result.message =
   52              "Robot discovery must use real-readonly before real-command";
   53  
   54          return result;
   55      }
   56  
   57      auto backend =
   58          createBackend(profile);
   59  
   60      if (!backend)
   61      {
   62          result.status =
   63              DiscoveryStatus::ERROR;
   64  
   65          result.message =
   66              "Unable to create discovery backend";
   67  
   68          return result;
   69      }
   70  
   71      return backend->discover(options);
   72  }
   73  
   74  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/discovery_service.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/booster_discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/mock_discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::unique_ptr&lt;DiscoveryInterface&gt; | Statement / continuation | Contributes std::unique_ptr&lt;DiscoveryInterface&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | DiscoveryService::createBackend( | Call, signature or argument list | Uses DiscoveryService::createBackend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DiscoveryService::createBackend |
| 10 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | StartupProfile::MOCK) | Statement / continuation | Contributes StartupProfile::MOCK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | std::make_unique&lt;MockDiscovery&gt;(); | Call, signature or argument list | Uses MockDiscovery&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockDiscovery&gt; |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | StartupProfile::REAL_READONLY) | Statement / continuation | Contributes StartupProfile::REAL_READONLY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | std::make_unique&lt;BoosterDiscovery&gt;(); | Call, signature or argument list | Uses BoosterDiscovery&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterDiscovery&gt; |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * real-command discovery is intentionally rejected. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | * Physical discovery must first be validated using | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | * real-readonly. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | DiscoveryResult DiscoveryService::discover( | Call, signature or argument list | Uses DiscoveryService::discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | DiscoveryService::discover |
| 39 | StartupProfile profile, | Statement / continuation | Contributes StartupProfile profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | const DiscoveryOptions& options) const | Statement / continuation | Contributes const DiscoveryOptions& options) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | DiscoveryResult result; | Statement / continuation | Contributes DiscoveryResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | StartupProfile::REAL_COMMAND) | Statement / continuation | Contributes StartupProfile::REAL_COMMAND) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | DiscoveryStatus::CONFIG_ERROR; | Statement / continuation | Contributes DiscoveryStatus::CONFIG_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "Robot discovery must use real-readonly before real-command"; | Statement / continuation | Contributes "Robot discovery must use real-readonly before real-command"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | auto backend = | Statement / continuation | Contributes auto backend = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | createBackend(profile); | Call, signature or argument list | Uses createBackend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createBackend |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | if (!backend) | Branch, loop or handler | Controls the following block with if (!backend). | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | DiscoveryStatus::ERROR; | Statement / continuation | Contributes DiscoveryStatus::ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "Unable to create discovery backend"; | Statement / continuation | Contributes "Unable to create discovery backend"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | return backend-&gt;discover(options); | Control transfer | Executes return backend-&gt;discover(options); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6357007accfce2"></a>

#### 10.1000 Booster_T2/src/core/end_effector_capability.cpp

- Package and format — · cpp · mode depends on caller. 65 lines.
- Role end effector capability — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/end_effector_capability.hpp](part_075.md#f-ec08e15863e7b3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/end_effector_capability.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  endEffectorOperationToString(
    7      EndEffectorOperation operation)
    8  {
    9      switch (operation)
   10      {
   11          case EndEffectorOperation::NONE:
   12              return "NONE";
   13  
   14          case EndEffectorOperation::
   15              SINGLE_HAND_CARTESIAN_MOVE:
   16              return "SINGLE_HAND_CARTESIAN_MOVE";
   17  
   18          case EndEffectorOperation::
   19              DUAL_HAND_CARTESIAN_MOVE:
   20              return "DUAL_HAND_CARTESIAN_MOVE";
   21  
   22          case EndEffectorOperation::
   23              STOP_CARTESIAN_MOVE:
   24              return "STOP_CARTESIAN_MOVE";
   25  
   26          case EndEffectorOperation::
   27              GRIPPER_CONTROL:
   28              return "GRIPPER_CONTROL";
   29  
   30          case EndEffectorOperation::
   31              DEXTEROUS_HAND_CONTROL:
   32              return "DEXTEROUS_HAND_CONTROL";
   33      }
   34  
   35      return "UNKNOWN";
   36  }
   37  
   38  const char*
   39  endEffectorSupportToString(
   40      EndEffectorSupport support)
   41  {
   42      switch (support)
   43      {
   44          case EndEffectorSupport::UNKNOWN:
   45              return "UNKNOWN";
   46  
   47          case EndEffectorSupport::SUPPORTED_T2:
   48              return "SUPPORTED_T2";
   49  
   50          case EndEffectorSupport::UNSUPPORTED_T2:
   51              return "UNSUPPORTED_T2";
   52  
   53          case EndEffectorSupport::
   54              DEFERRED_TO_SECTION_22:
   55              return "DEFERRED_TO_SECTION_22";
   56  
   57          case EndEffectorSupport::
   58              DEFERRED_TO_SECTION_23:
   59              return "DEFERRED_TO_SECTION_23";
   60      }
   61  
   62      return "UNKNOWN";
   63  }
   64  
   65  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/end_effector_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | endEffectorOperationToString( | Call, signature or argument list | Uses endEffectorOperationToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | endEffectorOperationToString |
| 7 | EndEffectorOperation operation) | Statement / continuation | Contributes EndEffectorOperation operation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (operation) | Branch, loop or handler | Controls the following block with switch (operation). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case EndEffectorOperation::NONE: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::NONE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "NONE"; | Control transfer | Executes return "NONE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | SINGLE_HAND_CARTESIAN_MOVE: | Statement / continuation | Contributes SINGLE_HAND_CARTESIAN_MOVE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | return "SINGLE_HAND_CARTESIAN_MOVE"; | Control transfer | Executes return "SINGLE_HAND_CARTESIAN_MOVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | DUAL_HAND_CARTESIAN_MOVE: | Statement / continuation | Contributes DUAL_HAND_CARTESIAN_MOVE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | return "DUAL_HAND_CARTESIAN_MOVE"; | Control transfer | Executes return "DUAL_HAND_CARTESIAN_MOVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | STOP_CARTESIAN_MOVE: | Statement / continuation | Contributes STOP_CARTESIAN_MOVE: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | return "STOP_CARTESIAN_MOVE"; | Control transfer | Executes return "STOP_CARTESIAN_MOVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | GRIPPER_CONTROL: | Statement / continuation | Contributes GRIPPER_CONTROL: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | return "GRIPPER_CONTROL"; | Control transfer | Executes return "GRIPPER_CONTROL"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | case EndEffectorOperation:: | Branch, loop or handler | Controls the following block with case EndEffectorOperation::. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | DEXTEROUS_HAND_CONTROL: | Statement / continuation | Contributes DEXTEROUS_HAND_CONTROL: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | return "DEXTEROUS_HAND_CONTROL"; | Control transfer | Executes return "DEXTEROUS_HAND_CONTROL"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | endEffectorSupportToString( | Call, signature or argument list | Uses endEffectorSupportToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | endEffectorSupportToString |
| 40 | EndEffectorSupport support) | Statement / continuation | Contributes EndEffectorSupport support) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | switch (support) | Branch, loop or handler | Controls the following block with switch (support). | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | case EndEffectorSupport::UNKNOWN: | Branch, loop or handler | Controls the following block with case EndEffectorSupport::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | case EndEffectorSupport::SUPPORTED_T2: | Branch, loop or handler | Controls the following block with case EndEffectorSupport::SUPPORTED_T2:. | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | return "SUPPORTED_T2"; | Control transfer | Executes return "SUPPORTED_T2"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | case EndEffectorSupport::UNSUPPORTED_T2: | Branch, loop or handler | Controls the following block with case EndEffectorSupport::UNSUPPORTED_T2:. | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | return "UNSUPPORTED_T2"; | Control transfer | Executes return "UNSUPPORTED_T2"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | case EndEffectorSupport:: | Branch, loop or handler | Controls the following block with case EndEffectorSupport::. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | DEFERRED_TO_SECTION_22: | Statement / continuation | Contributes DEFERRED_TO_SECTION_22: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | return "DEFERRED_TO_SECTION_22"; | Control transfer | Executes return "DEFERRED_TO_SECTION_22"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | case EndEffectorSupport:: | Branch, loop or handler | Controls the following block with case EndEffectorSupport::. | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | DEFERRED_TO_SECTION_23: | Statement / continuation | Contributes DEFERRED_TO_SECTION_23: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | return "DEFERRED_TO_SECTION_23"; | Control transfer | Executes return "DEFERRED_TO_SECTION_23"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cf85fcc126ea79"></a>

#### 10.1001 Booster_T2/src/core/end_effector_formatter.cpp

- Package and format — · cpp · mode depends on caller. 75 lines.
- Role end effector formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/end_effector_formatter.hpp](part_075.md#f-cbbc6b172109ba).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/end_effector_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string
    8  EndEffectorFormatter::toText(
    9      const EndEffectorCapability& capability) const
   10  {
   11      std::ostringstream out;
   12  
   13      out
   14          << "operation="
   15          << endEffectorOperationToString(
   16                 capability.operation)
   17          << "\n"
   18  
   19          << "support="
   20          << endEffectorSupportToString(
   21                 capability.support)
   22          << "\n"
   23  
   24          << "command_allowed="
   25          << (capability.command_allowed
   26                  ? "true"
   27                  : "false")
   28          << "\n"
   29  
   30          << "sdk_method="
   31          << capability.sdk_method
   32          << "\n"
   33  
   34          << "reason="
   35          << capability.reason
   36          << "\n";
   37  
   38      return out.str();
   39  }
   40  
   41  std::string
   42  EndEffectorFormatter::toJson(
   43      const EndEffectorCapability& capability) const
   44  {
   45      std::ostringstream out;
   46  
   47      out
   48          << "{"
   49  
   50          << "\"operation\":\""
   51          << endEffectorOperationToString(
   52                 capability.operation)
   53          << "\","
   54  
   55          << "\"support\":\""
   56          << endEffectorSupportToString(
   57                 capability.support)
   58          << "\","
   59  
   60          << "\"command_allowed\":"
   61          << (capability.command_allowed
   62                  ? "true"
   63                  : "false")
   64          << ","
   65  
   66          << "\"sdk_method\":\""
   67          << capability.sdk_method
   68          << "\""
   69  
   70          << "}";
   71  
   72      return out.str();
   73  }
   74  
   75  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/end_effector_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | EndEffectorFormatter::toText( | Call, signature or argument list | Uses EndEffectorFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EndEffectorFormatter::toText |
| 9 | const EndEffectorCapability& capability) const | Statement / continuation | Contributes const EndEffectorCapability& capability) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "operation=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "operation=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | &lt;&lt; endEffectorOperationToString( | Call, signature or argument list | Uses endEffectorOperationToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | endEffectorOperationToString |
| 16 | capability.operation) | Statement / continuation | Contributes capability.operation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | &lt;&lt; "support=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "support=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | &lt;&lt; endEffectorSupportToString( | Call, signature or argument list | Uses endEffectorSupportToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | endEffectorSupportToString |
| 21 | capability.support) | Statement / continuation | Contributes capability.support) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | &lt;&lt; "command_allowed=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_allowed=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | &lt;&lt; (capability.command_allowed | JSX or markup | Contributes &lt;&lt; (capability.command_allowed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "sdk_method=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "sdk_method=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; capability.sdk_method | JSX or markup | Contributes &lt;&lt; capability.sdk_method to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "reason=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reason=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; capability.reason | JSX or markup | Contributes &lt;&lt; capability.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | EndEffectorFormatter::toJson( | Call, signature or argument list | Uses EndEffectorFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EndEffectorFormatter::toJson |
| 43 | const EndEffectorCapability& capability) const | Statement / continuation | Contributes const EndEffectorCapability& capability) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;&lt; "\\"operation\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"operation\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; endEffectorOperationToString( | Call, signature or argument list | Uses endEffectorOperationToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | endEffectorOperationToString |
| 52 | capability.operation) | Statement / continuation | Contributes capability.operation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | &lt;&lt; "\\"support\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"support\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; endEffectorSupportToString( | Call, signature or argument list | Uses endEffectorSupportToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | endEffectorSupportToString |
| 57 | capability.support) | Statement / continuation | Contributes capability.support) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | &lt;&lt; "\\"command_allowed\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_allowed\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; (capability.command_allowed | JSX or markup | Contributes &lt;&lt; (capability.command_allowed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | &lt;&lt; "\\"sdk_method\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"sdk_method\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | &lt;&lt; capability.sdk_method | JSX or markup | Contributes &lt;&lt; capability.sdk_method to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-72edbfea280a05"></a>

#### 10.1002 Booster_T2/src/core/end_effector_guard.cpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role end effector guard — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/end_effector_guard.hpp](part_075.md#f-f414bd5ea3e375), [Booster_T2/include/booster_t2/t2_end_effector_capabilities.hpp](part_076.md#f-6fe3bc6d4eab7e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/end_effector_guard.hpp"
    2  
    3  #include "booster_t2/t2_end_effector_capabilities.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  bool
    8  EndEffectorGuard::allowForT2(
    9      EndEffectorOperation operation) const
   10  {
   11      T2EndEffectorCapabilities capabilities;
   12  
   13      const auto result =
   14          capabilities.query(operation);
   15  
   16      return result.command_allowed;
   17  }
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/end_effector_guard.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_guard.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/t2_end_effector_capabilities.hpp" | Preprocessor directive | Applies #include "booster_t2/t2_end_effector_capabilities.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | EndEffectorGuard::allowForT2( | Call, signature or argument list | Uses EndEffectorGuard::allowForT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EndEffectorGuard::allowForT2 |
| 9 | EndEffectorOperation operation) const | Statement / continuation | Contributes EndEffectorOperation operation) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | T2EndEffectorCapabilities capabilities; | Statement / continuation | Contributes T2EndEffectorCapabilities capabilities; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | capabilities.query(operation); | Call, signature or argument list | Uses capabilities.query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | capabilities.query |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | return result.command_allowed; | Control transfer | Executes return result.command_allowed; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-96230dfc125d72"></a>

#### 10.1003 Booster_T2/src/core/end_effector_service.cpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role end effector service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/end_effector_service.hpp](part_075.md#f-9ec96c3fe28d96), [Booster_T2/include/booster_t2/t2_end_effector_capabilities.hpp](part_076.md#f-6fe3bc6d4eab7e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/end_effector_service.hpp"
    2  
    3  #include "booster_t2/t2_end_effector_capabilities.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  EndEffectorCapability
    8  EndEffectorService::queryT2(
    9      EndEffectorOperation operation) const
   10  {
   11      T2EndEffectorCapabilities capabilities;
   12  
   13      return capabilities.query(operation);
   14  }
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/end_effector_service.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/t2_end_effector_capabilities.hpp" | Preprocessor directive | Applies #include "booster_t2/t2_end_effector_capabilities.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | EndEffectorCapability | Statement / continuation | Contributes EndEffectorCapability to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | EndEffectorService::queryT2( | Call, signature or argument list | Uses EndEffectorService::queryT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EndEffectorService::queryT2 |
| 9 | EndEffectorOperation operation) const | Statement / continuation | Contributes EndEffectorOperation operation) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | T2EndEffectorCapabilities capabilities; | Statement / continuation | Contributes T2EndEffectorCapabilities capabilities; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | return capabilities.query(operation); | Control transfer | Executes return capabilities.query(operation); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4cf4d9a71eb26f"></a>

#### 10.1004 Booster_T2/src/core/extended_action_capability.cpp

- Package and format — · cpp · mode depends on caller. 398 lines.
- Role extended action capability — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/extended_action_capability.hpp](part_075.md#f-f21c40e66d9bef).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/extended_action_capability.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  extendedActionToString(
    7      ExtendedAction action)
    8  {
    9      switch (action)
   10      {
   11          case ExtendedAction::WAVE_HAND:
   12              return "WAVE_HAND";
   13  
   14          case ExtendedAction::HANDSHAKE:
   15              return "HANDSHAKE";
   16  
   17          case ExtendedAction::HAND_ON_CHEST_GREETING:
   18              return "HAND_ON_CHEST_GREETING";
   19  
   20          case ExtendedAction::WHOLE_BODY_DANCE:
   21              return "WHOLE_BODY_DANCE";
   22  
   23          case ExtendedAction::LIE_DOWN:
   24              return "LIE_DOWN";
   25  
   26          case ExtendedAction::GET_UP_V1:
   27              return "GET_UP_V1";
   28  
   29          case ExtendedAction::GET_UP_V2:
   30              return "GET_UP_V2";
   31  
   32          case ExtendedAction::GET_UP_WITH_MODE_WALKING_V1:
   33              return "GET_UP_WITH_MODE_WALKING_V1";
   34  
   35          case ExtendedAction::GET_UP_WITH_MODE_SOCCER:
   36              return "GET_UP_WITH_MODE_SOCCER";
   37  
   38          case ExtendedAction::LOAD_CUSTOM_TRAINED_TRAJ:
   39              return "LOAD_CUSTOM_TRAINED_TRAJ";
   40  
   41          case ExtendedAction::ACTIVATE_CUSTOM_TRAINED_TRAJ:
   42              return "ACTIVATE_CUSTOM_TRAINED_TRAJ";
   43  
   44          case ExtendedAction::UNLOAD_CUSTOM_TRAINED_TRAJ:
   45              return "UNLOAD_CUSTOM_TRAINED_TRAJ";
   46  
   47          case ExtendedAction::GET_TRAINED_TRAJ_STATUS:
   48              return "GET_TRAINED_TRAJ_STATUS";
   49  
   50          case ExtendedAction::RECORD_TRAJECTORY:
   51              return "RECORD_TRAJECTORY";
   52  
   53          case ExtendedAction::REPLAY_TRAJECTORY:
   54              return "REPLAY_TRAJECTORY";
   55  
   56          case ExtendedAction::DANCE:
   57              return "DANCE";
   58  
   59          case ExtendedAction::SHOOT:
   60              return "SHOOT";
   61  
   62          case ExtendedAction::VISUAL_KICK:
   63              return "VISUAL_KICK";
   64  
   65          case ExtendedAction::ENTER_WBC_GAIT:
   66              return "ENTER_WBC_GAIT";
   67  
   68          case ExtendedAction::EXIT_WBC_GAIT:
   69              return "EXIT_WBC_GAIT";
   70  
   71          case ExtendedAction::LION_DANCE_PREPARE:
   72              return "LION_DANCE_PREPARE";
   73  
   74          case ExtendedAction::LION_DANCE_START:
   75              return "LION_DANCE_START";
   76  
   77          case ExtendedAction::LION_DANCE_MOVE:
   78              return "LION_DANCE_MOVE";
   79  
   80          case ExtendedAction::UPPER_BODY_CUSTOM_CONTROL:
   81              return "UPPER_BODY_CUSTOM_CONTROL";
   82  
   83          case ExtendedAction::MOVE_HAND_END_EFFECTOR:
   84              return "MOVE_HAND_END_EFFECTOR";
   85  
   86          case ExtendedAction::MOVE_DUAL_HAND_END_EFFECTOR:
   87              return "MOVE_DUAL_HAND_END_EFFECTOR";
   88  
   89          case ExtendedAction::STOP_HAND_END_EFFECTOR:
   90              return "STOP_HAND_END_EFFECTOR";
   91  
   92          case ExtendedAction::HEAD_CONTROL:
   93              return "HEAD_CONTROL";
   94  
   95          case ExtendedAction::GRIPPER_CONTROL:
   96              return "GRIPPER_CONTROL";
   97  
   98          case ExtendedAction::DEXTEROUS_HAND_CONTROL:
   99              return "DEXTEROUS_HAND_CONTROL";
  100  
  101          case ExtendedAction::LOCOMOTION_MOVE:
  102              return "LOCOMOTION_MOVE";
  103      }
  104  
  105      return "UNKNOWN";
  106  }
  107  
  108  const char*
  109  actionCapabilityStateToString(
  110      ActionCapabilityState state)
  111  {
  112      switch (state)
  113      {
  114          case ActionCapabilityState::ALREADY_IMPLEMENTED:
  115              return "ALREADY_IMPLEMENTED";
  116  
  117          case ActionCapabilityState::T2_SUPPORTED:
  118              return "T2_SUPPORTED";
  119  
  120          case ActionCapabilityState::
  121              T2_SUPPORTED_REQUIRES_ARTIFACT:
  122              return "T2_SUPPORTED_REQUIRES_ARTIFACT";
  123  
  124          case ActionCapabilityState::
  125              CONFIGURATION_DEPENDENT:
  126              return "CONFIGURATION_DEPENDENT";
  127  
  128          case ActionCapabilityState::
  129              NOT_T2_SUPPORTED:
  130              return "NOT_T2_SUPPORTED";
  131  
  132          case ActionCapabilityState::
  133              EXCLUDED_BY_POLICY:
  134              return "EXCLUDED_BY_POLICY";
  135  
  136          case ActionCapabilityState::
  137              COVERED_OTHER_SECTION:
  138              return "COVERED_OTHER_SECTION";
  139      }
  140  
  141      return "UNKNOWN";
  142  }
  143  
  144  std::vector<ExtendedActionCapability>
  145  makeT2ExtendedActionCatalog()
  146  {
  147      using A = ExtendedAction;
  148      using S = ActionCapabilityState;
  149  
  150      return {
  151          {
  152              A::WAVE_HAND,
  153              S::ALREADY_IMPLEMENTED,
  154              "B1LocoClient::WaveHand",
  155              "Section 20. T2 start-only behavior already modeled.",
  156              false
  157          },
  158          {
  159              A::HANDSHAKE,
  160              S::ALREADY_IMPLEMENTED,
  161              "B1LocoClient::Handshake",
  162              "Section 20.",
  163              false
  164          },
  165          {
  166              A::HAND_ON_CHEST_GREETING,
  167              S::ALREADY_IMPLEMENTED,
  168              "B1LocoClient::HandOnChestGreeting",
  169              "Section 20. T2-specific action.",
  170              false
  171          },
  172          {
  173              A::WHOLE_BODY_DANCE,
  174              S::ALREADY_IMPLEMENTED,
  175              "B1LocoClient::WholeBodyDance",
  176              "Section 20. T2 IDs BowAndArrow and CharlestonDance.",
  177              false
  178          },
  179  
  180          {
  181              A::LIE_DOWN,
  182              S::T2_SUPPORTED,
  183              "B1LocoClient::LieDown",
  184              "SDK documents a model-specific T2 trajectory.",
  185              false
  186          },
  187  
  188          {
  189              A::GET_UP_V1,
  190              S::T2_SUPPORTED,
  191              "B1LocoClient::GetUp",
  192              "GetUpVersion::kV1 supports T2.",
  193              false
  194          },
  195          {
  196              A::GET_UP_V2,
  197              S::NOT_T2_SUPPORTED,
  198              "B1LocoClient::GetUp",
  199              "GetUpVersion::kV2 is K1-only.",
  200              false
  201          },
  202          {
  203              A::GET_UP_WITH_MODE_WALKING_V1,
  204              S::T2_SUPPORTED,
  205              "B1LocoClient::GetUpWithMode",
  206              "T2 supports kV1 with walking target mode.",
  207              false
  208          },
  209          {
  210              A::GET_UP_WITH_MODE_SOCCER,
  211              S::NOT_T2_SUPPORTED,
  212              "B1LocoClient::GetUpWithMode",
  213              "Soccer mode is disabled on T2.",
  214              false
  215          },
  216  
  217          {
  218              A::LOAD_CUSTOM_TRAINED_TRAJ,
  219              S::T2_SUPPORTED_REQUIRES_ARTIFACT,
  220              "B1LocoClient::LoadCustomTrainedTraj",
  221              "K1/T2 supported. Requires valid trained trajectory/model files and model parameters.",
  222              false
  223          },
  224          {
  225              A::ACTIVATE_CUSTOM_TRAINED_TRAJ,
  226              S::T2_SUPPORTED_REQUIRES_ARTIFACT,
  227              "B1LocoClient::ActivateCustomTrainedTraj",
  228              "K1/T2 supported. Requires a valid service-assigned trajectory ID.",
  229              false
  230          },
  231          {
  232              A::UNLOAD_CUSTOM_TRAINED_TRAJ,
  233              S::T2_SUPPORTED_REQUIRES_ARTIFACT,
  234              "B1LocoClient::UnloadCustomTrainedTraj",
  235              "K1/T2 supported. Requires a valid loaded trajectory ID.",
  236              false
  237          },
  238          {
  239              A::GET_TRAINED_TRAJ_STATUS,
  240              S::T2_SUPPORTED,
  241              "B1LocoClient::GetTrainedTrajStatus",
  242              "Read-only trained-trajectory status query.",
  243              false
  244          },
  245  
  246          {
  247              A::RECORD_TRAJECTORY,
  248              S::NOT_T2_SUPPORTED,
  249              "B1LocoClient::RecordTrajectory",
  250              "SDK explicitly lists K1/T1 only.",
  251              false
  252          },
  253          {
  254              A::REPLAY_TRAJECTORY,
  255              S::NOT_T2_SUPPORTED,
  256              "B1LocoClient::ReplayTrajectory",
  257              "SDK explicitly lists K1/T1 only.",
  258              false
  259          },
  260  
  261          {
  262              A::DANCE,
  263              S::NOT_T2_SUPPORTED,
  264              "B1LocoClient::Dance",
  265              "Upper-body Dance API is K1/T1. T2 uses model-specific WholeBodyDance IDs.",
  266              false
  267          },
  268  
  269          {
  270              A::SHOOT,
  271              S::CONFIGURATION_DEPENDENT,
  272              "B1LocoClient::Shoot",
  273              "No model-name gate; requires reachable configured motion.",
  274              false
  275          },
  276          {
  277              A::VISUAL_KICK,
  278              S::CONFIGURATION_DEPENDENT,
  279              "B1LocoClient::VisualKick",
  280              "Configuration-dependent motion path.",
  281              false
  282          },
  283  
  284          {
  285              A::ENTER_WBC_GAIT,
  286              S::CONFIGURATION_DEPENDENT,
  287              "B1LocoClient::EnterWBCGait",
  288              "No model-name gate; current factory path is primarily K1.",
  289              false
  290          },
  291          {
  292              A::EXIT_WBC_GAIT,
  293              S::CONFIGURATION_DEPENDENT,
  294              "B1LocoClient::ExitWBCGait",
  295              "No model-name gate; current factory path is primarily K1.",
  296              false
  297          },
  298  
  299          {
  300              A::LION_DANCE_PREPARE,
  301              S::NOT_T2_SUPPORTED,
  302              "B1LocoClient::LionDancePrepare",
  303              "SDK identifies current lion-dance capability as K1.",
  304              false
  305          },
  306          {
  307              A::LION_DANCE_START,
  308              S::NOT_T2_SUPPORTED,
  309              "B1LocoClient::LionDanceStart",
  310              "SDK identifies current lion-dance capability as K1.",
  311              false
  312          },
  313          {
  314              A::LION_DANCE_MOVE,
  315              S::NOT_T2_SUPPORTED,
  316              "B1LocoClient::LionDanceMove",
  317              "SDK identifies current lion-dance capability as K1.",
  318              false
  319          },
  320  
  321          {
  322              A::UPPER_BODY_CUSTOM_CONTROL,
  323              S::EXCLUDED_BY_POLICY,
  324              "B1LocoClient::UpperBodyCustomControl",
  325              "SDK supports T2 but requires matching low-level model-specific joint commands; excluded by project architecture.",
  326              false
  327          },
  328  
  329          {
  330              A::MOVE_HAND_END_EFFECTOR,
  331              S::COVERED_OTHER_SECTION,
  332              "B1LocoClient::MoveHandEndEffector / V2",
  333              "Section 21: blocked for T2.",
  334              false
  335          },
  336          {
  337              A::MOVE_DUAL_HAND_END_EFFECTOR,
  338              S::COVERED_OTHER_SECTION,
  339              "B1LocoClient::MoveDualHandEndEffector",
  340              "Section 21: blocked for T2.",
  341              false
  342          },
  343          {
  344              A::STOP_HAND_END_EFFECTOR,
  345              S::COVERED_OTHER_SECTION,
  346              "B1LocoClient::StopHandEndEffector",
  347              "Section 21: blocked for T2.",
  348              false
  349          },
  350  
  351          {
  352              A::HEAD_CONTROL,
  353              S::COVERED_OTHER_SECTION,
  354              "B1LocoClient::RotateHead*",
  355              "Section 18.",
  356              false
  357          },
  358          {
  359              A::GRIPPER_CONTROL,
  360              S::COVERED_OTHER_SECTION,
  361              "B1LocoClient::ControlGripper",
  362              "Section 22.",
  363              false
  364          },
  365          {
  366              A::DEXTEROUS_HAND_CONTROL,
  367              S::COVERED_OTHER_SECTION,
  368              "B1LocoClient::ControlDexterousHand",
  369              "Section 23.",
  370              false
  371          },
  372          {
  373              A::LOCOMOTION_MOVE,
  374              S::COVERED_OTHER_SECTION,
  375              "B1LocoClient::Move",
  376              "Sections 13-17.",
  377              false
  378          }
  379      };
  380  }
  381  
  382  const ExtendedActionCapability*
  383  findExtendedActionCapability(
  384      const std::vector<ExtendedActionCapability>& catalog,
  385      ExtendedAction action)
  386  {
  387      for (const auto& item : catalog)
  388      {
  389          if (item.action == action)
  390          {
  391              return &item;
  392          }
  393      }
  394  
  395      return nullptr;
  396  }
  397  
  398  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/extended_action_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | extendedActionToString( | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 7 | ExtendedAction action) | Statement / continuation | Contributes ExtendedAction action) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (action) | Branch, loop or handler | Controls the following block with switch (action). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case ExtendedAction::WAVE_HAND: | Branch, loop or handler | Controls the following block with case ExtendedAction::WAVE_HAND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "WAVE_HAND"; | Control transfer | Executes return "WAVE_HAND"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case ExtendedAction::HANDSHAKE: | Branch, loop or handler | Controls the following block with case ExtendedAction::HANDSHAKE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "HANDSHAKE"; | Control transfer | Executes return "HANDSHAKE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | case ExtendedAction::HAND_ON_CHEST_GREETING: | Branch, loop or handler | Controls the following block with case ExtendedAction::HAND_ON_CHEST_GREETING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | return "HAND_ON_CHEST_GREETING"; | Control transfer | Executes return "HAND_ON_CHEST_GREETING"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | case ExtendedAction::WHOLE_BODY_DANCE: | Branch, loop or handler | Controls the following block with case ExtendedAction::WHOLE_BODY_DANCE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | return "WHOLE_BODY_DANCE"; | Control transfer | Executes return "WHOLE_BODY_DANCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | case ExtendedAction::LIE_DOWN: | Branch, loop or handler | Controls the following block with case ExtendedAction::LIE_DOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | return "LIE_DOWN"; | Control transfer | Executes return "LIE_DOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | case ExtendedAction::GET_UP_V1: | Branch, loop or handler | Controls the following block with case ExtendedAction::GET_UP_V1:. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | return "GET_UP_V1"; | Control transfer | Executes return "GET_UP_V1"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | case ExtendedAction::GET_UP_V2: | Branch, loop or handler | Controls the following block with case ExtendedAction::GET_UP_V2:. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | return "GET_UP_V2"; | Control transfer | Executes return "GET_UP_V2"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | case ExtendedAction::GET_UP_WITH_MODE_WALKING_V1: | Branch, loop or handler | Controls the following block with case ExtendedAction::GET_UP_WITH_MODE_WALKING_V1:. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | return "GET_UP_WITH_MODE_WALKING_V1"; | Control transfer | Executes return "GET_UP_WITH_MODE_WALKING_V1"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | case ExtendedAction::GET_UP_WITH_MODE_SOCCER: | Branch, loop or handler | Controls the following block with case ExtendedAction::GET_UP_WITH_MODE_SOCCER:. | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | return "GET_UP_WITH_MODE_SOCCER"; | Control transfer | Executes return "GET_UP_WITH_MODE_SOCCER"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | case ExtendedAction::LOAD_CUSTOM_TRAINED_TRAJ: | Branch, loop or handler | Controls the following block with case ExtendedAction::LOAD_CUSTOM_TRAINED_TRAJ:. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | return "LOAD_CUSTOM_TRAINED_TRAJ"; | Control transfer | Executes return "LOAD_CUSTOM_TRAINED_TRAJ"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | case ExtendedAction::ACTIVATE_CUSTOM_TRAINED_TRAJ: | Branch, loop or handler | Controls the following block with case ExtendedAction::ACTIVATE_CUSTOM_TRAINED_TRAJ:. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | return "ACTIVATE_CUSTOM_TRAINED_TRAJ"; | Control transfer | Executes return "ACTIVATE_CUSTOM_TRAINED_TRAJ"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | case ExtendedAction::UNLOAD_CUSTOM_TRAINED_TRAJ: | Branch, loop or handler | Controls the following block with case ExtendedAction::UNLOAD_CUSTOM_TRAINED_TRAJ:. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | return "UNLOAD_CUSTOM_TRAINED_TRAJ"; | Control transfer | Executes return "UNLOAD_CUSTOM_TRAINED_TRAJ"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | case ExtendedAction::GET_TRAINED_TRAJ_STATUS: | Branch, loop or handler | Controls the following block with case ExtendedAction::GET_TRAINED_TRAJ_STATUS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | return "GET_TRAINED_TRAJ_STATUS"; | Control transfer | Executes return "GET_TRAINED_TRAJ_STATUS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | case ExtendedAction::RECORD_TRAJECTORY: | Branch, loop or handler | Controls the following block with case ExtendedAction::RECORD_TRAJECTORY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | return "RECORD_TRAJECTORY"; | Control transfer | Executes return "RECORD_TRAJECTORY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | case ExtendedAction::REPLAY_TRAJECTORY: | Branch, loop or handler | Controls the following block with case ExtendedAction::REPLAY_TRAJECTORY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | return "REPLAY_TRAJECTORY"; | Control transfer | Executes return "REPLAY_TRAJECTORY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | case ExtendedAction::DANCE: | Branch, loop or handler | Controls the following block with case ExtendedAction::DANCE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | return "DANCE"; | Control transfer | Executes return "DANCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | case ExtendedAction::SHOOT: | Branch, loop or handler | Controls the following block with case ExtendedAction::SHOOT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | return "SHOOT"; | Control transfer | Executes return "SHOOT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | case ExtendedAction::VISUAL_KICK: | Branch, loop or handler | Controls the following block with case ExtendedAction::VISUAL_KICK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | return "VISUAL_KICK"; | Control transfer | Executes return "VISUAL_KICK"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | case ExtendedAction::ENTER_WBC_GAIT: | Branch, loop or handler | Controls the following block with case ExtendedAction::ENTER_WBC_GAIT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 66 | return "ENTER_WBC_GAIT"; | Control transfer | Executes return "ENTER_WBC_GAIT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | case ExtendedAction::EXIT_WBC_GAIT: | Branch, loop or handler | Controls the following block with case ExtendedAction::EXIT_WBC_GAIT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 69 | return "EXIT_WBC_GAIT"; | Control transfer | Executes return "EXIT_WBC_GAIT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | case ExtendedAction::LION_DANCE_PREPARE: | Branch, loop or handler | Controls the following block with case ExtendedAction::LION_DANCE_PREPARE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | return "LION_DANCE_PREPARE"; | Control transfer | Executes return "LION_DANCE_PREPARE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | case ExtendedAction::LION_DANCE_START: | Branch, loop or handler | Controls the following block with case ExtendedAction::LION_DANCE_START:. | Can change which calls and state updates execute. | Enclosing implementation |
| 75 | return "LION_DANCE_START"; | Control transfer | Executes return "LION_DANCE_START"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | case ExtendedAction::LION_DANCE_MOVE: | Branch, loop or handler | Controls the following block with case ExtendedAction::LION_DANCE_MOVE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 78 | return "LION_DANCE_MOVE"; | Control transfer | Executes return "LION_DANCE_MOVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | case ExtendedAction::UPPER_BODY_CUSTOM_CONTROL: | Branch, loop or handler | Controls the following block with case ExtendedAction::UPPER_BODY_CUSTOM_CONTROL:. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | return "UPPER_BODY_CUSTOM_CONTROL"; | Control transfer | Executes return "UPPER_BODY_CUSTOM_CONTROL"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | case ExtendedAction::MOVE_HAND_END_EFFECTOR: | Branch, loop or handler | Controls the following block with case ExtendedAction::MOVE_HAND_END_EFFECTOR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 84 | return "MOVE_HAND_END_EFFECTOR"; | Control transfer | Executes return "MOVE_HAND_END_EFFECTOR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | case ExtendedAction::MOVE_DUAL_HAND_END_EFFECTOR: | Branch, loop or handler | Controls the following block with case ExtendedAction::MOVE_DUAL_HAND_END_EFFECTOR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 87 | return "MOVE_DUAL_HAND_END_EFFECTOR"; | Control transfer | Executes return "MOVE_DUAL_HAND_END_EFFECTOR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | case ExtendedAction::STOP_HAND_END_EFFECTOR: | Branch, loop or handler | Controls the following block with case ExtendedAction::STOP_HAND_END_EFFECTOR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 90 | return "STOP_HAND_END_EFFECTOR"; | Control transfer | Executes return "STOP_HAND_END_EFFECTOR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | case ExtendedAction::HEAD_CONTROL: | Branch, loop or handler | Controls the following block with case ExtendedAction::HEAD_CONTROL:. | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | return "HEAD_CONTROL"; | Control transfer | Executes return "HEAD_CONTROL"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | case ExtendedAction::GRIPPER_CONTROL: | Branch, loop or handler | Controls the following block with case ExtendedAction::GRIPPER_CONTROL:. | Can change which calls and state updates execute. | Enclosing implementation |
| 96 | return "GRIPPER_CONTROL"; | Control transfer | Executes return "GRIPPER_CONTROL"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | case ExtendedAction::DEXTEROUS_HAND_CONTROL: | Branch, loop or handler | Controls the following block with case ExtendedAction::DEXTEROUS_HAND_CONTROL:. | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | return "DEXTEROUS_HAND_CONTROL"; | Control transfer | Executes return "DEXTEROUS_HAND_CONTROL"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | case ExtendedAction::LOCOMOTION_MOVE: | Branch, loop or handler | Controls the following block with case ExtendedAction::LOCOMOTION_MOVE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 102 | return "LOCOMOTION_MOVE"; | Control transfer | Executes return "LOCOMOTION_MOVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | actionCapabilityStateToString( | Call, signature or argument list | Uses actionCapabilityStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionCapabilityStateToString |
| 110 | ActionCapabilityState state) | Statement / continuation | Contributes ActionCapabilityState state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | switch (state) | Branch, loop or handler | Controls the following block with switch (state). | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | case ActionCapabilityState::ALREADY_IMPLEMENTED: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::ALREADY_IMPLEMENTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 115 | return "ALREADY_IMPLEMENTED"; | Control transfer | Executes return "ALREADY_IMPLEMENTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | case ActionCapabilityState::T2_SUPPORTED: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::T2_SUPPORTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | return "T2_SUPPORTED"; | Control transfer | Executes return "T2_SUPPORTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 121 | T2_SUPPORTED_REQUIRES_ARTIFACT: | Statement / continuation | Contributes T2_SUPPORTED_REQUIRES_ARTIFACT: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | return "T2_SUPPORTED_REQUIRES_ARTIFACT"; | Control transfer | Executes return "T2_SUPPORTED_REQUIRES_ARTIFACT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 125 | CONFIGURATION_DEPENDENT: | Statement / continuation | Contributes CONFIGURATION_DEPENDENT: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | return "CONFIGURATION_DEPENDENT"; | Control transfer | Executes return "CONFIGURATION_DEPENDENT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 129 | NOT_T2_SUPPORTED: | Statement / continuation | Contributes NOT_T2_SUPPORTED: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | return "NOT_T2_SUPPORTED"; | Control transfer | Executes return "NOT_T2_SUPPORTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 133 | EXCLUDED_BY_POLICY: | Statement / continuation | Contributes EXCLUDED_BY_POLICY: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | return "EXCLUDED_BY_POLICY"; | Control transfer | Executes return "EXCLUDED_BY_POLICY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | case ActionCapabilityState:: | Branch, loop or handler | Controls the following block with case ActionCapabilityState::. | Can change which calls and state updates execute. | Enclosing implementation |
| 137 | COVERED_OTHER_SECTION: | Statement / continuation | Contributes COVERED_OTHER_SECTION: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | return "COVERED_OTHER_SECTION"; | Control transfer | Executes return "COVERED_OTHER_SECTION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 142 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | std::vector&lt;ExtendedActionCapability&gt; | Statement / continuation | Contributes std::vector&lt;ExtendedActionCapability&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | makeT2ExtendedActionCatalog() | Call, signature or argument list | Uses makeT2ExtendedActionCatalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeT2ExtendedActionCatalog |
| 146 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | using A = ExtendedAction; | Type, namespace or function declaration | Introduces using A = ExtendedAction;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 148 | using S = ActionCapabilityState; | Type, namespace or function declaration | Introduces using S = ActionCapabilityState;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | return { | Control transfer | Executes return { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | A::WAVE_HAND, | Statement / continuation | Contributes A::WAVE_HAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | S::ALREADY_IMPLEMENTED, | Statement / continuation | Contributes S::ALREADY_IMPLEMENTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | "B1LocoClient::WaveHand", | Statement / continuation | Contributes "B1LocoClient::WaveHand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | "Section 20. T2 start-only behavior already modeled.", | Statement / continuation | Contributes "Section 20. T2 start-only behavior already modeled.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | A::HANDSHAKE, | Statement / continuation | Contributes A::HANDSHAKE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | S::ALREADY_IMPLEMENTED, | Statement / continuation | Contributes S::ALREADY_IMPLEMENTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | "B1LocoClient::Handshake", | Statement / continuation | Contributes "B1LocoClient::Handshake", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | "Section 20.", | Statement / continuation | Contributes "Section 20.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | A::HAND_ON_CHEST_GREETING, | Statement / continuation | Contributes A::HAND_ON_CHEST_GREETING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | S::ALREADY_IMPLEMENTED, | Statement / continuation | Contributes S::ALREADY_IMPLEMENTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | "B1LocoClient::HandOnChestGreeting", | Statement / continuation | Contributes "B1LocoClient::HandOnChestGreeting", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | "Section 20. T2-specific action.", | Statement / continuation | Contributes "Section 20. T2-specific action.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | A::WHOLE_BODY_DANCE, | Statement / continuation | Contributes A::WHOLE_BODY_DANCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | S::ALREADY_IMPLEMENTED, | Statement / continuation | Contributes S::ALREADY_IMPLEMENTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | "B1LocoClient::WholeBodyDance", | Statement / continuation | Contributes "B1LocoClient::WholeBodyDance", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | "Section 20. T2 IDs BowAndArrow and CharlestonDance.", | Statement / continuation | Contributes "Section 20. T2 IDs BowAndArrow and CharlestonDance.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | A::LIE_DOWN, | Statement / continuation | Contributes A::LIE_DOWN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | S::T2_SUPPORTED, | Statement / continuation | Contributes S::T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | "B1LocoClient::LieDown", | Statement / continuation | Contributes "B1LocoClient::LieDown", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | "SDK documents a model-specific T2 trajectory.", | Statement / continuation | Contributes "SDK documents a model-specific T2 trajectory.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | A::GET_UP_V1, | Statement / continuation | Contributes A::GET_UP_V1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | S::T2_SUPPORTED, | Statement / continuation | Contributes S::T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | "B1LocoClient::GetUp", | Statement / continuation | Contributes "B1LocoClient::GetUp", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | "GetUpVersion::kV1 supports T2.", | Statement / continuation | Contributes "GetUpVersion::kV1 supports T2.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | A::GET_UP_V2, | Statement / continuation | Contributes A::GET_UP_V2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | S::NOT_T2_SUPPORTED, | Statement / continuation | Contributes S::NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | "B1LocoClient::GetUp", | Statement / continuation | Contributes "B1LocoClient::GetUp", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | "GetUpVersion::kV2 is K1-only.", | Statement / continuation | Contributes "GetUpVersion::kV2 is K1-only.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | A::GET_UP_WITH_MODE_WALKING_V1, | Statement / continuation | Contributes A::GET_UP_WITH_MODE_WALKING_V1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | S::T2_SUPPORTED, | Statement / continuation | Contributes S::T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | "B1LocoClient::GetUpWithMode", | Statement / continuation | Contributes "B1LocoClient::GetUpWithMode", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | "T2 supports kV1 with walking target mode.", | Statement / continuation | Contributes "T2 supports kV1 with walking target mode.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | A::GET_UP_WITH_MODE_SOCCER, | Statement / continuation | Contributes A::GET_UP_WITH_MODE_SOCCER, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | S::NOT_T2_SUPPORTED, | Statement / continuation | Contributes S::NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | "B1LocoClient::GetUpWithMode", | Statement / continuation | Contributes "B1LocoClient::GetUpWithMode", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | "Soccer mode is disabled on T2.", | Statement / continuation | Contributes "Soccer mode is disabled on T2.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | A::LOAD_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes A::LOAD_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | S::T2_SUPPORTED_REQUIRES_ARTIFACT, | Statement / continuation | Contributes S::T2_SUPPORTED_REQUIRES_ARTIFACT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | "B1LocoClient::LoadCustomTrainedTraj", | Statement / continuation | Contributes "B1LocoClient::LoadCustomTrainedTraj", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | "K1/T2 supported. Requires valid trained trajectory/model files and model parameters.", | Statement / continuation | Contributes "K1/T2 supported. Requires valid trained trajectory/model files and model parameters.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | A::ACTIVATE_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes A::ACTIVATE_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | S::T2_SUPPORTED_REQUIRES_ARTIFACT, | Statement / continuation | Contributes S::T2_SUPPORTED_REQUIRES_ARTIFACT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | "B1LocoClient::ActivateCustomTrainedTraj", | Statement / continuation | Contributes "B1LocoClient::ActivateCustomTrainedTraj", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | "K1/T2 supported. Requires a valid service-assigned trajectory ID.", | Statement / continuation | Contributes "K1/T2 supported. Requires a valid service-assigned trajectory ID.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | A::UNLOAD_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes A::UNLOAD_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | S::T2_SUPPORTED_REQUIRES_ARTIFACT, | Statement / continuation | Contributes S::T2_SUPPORTED_REQUIRES_ARTIFACT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | "B1LocoClient::UnloadCustomTrainedTraj", | Statement / continuation | Contributes "B1LocoClient::UnloadCustomTrainedTraj", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | "K1/T2 supported. Requires a valid loaded trajectory ID.", | Statement / continuation | Contributes "K1/T2 supported. Requires a valid loaded trajectory ID.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | A::GET_TRAINED_TRAJ_STATUS, | Statement / continuation | Contributes A::GET_TRAINED_TRAJ_STATUS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | S::T2_SUPPORTED, | Statement / continuation | Contributes S::T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | "B1LocoClient::GetTrainedTrajStatus", | Statement / continuation | Contributes "B1LocoClient::GetTrainedTrajStatus", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | "Read-only trained-trajectory status query.", | Statement / continuation | Contributes "Read-only trained-trajectory status query.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | A::RECORD_TRAJECTORY, | Statement / continuation | Contributes A::RECORD_TRAJECTORY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | S::NOT_T2_SUPPORTED, | Statement / continuation | Contributes S::NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | "B1LocoClient::RecordTrajectory", | Statement / continuation | Contributes "B1LocoClient::RecordTrajectory", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | "SDK explicitly lists K1/T1 only.", | Statement / continuation | Contributes "SDK explicitly lists K1/T1 only.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | A::REPLAY_TRAJECTORY, | Statement / continuation | Contributes A::REPLAY_TRAJECTORY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | S::NOT_T2_SUPPORTED, | Statement / continuation | Contributes S::NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | "B1LocoClient::ReplayTrajectory", | Statement / continuation | Contributes "B1LocoClient::ReplayTrajectory", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | "SDK explicitly lists K1/T1 only.", | Statement / continuation | Contributes "SDK explicitly lists K1/T1 only.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | A::DANCE, | Statement / continuation | Contributes A::DANCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | S::NOT_T2_SUPPORTED, | Statement / continuation | Contributes S::NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | "B1LocoClient::Dance", | Statement / continuation | Contributes "B1LocoClient::Dance", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | "Upper-body Dance API is K1/T1. T2 uses model-specific WholeBodyDance IDs.", | Statement / continuation | Contributes "Upper-body Dance API is K1/T1. T2 uses model-specific WholeBodyDance IDs.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | A::SHOOT, | Statement / continuation | Contributes A::SHOOT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | S::CONFIGURATION_DEPENDENT, | Statement / continuation | Contributes S::CONFIGURATION_DEPENDENT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | "B1LocoClient::Shoot", | Statement / continuation | Contributes "B1LocoClient::Shoot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | "No model-name gate; requires reachable configured motion.", | Statement / continuation | Contributes "No model-name gate; requires reachable configured motion.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 | A::VISUAL_KICK, | Statement / continuation | Contributes A::VISUAL_KICK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | S::CONFIGURATION_DEPENDENT, | Statement / continuation | Contributes S::CONFIGURATION_DEPENDENT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | "B1LocoClient::VisualKick", | Statement / continuation | Contributes "B1LocoClient::VisualKick", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | "Configuration-dependent motion path.", | Statement / continuation | Contributes "Configuration-dependent motion path.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | A::ENTER_WBC_GAIT, | Statement / continuation | Contributes A::ENTER_WBC_GAIT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | S::CONFIGURATION_DEPENDENT, | Statement / continuation | Contributes S::CONFIGURATION_DEPENDENT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | "B1LocoClient::EnterWBCGait", | Statement / continuation | Contributes "B1LocoClient::EnterWBCGait", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | "No model-name gate; current factory path is primarily K1.", | Statement / continuation | Contributes "No model-name gate; current factory path is primarily K1.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | A::EXIT_WBC_GAIT, | Statement / continuation | Contributes A::EXIT_WBC_GAIT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | S::CONFIGURATION_DEPENDENT, | Statement / continuation | Contributes S::CONFIGURATION_DEPENDENT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | "B1LocoClient::ExitWBCGait", | Statement / continuation | Contributes "B1LocoClient::ExitWBCGait", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | "No model-name gate; current factory path is primarily K1.", | Statement / continuation | Contributes "No model-name gate; current factory path is primarily K1.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | A::LION_DANCE_PREPARE, | Statement / continuation | Contributes A::LION_DANCE_PREPARE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | S::NOT_T2_SUPPORTED, | Statement / continuation | Contributes S::NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | "B1LocoClient::LionDancePrepare", | Statement / continuation | Contributes "B1LocoClient::LionDancePrepare", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | "SDK identifies current lion-dance capability as K1.", | Statement / continuation | Contributes "SDK identifies current lion-dance capability as K1.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | A::LION_DANCE_START, | Statement / continuation | Contributes A::LION_DANCE_START, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | S::NOT_T2_SUPPORTED, | Statement / continuation | Contributes S::NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | "B1LocoClient::LionDanceStart", | Statement / continuation | Contributes "B1LocoClient::LionDanceStart", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | "SDK identifies current lion-dance capability as K1.", | Statement / continuation | Contributes "SDK identifies current lion-dance capability as K1.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | A::LION_DANCE_MOVE, | Statement / continuation | Contributes A::LION_DANCE_MOVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | S::NOT_T2_SUPPORTED, | Statement / continuation | Contributes S::NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | "B1LocoClient::LionDanceMove", | Statement / continuation | Contributes "B1LocoClient::LionDanceMove", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | "SDK identifies current lion-dance capability as K1.", | Statement / continuation | Contributes "SDK identifies current lion-dance capability as K1.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | A::UPPER_BODY_CUSTOM_CONTROL, | Statement / continuation | Contributes A::UPPER_BODY_CUSTOM_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | S::EXCLUDED_BY_POLICY, | Statement / continuation | Contributes S::EXCLUDED_BY_POLICY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | "B1LocoClient::UpperBodyCustomControl", | Statement / continuation | Contributes "B1LocoClient::UpperBodyCustomControl", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | "SDK supports T2 but requires matching low-level model-specific joint commands; excluded by project architecture.", | Statement / continuation | Contributes "SDK supports T2 but requires matching low-level model-specific joint commands; excluded by project architecture.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | A::MOVE_HAND_END_EFFECTOR, | Statement / continuation | Contributes A::MOVE_HAND_END_EFFECTOR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | S::COVERED_OTHER_SECTION, | Statement / continuation | Contributes S::COVERED_OTHER_SECTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | "B1LocoClient::MoveHandEndEffector / V2", | Statement / continuation | Contributes "B1LocoClient::MoveHandEndEffector / V2", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | "Section 21: blocked for T2.", | Statement / continuation | Contributes "Section 21: blocked for T2.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 336 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 | A::MOVE_DUAL_HAND_END_EFFECTOR, | Statement / continuation | Contributes A::MOVE_DUAL_HAND_END_EFFECTOR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | S::COVERED_OTHER_SECTION, | Statement / continuation | Contributes S::COVERED_OTHER_SECTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | "B1LocoClient::MoveDualHandEndEffector", | Statement / continuation | Contributes "B1LocoClient::MoveDualHandEndEffector", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | "Section 21: blocked for T2.", | Statement / continuation | Contributes "Section 21: blocked for T2.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 | A::STOP_HAND_END_EFFECTOR, | Statement / continuation | Contributes A::STOP_HAND_END_EFFECTOR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | S::COVERED_OTHER_SECTION, | Statement / continuation | Contributes S::COVERED_OTHER_SECTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | "B1LocoClient::StopHandEndEffector", | Statement / continuation | Contributes "B1LocoClient::StopHandEndEffector", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | "Section 21: blocked for T2.", | Statement / continuation | Contributes "Section 21: blocked for T2.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | A::HEAD_CONTROL, | Statement / continuation | Contributes A::HEAD_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | S::COVERED_OTHER_SECTION, | Statement / continuation | Contributes S::COVERED_OTHER_SECTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | "B1LocoClient::RotateHead*", | Statement / continuation | Contributes "B1LocoClient::RotateHead*", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | "Section 18.", | Statement / continuation | Contributes "Section 18.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 356 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 358 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 359 | A::GRIPPER_CONTROL, | Statement / continuation | Contributes A::GRIPPER_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | S::COVERED_OTHER_SECTION, | Statement / continuation | Contributes S::COVERED_OTHER_SECTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | "B1LocoClient::ControlGripper", | Statement / continuation | Contributes "B1LocoClient::ControlGripper", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | "Section 22.", | Statement / continuation | Contributes "Section 22.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 | A::DEXTEROUS_HAND_CONTROL, | Statement / continuation | Contributes A::DEXTEROUS_HAND_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | S::COVERED_OTHER_SECTION, | Statement / continuation | Contributes S::COVERED_OTHER_SECTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | "B1LocoClient::ControlDexterousHand", | Statement / continuation | Contributes "B1LocoClient::ControlDexterousHand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | "Section 23.", | Statement / continuation | Contributes "Section 23.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | A::LOCOMOTION_MOVE, | Statement / continuation | Contributes A::LOCOMOTION_MOVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 | S::COVERED_OTHER_SECTION, | Statement / continuation | Contributes S::COVERED_OTHER_SECTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | "B1LocoClient::Move", | Statement / continuation | Contributes "B1LocoClient::Move", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | "Sections 13-17.", | Statement / continuation | Contributes "Sections 13-17.", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 379 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 380 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | const ExtendedActionCapability* | Statement / continuation | Contributes const ExtendedActionCapability* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | findExtendedActionCapability( | Call, signature or argument list | Uses findExtendedActionCapability in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | findExtendedActionCapability |
| 384 | const std::vector&lt;ExtendedActionCapability&gt;& catalog, | Statement / continuation | Contributes const std::vector&lt;ExtendedActionCapability&gt;& catalog, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | ExtendedAction action) | Statement / continuation | Contributes ExtendedAction action) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 387 | for (const auto& item : catalog) | Branch, loop or handler | Controls the following block with for (const auto& item : catalog). | Can change which calls and state updates execute. | Enclosing implementation |
| 388 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 389 | if (item.action == action) | Branch, loop or handler | Controls the following block with if (item.action == action). | Can change which calls and state updates execute. | Enclosing implementation |
| 390 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 391 | return &item; | Control transfer | Executes return &item; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 392 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 396 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 397 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 398 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c6fb5768f55263"></a>

#### 10.1005 Booster_T2/src/core/extended_action_formatter.cpp

- Package and format — · cpp · mode depends on caller. 67 lines.
- Role extended action formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/extended_action_formatter.hpp](part_075.md#f-9cfba88704e5ff).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/extended_action_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string
    8  ExtendedActionFormatter::toText(
    9      const std::vector<ExtendedActionCapability>& catalog) const
   10  {
   11      std::ostringstream out;
   12  
   13      for (const auto& item : catalog)
   14      {
   15          out
   16              << extendedActionToString(item.action)
   17              << " | "
   18              << actionCapabilityStateToString(item.state)
   19              << " | "
   20              << item.sdk_method
   21              << " | executable_section24="
   22              << (item.executable_in_section24 ? "true" : "false")
   23              << "\n";
   24      }
   25  
   26      return out.str();
   27  }
   28  
   29  std::string
   30  ExtendedActionFormatter::toJson(
   31      const std::vector<ExtendedActionCapability>& catalog) const
   32  {
   33      std::ostringstream out;
   34  
   35      out << "[";
   36  
   37      for (std::size_t i = 0; i < catalog.size(); ++i)
   38      {
   39          if (i != 0)
   40          {
   41              out << ",";
   42          }
   43  
   44          const auto& item = catalog[i];
   45  
   46          out
   47              << "{"
   48              << "\"action\":\""
   49              << extendedActionToString(item.action)
   50              << "\","
   51              << "\"state\":\""
   52              << actionCapabilityStateToString(item.state)
   53              << "\","
   54              << "\"sdk_method\":\""
   55              << item.sdk_method
   56              << "\","
   57              << "\"executable_section24\":"
   58              << (item.executable_in_section24 ? "true" : "false")
   59              << "}";
   60      }
   61  
   62      out << "]";
   63  
   64      return out.str();
   65  }
   66  
   67  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/extended_action_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ExtendedActionFormatter::toText( | Call, signature or argument list | Uses ExtendedActionFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtendedActionFormatter::toText |
| 9 | const std::vector&lt;ExtendedActionCapability&gt;& catalog) const | Statement / continuation | Contributes const std::vector&lt;ExtendedActionCapability&gt;& catalog) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | for (const auto& item : catalog) | Branch, loop or handler | Controls the following block with for (const auto& item : catalog). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | &lt;&lt; extendedActionToString(item.action) | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 17 | &lt;&lt; " \| " | JSX or markup | Contributes &lt;&lt; " \| " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; actionCapabilityStateToString(item.state) | Call, signature or argument list | Uses actionCapabilityStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionCapabilityStateToString |
| 19 | &lt;&lt; " \| " | JSX or markup | Contributes &lt;&lt; " \| " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; item.sdk_method | JSX or markup | Contributes &lt;&lt; item.sdk_method to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; " \| executable_section24=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " \| executable_section24=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | &lt;&lt; (item.executable_in_section24 ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (item.executable_in_section24 ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ExtendedActionFormatter::toJson( | Call, signature or argument list | Uses ExtendedActionFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExtendedActionFormatter::toJson |
| 31 | const std::vector&lt;ExtendedActionCapability&gt;& catalog) const | Statement / continuation | Contributes const std::vector&lt;ExtendedActionCapability&gt;& catalog) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | out &lt;&lt; "["; | Statement / continuation | Contributes out &lt;&lt; "["; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | for (std::size_t i = 0; i &lt; catalog.size(); ++i) | Branch, loop or handler | Controls the following block with for (std::size_t i = 0; i &lt; catalog.size(); ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | if (i != 0) | Branch, loop or handler | Controls the following block with if (i != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | out &lt;&lt; ","; | Statement / continuation | Contributes out &lt;&lt; ","; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | const auto& item = catalog[i]; | Assignment / declaration | Sets or initializes state with const auto& item = catalog[i];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\"action\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"action\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; extendedActionToString(item.action) | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 50 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; "\\"state\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"state\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; actionCapabilityStateToString(item.state) | Call, signature or argument list | Uses actionCapabilityStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionCapabilityStateToString |
| 53 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; "\\"sdk_method\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"sdk_method\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;&lt; item.sdk_method | JSX or markup | Contributes &lt;&lt; item.sdk_method to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;&lt; "\\"executable_section24\\":" | JSX or markup | Contributes &lt;&lt; "\\"executable_section24\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;&lt; (item.executable_in_section24 ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (item.executable_in_section24 ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | out &lt;&lt; "]"; | Statement / continuation | Contributes out &lt;&lt; "]"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1d97cf89dc3426"></a>

#### 10.1006 Booster_T2/src/core/gamepad_axis.cpp

- Package and format — · cpp · mode depends on caller. 59 lines.
- Role gamepad axis — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gamepad_axis.hpp](part_075.md#f-57e3be14e102aa).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gamepad_axis.hpp"
    2  
    3  #include <algorithm>
    4  #include <cmath>
    5  
    6  namespace booster_t2 {
    7  
    8  float
    9  GamepadAxis::normalize(
   10      std::int16_t raw)
   11  {
   12      if (raw >= 0)
   13      {
   14          return
   15              std::min(
   16                  1.0F,
   17                  static_cast<float>(raw) /
   18                      32767.0F);
   19      }
   20  
   21      return
   22          std::max(
   23              -1.0F,
   24              static_cast<float>(raw) /
   25                  32768.0F);
   26  }
   27  
   28  float
   29  GamepadAxis::applyDeadzone(
   30      float value,
   31      float deadzone)
   32  {
   33      deadzone =
   34          std::clamp(
   35              deadzone,
   36              0.0F,
   37              0.99F);
   38  
   39      const float magnitude =
   40          std::fabs(value);
   41  
   42      if (magnitude <= deadzone)
   43      {
   44          return 0.0F;
   45      }
   46  
   47      const float scaled =
   48          (magnitude - deadzone) /
   49          (1.0F - deadzone);
   50  
   51      return
   52          std::copysign(
   53              std::min(
   54                  1.0F,
   55                  scaled),
   56              value);
   57  }
   58  
   59  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gamepad_axis.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_axis.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;algorithm&gt; | Preprocessor directive | Applies #include &lt;algorithm&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | float | Statement / continuation | Contributes float to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | GamepadAxis::normalize( | Call, signature or argument list | Uses GamepadAxis::normalize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::normalize |
| 10 | std::int16_t raw) | Statement / continuation | Contributes std::int16_t raw) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | if (raw &gt;= 0) | Branch, loop or handler | Controls the following block with if (raw &gt;= 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | std::min( | Call, signature or argument list | Uses std::min in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::min |
| 16 | 1.0F, | Statement / continuation | Contributes 1.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | static_cast&lt;float&gt;(raw) / | Call, signature or argument list | Uses float&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt; |
| 18 | 32767.0F); | Statement / continuation | Contributes 32767.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | std::max( | Call, signature or argument list | Uses std::max in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::max |
| 23 | -1.0F, | Statement / continuation | Contributes -1.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | static_cast&lt;float&gt;(raw) / | Call, signature or argument list | Uses float&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt; |
| 25 | 32768.0F); | Statement / continuation | Contributes 32768.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | float | Statement / continuation | Contributes float to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | GamepadAxis::applyDeadzone( | Call, signature or argument list | Uses GamepadAxis::applyDeadzone in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::applyDeadzone |
| 30 | float value, | Statement / continuation | Contributes float value, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | float deadzone) | Statement / continuation | Contributes float deadzone) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | deadzone = | Statement / continuation | Contributes deadzone = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | std::clamp( | Call, signature or argument list | Uses std::clamp in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::clamp |
| 35 | deadzone, | Statement / continuation | Contributes deadzone, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | 0.99F); | Statement / continuation | Contributes 0.99F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | const float magnitude = | Statement / continuation | Contributes const float magnitude = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | std::fabs(value); | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if (magnitude &lt;= deadzone) | Branch, loop or handler | Controls the following block with if (magnitude &lt;= deadzone). | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | return 0.0F; | Control transfer | Executes return 0.0F; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | const float scaled = | Statement / continuation | Contributes const float scaled = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | (magnitude - deadzone) / | Statement / continuation | Contributes (magnitude - deadzone) / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | (1.0F - deadzone); | Statement / continuation | Contributes (1.0F - deadzone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | std::copysign( | Call, signature or argument list | Uses std::copysign in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::copysign |
| 53 | std::min( | Call, signature or argument list | Uses std::min in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::min |
| 54 | 1.0F, | Statement / continuation | Contributes 1.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | scaled), | Statement / continuation | Contributes scaled), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | value); | Statement / continuation | Contributes value); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f1169fbe2cb021"></a>

#### 10.1007 Booster_T2/src/core/gamepad_teleop.cpp

- Package and format — · cpp · mode depends on caller. 36 lines.
- Role gamepad teleop — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gamepad_teleop.hpp](part_075.md#f-2b6a9397cc1722).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gamepad_teleop.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  gamepadTeleopStatusToString(
    7      GamepadTeleopStatus status)
    8  {
    9      switch (status)
   10      {
   11          case GamepadTeleopStatus::IDLE:
   12              return "IDLE";
   13  
   14          case GamepadTeleopStatus::MOTION_REQUEST:
   15              return "MOTION_REQUEST";
   16  
   17          case GamepadTeleopStatus::STOP_REQUEST:
   18              return "STOP_REQUEST";
   19  
   20          case GamepadTeleopStatus::INVALID_INPUT:
   21              return "INVALID_INPUT";
   22  
   23          case GamepadTeleopStatus::DISCONNECTED:
   24              return "DISCONNECTED";
   25  
   26          case GamepadTeleopStatus::READ_ERROR:
   27              return "READ_ERROR";
   28  
   29          case GamepadTeleopStatus::BLOCKED_SUPERVISOR:
   30              return "BLOCKED_SUPERVISOR";
   31      }
   32  
   33      return "UNKNOWN";
   34  }
   35  
   36  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gamepad_teleop.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | gamepadTeleopStatusToString( | Call, signature or argument list | Uses gamepadTeleopStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gamepadTeleopStatusToString |
| 7 | GamepadTeleopStatus status) | Statement / continuation | Contributes GamepadTeleopStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case GamepadTeleopStatus::IDLE: | Branch, loop or handler | Controls the following block with case GamepadTeleopStatus::IDLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "IDLE"; | Control transfer | Executes return "IDLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case GamepadTeleopStatus::MOTION_REQUEST: | Branch, loop or handler | Controls the following block with case GamepadTeleopStatus::MOTION_REQUEST:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "MOTION_REQUEST"; | Control transfer | Executes return "MOTION_REQUEST"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | case GamepadTeleopStatus::STOP_REQUEST: | Branch, loop or handler | Controls the following block with case GamepadTeleopStatus::STOP_REQUEST:. | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | return "STOP_REQUEST"; | Control transfer | Executes return "STOP_REQUEST"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | case GamepadTeleopStatus::INVALID_INPUT: | Branch, loop or handler | Controls the following block with case GamepadTeleopStatus::INVALID_INPUT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | return "INVALID_INPUT"; | Control transfer | Executes return "INVALID_INPUT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | case GamepadTeleopStatus::DISCONNECTED: | Branch, loop or handler | Controls the following block with case GamepadTeleopStatus::DISCONNECTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | return "DISCONNECTED"; | Control transfer | Executes return "DISCONNECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | case GamepadTeleopStatus::READ_ERROR: | Branch, loop or handler | Controls the following block with case GamepadTeleopStatus::READ_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | return "READ_ERROR"; | Control transfer | Executes return "READ_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | case GamepadTeleopStatus::BLOCKED_SUPERVISOR: | Branch, loop or handler | Controls the following block with case GamepadTeleopStatus::BLOCKED_SUPERVISOR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | return "BLOCKED_SUPERVISOR"; | Control transfer | Executes return "BLOCKED_SUPERVISOR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-90d0e5503b9ae7"></a>

#### 10.1008 Booster_T2/src/core/gamepad_teleop_evaluator.cpp

- Package and format — · cpp · mode depends on caller. 52 lines.
- Role gamepad teleop evaluator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gamepad_teleop_evaluator.hpp](part_075.md#f-4a962894e88b87).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gamepad_teleop_evaluator.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  GamepadTeleopDecision
    6  GamepadTeleopEvaluator::evaluate(
    7      const GamepadTeleopDecision& mapped,
    8      const LocomotionSupervisorContext& context) const
    9  {
   10      GamepadTeleopDecision result =
   11          mapped;
   12  
   13      if (
   14          mapped.status !=
   15          GamepadTeleopStatus::MOTION_REQUEST)
   16      {
   17          return result;
   18      }
   19  
   20      LocomotionSupervisor supervisor;
   21  
   22      result.supervisor_evaluated = true;
   23  
   24      result.supervisor_decision =
   25          supervisor.evaluate(
   26              mapped.command,
   27              context);
   28  
   29      result.motion_authorized =
   30          result.supervisor_decision.authorized;
   31  
   32      if (!result.motion_authorized)
   33      {
   34          result.status =
   35              GamepadTeleopStatus::
   36                  BLOCKED_SUPERVISOR;
   37  
   38          result.stop_required = true;
   39  
   40          result.reason =
   41              result.supervisor_decision.reason;
   42  
   43          return result;
   44      }
   45  
   46      result.reason =
   47          "Gamepad motion authorized";
   48  
   49      return result;
   50  }
   51  
   52  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gamepad_teleop_evaluator.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_evaluator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | GamepadTeleopDecision | Statement / continuation | Contributes GamepadTeleopDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | GamepadTeleopEvaluator::evaluate( | Call, signature or argument list | Uses GamepadTeleopEvaluator::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadTeleopEvaluator::evaluate |
| 7 | const GamepadTeleopDecision& mapped, | Statement / continuation | Contributes const GamepadTeleopDecision& mapped, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | const LocomotionSupervisorContext& context) const | Statement / continuation | Contributes const LocomotionSupervisorContext& context) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | GamepadTeleopDecision result = | Statement / continuation | Contributes GamepadTeleopDecision result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | mapped; | Statement / continuation | Contributes mapped; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | mapped.status != | Statement / continuation | Contributes mapped.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | GamepadTeleopStatus::MOTION_REQUEST) | Statement / continuation | Contributes GamepadTeleopStatus::MOTION_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | LocomotionSupervisor supervisor; | Statement / continuation | Contributes LocomotionSupervisor supervisor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | result.supervisor_evaluated = true; | Assignment / declaration | Sets or initializes state with result.supervisor_evaluated = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | result.supervisor_decision = | Statement / continuation | Contributes result.supervisor_decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | supervisor.evaluate( | Call, signature or argument list | Uses supervisor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | supervisor.evaluate |
| 26 | mapped.command, | Statement / continuation | Contributes mapped.command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | result.motion_authorized = | Statement / continuation | Contributes result.motion_authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | result.supervisor_decision.authorized; | Statement / continuation | Contributes result.supervisor_decision.authorized; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | if (!result.motion_authorized) | Branch, loop or handler | Controls the following block with if (!result.motion_authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | GamepadTeleopStatus:: | Statement / continuation | Contributes GamepadTeleopStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | BLOCKED_SUPERVISOR; | Statement / continuation | Contributes BLOCKED_SUPERVISOR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | result.stop_required = true; | Assignment / declaration | Sets or initializes state with result.stop_required = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | result.supervisor_decision.reason; | Statement / continuation | Contributes result.supervisor_decision.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "Gamepad motion authorized"; | Statement / continuation | Contributes "Gamepad motion authorized"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b8076e0ed6c0a1"></a>

#### 10.1009 Booster_T2/src/core/gamepad_teleop_formatter.cpp

- Package and format — · cpp · mode depends on caller. 117 lines.
- Role gamepad teleop formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gamepad_teleop_formatter.hpp](part_075.md#f-59f02e489b0ab2).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gamepad_teleop_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  GamepadTeleopFormatter::toText(
   10      const GamepadTeleopDecision& d) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << "status="
   16          << gamepadTeleopStatusToString(
   17                 d.status)
   18          << "\n"
   19  
   20          << "vx_mps="
   21          << std::fixed
   22          << std::setprecision(4)
   23          << d.command.vx_mps
   24          << "\n"
   25  
   26          << "vy_mps="
   27          << d.command.vy_mps
   28          << "\n"
   29  
   30          << "vyaw_rad_s="
   31          << d.command.vyaw_rad_s
   32          << "\n"
   33  
   34          << "duration_ms="
   35          << d.command.duration_ms
   36          << "\n"
   37  
   38          << "supervisor_evaluated="
   39          << (
   40              d.supervisor_evaluated
   41                  ? "true"
   42                  : "false")
   43          << "\n"
   44  
   45          << "motion_authorized="
   46          << (
   47              d.motion_authorized
   48                  ? "true"
   49                  : "false")
   50          << "\n"
   51  
   52          << "stop_required="
   53          << (
   54              d.stop_required
   55                  ? "true"
   56                  : "false")
   57          << "\n"
   58  
   59          << "reason="
   60          << d.reason
   61          << "\n";
   62  
   63      return out.str();
   64  }
   65  
   66  std::string
   67  GamepadTeleopFormatter::toJson(
   68      const GamepadTeleopDecision& d) const
   69  {
   70      std::ostringstream out;
   71  
   72      out
   73          << "{"
   74          << "\"status\":\""
   75          << gamepadTeleopStatusToString(
   76                 d.status)
   77          << "\","
   78  
   79          << "\"command\":{"
   80          << "\"vx\":"
   81          << d.command.vx_mps
   82          << ","
   83          << "\"vy\":"
   84          << d.command.vy_mps
   85          << ","
   86          << "\"vyaw\":"
   87          << d.command.vyaw_rad_s
   88          << ","
   89          << "\"duration_ms\":"
   90          << d.command.duration_ms
   91          << "},"
   92  
   93          << "\"supervisor_evaluated\":"
   94          << (
   95              d.supervisor_evaluated
   96                  ? "true"
   97                  : "false")
   98          << ","
   99  
  100          << "\"motion_authorized\":"
  101          << (
  102              d.motion_authorized
  103                  ? "true"
  104                  : "false")
  105          << ","
  106  
  107          << "\"stop_required\":"
  108          << (
  109              d.stop_required
  110                  ? "true"
  111                  : "false")
  112          << "}";
  113  
  114      return out.str();
  115  }
  116  
  117  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gamepad_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | GamepadTeleopFormatter::toText( | Call, signature or argument list | Uses GamepadTeleopFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadTeleopFormatter::toText |
| 10 | const GamepadTeleopDecision& d) const | Statement / continuation | Contributes const GamepadTeleopDecision& d) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | &lt;&lt; gamepadTeleopStatusToString( | Call, signature or argument list | Uses gamepadTeleopStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gamepadTeleopStatusToString |
| 17 | d.status) | Statement / continuation | Contributes d.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | &lt;&lt; "vx_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vx_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 23 | &lt;&lt; d.command.vx_mps | JSX or markup | Contributes &lt;&lt; d.command.vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "vy_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vy_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; d.command.vy_mps | JSX or markup | Contributes &lt;&lt; d.command.vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "vyaw_rad_s=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vyaw_rad_s=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; d.command.vyaw_rad_s | JSX or markup | Contributes &lt;&lt; d.command.vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; d.command.duration_ms | JSX or markup | Contributes &lt;&lt; d.command.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "supervisor_evaluated=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "supervisor_evaluated=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | d.supervisor_evaluated | Statement / continuation | Contributes d.supervisor_evaluated to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | &lt;&lt; "motion_authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | d.motion_authorized | Statement / continuation | Contributes d.motion_authorized to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | &lt;&lt; "stop_required=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_required=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | d.stop_required | Statement / continuation | Contributes d.stop_required to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | &lt;&lt; "reason=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reason=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | &lt;&lt; d.reason | JSX or markup | Contributes &lt;&lt; d.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | GamepadTeleopFormatter::toJson( | Call, signature or argument list | Uses GamepadTeleopFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadTeleopFormatter::toJson |
| 68 | const GamepadTeleopDecision& d) const | Statement / continuation | Contributes const GamepadTeleopDecision& d) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | &lt;&lt; gamepadTeleopStatusToString( | Call, signature or argument list | Uses gamepadTeleopStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gamepadTeleopStatusToString |
| 76 | d.status) | Statement / continuation | Contributes d.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | &lt;&lt; "\\"command\\":{" | JSX or markup | Contributes &lt;&lt; "\\"command\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "\\"vx\\":" | JSX or markup | Contributes &lt;&lt; "\\"vx\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; d.command.vx_mps | JSX or markup | Contributes &lt;&lt; d.command.vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; "\\"vy\\":" | JSX or markup | Contributes &lt;&lt; "\\"vy\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; d.command.vy_mps | JSX or markup | Contributes &lt;&lt; d.command.vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "\\"vyaw\\":" | JSX or markup | Contributes &lt;&lt; "\\"vyaw\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; d.command.vyaw_rad_s | JSX or markup | Contributes &lt;&lt; d.command.vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; "\\"duration_ms\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ms\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; d.command.duration_ms | JSX or markup | Contributes &lt;&lt; d.command.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | &lt;&lt; "\\"supervisor_evaluated\\":" | JSX or markup | Contributes &lt;&lt; "\\"supervisor_evaluated\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | d.supervisor_evaluated | Statement / continuation | Contributes d.supervisor_evaluated to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | &lt;&lt; "\\"motion_authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"motion_authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | d.motion_authorized | Statement / continuation | Contributes d.motion_authorized to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | &lt;&lt; "\\"stop_required\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_required\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | d.stop_required | Statement / continuation | Contributes d.stop_required to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

