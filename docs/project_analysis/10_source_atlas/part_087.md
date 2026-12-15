# Source atlas · Part 87

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_086.md) · [Next part](part_088.md)

<a id="f-fbb9ba7f5c652b"></a>

#### 10.1205 Booster_T2/tools/booster_real_linear_motion_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 445 lines.
- Role booster real linear motion probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
   44              << static_cast<int>(mode.mode_)
   45              << std::endl;
   46      }
   47  
   48      std::cout
   49          << prefix
   50          << ".get_status_rc="
   51          << status_rc
   52          << std::endl;
   53  
   54      if (RpcOk(status_rc))
   55      {
   56          std::cout
   57              << prefix
   58              << ".current_mode="
   59              << static_cast<int>(
   60                     status.current_mode_)
   61              << std::endl;
   62  
   63          std::cout
   64              << prefix
   65              << ".body_control="
   66              << static_cast<int>(
   67                     status.current_body_control_)
   68              << std::endl;
   69  
   70          std::cout
   71              << prefix
   72              << ".action_count="
   73              << status.current_actions_.size()
   74              << std::endl;
   75      }
   76  }
   77  
   78  }  // namespace
   79  
   80  int main(int argc, char** argv)
   81  {
   82      if (argc < 2)
   83      {
   84          std::cout
   85              << "Usage:\n"
   86              << "  "
   87              << argv[0]
   88              << " <network_interface> [domain_id] [--execute]\n\n"
   89  
   90              << "Default:\n"
   91              << "  status-only, no motion\n\n"
   92  
   93              << "Physical locomotion:\n"
   94              << "  add --execute\n";
   95  
   96          return 1;
   97      }
   98  
   99      const std::string interface =
  100          argv[1];
  101  
  102      const int domain_id =
  103          argc >= 3
  104              ? std::atoi(argv[2])
  105              : 0;
  106  
  107      bool execute = false;
  108  
  109      for (int i = 3; i < argc; ++i)
  110      {
  111          if (
  112              std::string(argv[i]) ==
  113              "--execute")
  114          {
  115              execute = true;
  116          }
  117      }
  118  
  119      /*
  120       * Conservative development test parameters.
  121       * NOT robot hardware limits.
  122       */
  123      constexpr float kTestSpeed =
  124          0.10F;
  125  
  126      constexpr int kMoveDurationMs =
  127          1000;
  128  
  129      std::cout
  130          << "============================================================\n"
  131          << " BOOSTER T2 REAL LINEAR MOTION PROBE\n"
  132          << "============================================================\n"
  133          << "interface="
  134          << interface
  135          << "\n"
  136          << "domain_id="
  137          << domain_id
  138          << "\n"
  139          << "execute="
  140          << execute
  141          << "\n"
  142          << "test_speed_mps="
  143          << kTestSpeed
  144          << "\n"
  145          << "test_duration_ms="
  146          << kMoveDurationMs
  147          << "\n"
  148          << "low_level_publishers=0\n"
  149          << "joint_ctrl_used=false\n"
  150          << "custom_gait=false\n"
  151          << "============================================================"
  152          << std::endl;
  153  
  154      booster::robot::ChannelFactory::Instance()->Init(
  155          domain_id,
  156          interface);
  157  
  158      booster::robot::b1::B1LocoClient client;
  159  
  160      client.Init();
  161  
  162      std::cout
  163          << "Waiting for Loco service..."
  164          << std::endl;
  165  
  166      if (!client.WaitForService(3000))
  167      {
  168          std::cout
  169              << "[REAL TEST NOT READY] "
  170              << "B1LocoClient service unavailable"
  171              << std::endl;
  172  
  173          return 2;
  174      }
  175  
  176      std::cout
  177          << "[PASS] B1LocoClient service available"
  178          << std::endl;
  179  
  180      PrintStatus(
  181          client,
  182          "before");
  183  
  184      if (!execute)
  185      {
  186          std::cout
  187              << "============================================================"
  188              << std::endl;
  189  
  190          std::cout
  191              << "[PASS] REAL DRY-RUN"
  192              << std::endl;
  193  
  194          std::cout
  195              << "motion_commands_sent=0"
  196              << std::endl;
  197  
  198          std::cout
  199              << "Use --execute only with the physical T2 ready."
  200              << std::endl;
  201  
  202          return 0;
  203      }
  204  
  205      std::cout
  206          << "============================================================"
  207          << std::endl;
  208  
  209      std::cout
  210          << " PHYSICAL MOTION ENABLED"
  211          << std::endl;
  212  
  213      std::cout
  214          << "============================================================"
  215          << std::endl;
  216  
  217      /*
  218       * Robot should already be upright and stable.
  219       * Enter official walking mode.
  220       */
  221      std::cout
  222          << "Step 1: ChangeMode(kWalking)"
  223          << std::endl;
  224  
  225      const int32_t walking_rc =
  226          client.ChangeMode(
  227              booster::robot::RobotMode::kWalking);
  228  
  229      std::cout
  230          << "walking_mode_rpc_code="
  231          << walking_rc
  232          << std::endl;
  233  
  234      if (!RpcOk(walking_rc))
  235      {
  236          std::cerr
  237              << "[FAIL] ChangeMode(kWalking)"
  238              << std::endl;
  239  
  240          return 3;
  241      }
  242  
  243      std::this_thread::sleep_for(
  244          std::chrono::milliseconds(1500));
  245  
  246      PrintStatus(
  247          client,
  248          "walking");
  249  
  250      /*
  251       * Forward.
  252       */
  253      std::cout
  254          << "Step 2: Move forward"
  255          << std::endl;
  256  
  257      const int32_t forward_rc =
  258          client.Move(
  259              +kTestSpeed,
  260              0.0F,
  261              0.0F);
  262  
  263      std::cout
  264          << "forward_rpc_code="
  265          << forward_rc
  266          << std::endl;
  267  
  268      if (!RpcOk(forward_rc))
  269      {
  270          /*
  271           * Always attempt a stop.
  272           */
  273          const int32_t emergency_stop_rc =
  274              client.Move(
  275                  0.0F,
  276                  0.0F,
  277                  0.0F);
  278  
  279          std::cerr
  280              << "stop_after_forward_failure_rc="
  281              << emergency_stop_rc
  282              << std::endl;
  283  
  284          std::cerr
  285              << "[FAIL] Forward Move()"
  286              << std::endl;
  287  
  288          return 4;
  289      }
  290  
  291      std::this_thread::sleep_for(
  292          std::chrono::milliseconds(
  293              kMoveDurationMs));
  294  
  295      const int32_t forward_stop_rc =
  296          client.Move(
  297              0.0F,
  298              0.0F,
  299              0.0F);
  300  
  301      std::cout
  302          << "forward_stop_rpc_code="
  303          << forward_stop_rc
  304          << std::endl;
  305  
  306      if (!RpcOk(forward_stop_rc))
  307      {
  308          std::cerr
  309              << "[FAIL] Forward stop"
  310              << std::endl;
  311  
  312          return 5;
  313      }
  314  
  315      std::this_thread::sleep_for(
  316          std::chrono::milliseconds(1500));
  317  
  318      /*
  319       * Backward.
  320       */
  321      std::cout
  322          << "Step 3: Move backward"
  323          << std::endl;
  324  
  325      const int32_t backward_rc =
  326          client.Move(
  327              -kTestSpeed,
  328              0.0F,
  329              0.0F);
  330  
  331      std::cout
  332          << "backward_rpc_code="
  333          << backward_rc
  334          << std::endl;
  335  
  336      if (!RpcOk(backward_rc))
  337      {
  338          const int32_t emergency_stop_rc =
  339              client.Move(
  340                  0.0F,
  341                  0.0F,
  342                  0.0F);
  343  
  344          std::cerr
  345              << "stop_after_backward_failure_rc="
  346              << emergency_stop_rc
  347              << std::endl;
  348  
  349          std::cerr
  350              << "[FAIL] Backward Move()"
  351              << std::endl;
  352  
  353          return 6;
  354      }
  355  
  356      std::this_thread::sleep_for(
  357          std::chrono::milliseconds(
  358              kMoveDurationMs));
  359  
  360      const int32_t backward_stop_rc =
  361          client.Move(
  362              0.0F,
  363              0.0F,
  364              0.0F);
  365  
  366      std::cout
  367          << "backward_stop_rpc_code="
  368          << backward_stop_rc
  369          << std::endl;
  370  
  371      if (!RpcOk(backward_stop_rc))
  372      {
  373          std::cerr
  374              << "[FAIL] Backward stop"
  375              << std::endl;
  376  
  377          return 7;
  378      }
  379  
  380      std::this_thread::sleep_for(
  381          std::chrono::milliseconds(1000));
  382  
  383      PrintStatus(
  384          client,
  385          "after");
  386  
  387      /*
  388       * Return to standing/preparation mode.
  389       */
  390      std::cout
  391          << "Step 4: Return to kPrepare"
  392          << std::endl;
  393  
  394      const int32_t prepare_rc =
  395          client.ChangeMode(
  396              booster::robot::RobotMode::kPrepare);
  397  
  398      std::cout
  399          << "prepare_rpc_code="
  400          << prepare_rc
  401          << std::endl;
  402  
  403      if (!RpcOk(prepare_rc))
  404      {
  405          std::cerr
  406              << "[WARN] Could not return to kPrepare"
  407              << std::endl;
  408  
  409          return 8;
  410      }
  411  
  412      std::cout
  413          << "============================================================"
  414          << std::endl;
  415  
  416      std::cout
  417          << "[PASS] walking mode accepted"
  418          << std::endl;
  419  
  420      std::cout
  421          << "[PASS] forward Move() accepted"
  422          << std::endl;
  423  
  424      std::cout
  425          << "[PASS] forward stop accepted"
  426          << std::endl;
  427  
  428      std::cout
  429          << "[PASS] backward Move() accepted"
  430          << std::endl;
  431  
  432      std::cout
  433          << "[PASS] backward stop accepted"
  434          << std::endl;
  435  
  436      std::cout
  437          << "[PASS] returned to kPrepare"
  438          << std::endl;
  439  
  440      std::cout
  441          << "[PASS] Section 13 real locomotion path"
  442          << std::endl;
  443  
  444      return 0;
  445  }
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
| 44 | &lt;&lt; static_cast&lt;int&gt;(mode.mode_) | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 45 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; ".get_status_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".get_status_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; status_rc | JSX or markup | Contributes &lt;&lt; status_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | if (RpcOk(status_rc)) | Branch, loop or handler | Controls the following block with if (RpcOk(status_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;&lt; ".current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 60 | status.current_mode_) | Statement / continuation | Contributes status.current_mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; ".body_control=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".body_control=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 67 | status.current_body_control_) | Statement / continuation | Contributes status.current_body_control_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; ".action_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".action_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; status.current_actions_.size() | Call, signature or argument list | Uses status.current_actions_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status.current_actions_.size |
| 74 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | &lt;&lt; "Default:\\n" | JSX or markup | Contributes &lt;&lt; "Default:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; "  status-only, no motion\\n\\n" | JSX or markup | Contributes &lt;&lt; " status-only, no motion\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | &lt;&lt; "Physical locomotion:\\n" | JSX or markup | Contributes &lt;&lt; "Physical locomotion:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; "  add --execute\\n"; | JSX or markup | Contributes &lt;&lt; " add --execute\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | ? std::atoi(argv[2]) | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 105 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | for (int i = 3; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 3; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 112 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 113 | "--execute") | Statement / continuation | Contributes "--execute") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | * Conservative development test parameters. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | * NOT robot hardware limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | constexpr float kTestSpeed = | Statement / continuation | Contributes constexpr float kTestSpeed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | 0.10F; | Statement / continuation | Contributes 0.10F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | constexpr int kMoveDurationMs = | Statement / continuation | Contributes constexpr int kMoveDurationMs = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; " BOOSTER T2 REAL LINEAR MOTION PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL LINEAR MOTION PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 137 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; "execute=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 140 | &lt;&lt; execute | JSX or markup | Contributes &lt;&lt; execute to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; "test_speed_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_speed_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 143 | &lt;&lt; kTestSpeed | JSX or markup | Contributes &lt;&lt; kTestSpeed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | &lt;&lt; "test_duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 | &lt;&lt; kMoveDurationMs | JSX or markup | Contributes &lt;&lt; kMoveDurationMs to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; "low_level_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 150 | &lt;&lt; "custom_gait=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_gait=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 151 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 155 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | &lt;&lt; "Waiting for Loco service..." | JSX or markup | Contributes &lt;&lt; "Waiting for Loco service..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 167 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 181 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | "before"); | Statement / continuation | Contributes "before"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 185 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 188 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | &lt;&lt; "[PASS] REAL DRY-RUN" | JSX or markup | Contributes &lt;&lt; "[PASS] REAL DRY-RUN" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 196 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | &lt;&lt; "Use --execute only with the physical T2 ready." | JSX or markup | Contributes &lt;&lt; "Use --execute only with the physical T2 ready." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 203 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | &lt;&lt; " PHYSICAL MOTION ENABLED" | JSX or markup | Contributes &lt;&lt; " PHYSICAL MOTION ENABLED" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 211 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 215 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 218 | * Robot should already be upright and stable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 219 | * Enter official walking mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 220 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 221 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | &lt;&lt; "Step 1: ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 223 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | const int32_t walking_rc = | Statement / continuation | Contributes const int32_t walking_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 227 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | &lt;&lt; "walking_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "walking_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 231 | &lt;&lt; walking_rc | JSX or markup | Contributes &lt;&lt; walking_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | if (!RpcOk(walking_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(walking_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 235 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | &lt;&lt; "[FAIL] ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 238 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 241 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 244 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 247 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | "walking"); | Statement / continuation | Contributes "walking"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | * Forward. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | &lt;&lt; "Step 2: Move forward" | JSX or markup | Contributes &lt;&lt; "Step 2: Move forward" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 255 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | const int32_t forward_rc = | Statement / continuation | Contributes const int32_t forward_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 259 | +kTestSpeed, | Statement / continuation | Contributes +kTestSpeed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | &lt;&lt; "forward_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "forward_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 265 | &lt;&lt; forward_rc | JSX or markup | Contributes &lt;&lt; forward_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 266 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | if (!RpcOk(forward_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(forward_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 269 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 271 | * Always attempt a stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 273 | const int32_t emergency_stop_rc = | Statement / continuation | Contributes const int32_t emergency_stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 275 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | &lt;&lt; "stop_after_forward_failure_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_after_forward_failure_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 281 | &lt;&lt; emergency_stop_rc | JSX or markup | Contributes &lt;&lt; emergency_stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 282 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | &lt;&lt; "[FAIL] Forward Move()" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 286 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 289 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 292 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 293 | kMoveDurationMs)); | Statement / continuation | Contributes kMoveDurationMs)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | const int32_t forward_stop_rc = | Statement / continuation | Contributes const int32_t forward_stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 297 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | &lt;&lt; "forward_stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "forward_stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 303 | &lt;&lt; forward_stop_rc | JSX or markup | Contributes &lt;&lt; forward_stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 304 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | if (!RpcOk(forward_stop_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(forward_stop_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 307 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | &lt;&lt; "[FAIL] Forward stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] Forward stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 310 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | return 5; | Control transfer | Executes return 5; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 313 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 316 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 319 | * Backward. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 320 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 321 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | &lt;&lt; "Step 3: Move backward" | JSX or markup | Contributes &lt;&lt; "Step 3: Move backward" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 323 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | const int32_t backward_rc = | Statement / continuation | Contributes const int32_t backward_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 327 | -kTestSpeed, | Statement / continuation | Contributes -kTestSpeed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | &lt;&lt; "backward_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backward_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 333 | &lt;&lt; backward_rc | JSX or markup | Contributes &lt;&lt; backward_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 334 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 | if (!RpcOk(backward_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(backward_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 337 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 338 | const int32_t emergency_stop_rc = | Statement / continuation | Contributes const int32_t emergency_stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 340 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | &lt;&lt; "stop_after_backward_failure_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_after_backward_failure_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 346 | &lt;&lt; emergency_stop_rc | JSX or markup | Contributes &lt;&lt; emergency_stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 347 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | &lt;&lt; "[FAIL] Backward Move()" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 351 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | return 6; | Control transfer | Executes return 6; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 354 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 357 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 358 | kMoveDurationMs)); | Statement / continuation | Contributes kMoveDurationMs)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | const int32_t backward_stop_rc = | Statement / continuation | Contributes const int32_t backward_stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 362 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | &lt;&lt; "backward_stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backward_stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 368 | &lt;&lt; backward_stop_rc | JSX or markup | Contributes &lt;&lt; backward_stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 369 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | if (!RpcOk(backward_stop_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(backward_stop_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 372 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 | &lt;&lt; "[FAIL] Backward stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] Backward stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 375 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 376 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 377 | return 7; | Control transfer | Executes return 7; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 378 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 381 | std::chrono::milliseconds(1000)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 382 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 383 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 384 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | "after"); | Statement / continuation | Contributes "after"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 388 | * Return to standing/preparation mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 389 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 390 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | &lt;&lt; "Step 4: Return to kPrepare" | JSX or markup | Contributes &lt;&lt; "Step 4: Return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 392 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 393 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 394 | const int32_t prepare_rc = | Statement / continuation | Contributes const int32_t prepare_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 396 | booster::robot::RobotMode::kPrepare); | Statement / continuation | Contributes booster::robot::RobotMode::kPrepare); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 397 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 398 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 399 | &lt;&lt; "prepare_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "prepare_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 400 | &lt;&lt; prepare_rc | JSX or markup | Contributes &lt;&lt; prepare_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 401 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 | if (!RpcOk(prepare_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(prepare_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 404 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 406 | &lt;&lt; "[WARN] Could not return to kPrepare" | JSX or markup | Contributes &lt;&lt; "[WARN] Could not return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 407 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 | return 8; | Control transfer | Executes return 8; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 410 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 413 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 414 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 417 | &lt;&lt; "[PASS] walking mode accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] walking mode accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 418 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 419 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 420 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | &lt;&lt; "[PASS] forward Move() accepted" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 422 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 425 | &lt;&lt; "[PASS] forward stop accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] forward stop accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 426 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 427 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 428 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 429 | &lt;&lt; "[PASS] backward Move() accepted" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 430 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 431 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 432 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 433 | &lt;&lt; "[PASS] backward stop accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] backward stop accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 434 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 435 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 436 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 437 | &lt;&lt; "[PASS] returned to kPrepare" | JSX or markup | Contributes &lt;&lt; "[PASS] returned to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 438 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 439 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 440 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 441 | &lt;&lt; "[PASS] Section 13 real locomotion path" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 13 real locomotion path" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 442 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 443 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 444 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 445 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0ea72dd0e9d6a7"></a>

#### 10.1206 Booster_T2/tools/booster_real_low_state_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 500 lines.
- Role booster real low state probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <atomic>
    2  #include <chrono>
    3  #include <csignal>
    4  #include <cstdlib>
    5  #include <iomanip>
    6  #include <iostream>
    7  #include <mutex>
    8  #include <string>
    9  #include <thread>
   10  
   11  #include <booster/robot/channel/channel_factory.hpp>
   12  #include <booster/robot/channel/channel_subscriber.hpp>
   13  #include <booster/idl/b1/LowState.h>
   14  
   15  namespace {
   16  
   17  using booster::robot::ChannelFactory;
   18  using booster::robot::ChannelSubscriber;
   19  using booster_interface::msg::LowState;
   20  
   21  constexpr const char* kLowStateTopic =
   22      "rt/low_state";
   23  
   24  std::atomic<bool> g_running{true};
   25  
   26  std::atomic<uint64_t> g_count{0};
   27  
   28  std::mutex g_data_mutex;
   29  
   30  std::size_t g_serial_count = 0;
   31  std::size_t g_parallel_count = 0;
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
   48  double g_first_serial_dq = 0.0;
   49  double g_first_serial_ddq = 0.0;
   50  double g_first_serial_tau = 0.0;
   51  
   52  double g_first_parallel_dq = 0.0;
   53  double g_first_parallel_ddq = 0.0;
   54  double g_first_parallel_tau = 0.0;
   55  
   56  bool g_have_serial = false;
   57  bool g_have_parallel = false;
   58  bool g_have_message = false;
   59  
   60  void SignalHandler(int)
   61  {
   62      g_running = false;
   63  }
   64  
   65  void LowStateHandler(const void* msg)
   66  {
   67      if (msg == nullptr)
   68      {
   69          return;
   70      }
   71  
   72      const auto* state =
   73          static_cast<const LowState*>(msg);
   74  
   75      {
   76          std::lock_guard<std::mutex> lock(
   77              g_data_mutex);
   78  
   79          const auto& serial =
   80              state->motor_state_serial();
   81  
   82          const auto& parallel =
   83              state->motor_state_parallel();
   84  
   85          const auto& imu =
   86              state->imu_state();
   87  
   88          g_serial_count =
   89              serial.size();
   90  
   91          g_parallel_count =
   92              parallel.size();
   93  
   94          g_rpy[0] =
   95              imu.rpy()[0];
   96  
   97          g_rpy[1] =
   98              imu.rpy()[1];
   99  
  100          g_rpy[2] =
  101              imu.rpy()[2];
  102  
  103          g_gyro[0] =
  104              imu.gyro()[0];
  105  
  106          g_gyro[1] =
  107              imu.gyro()[1];
  108  
  109          g_gyro[2] =
  110              imu.gyro()[2];
  111  
  112          g_acc[0] =
  113              imu.acc()[0];
  114  
  115          g_acc[1] =
  116              imu.acc()[1];
  117  
  118          g_acc[2] =
  119              imu.acc()[2];
  120  
  121          g_have_serial =
  122              !serial.empty();
  123  
  124          if (g_have_serial)
  125          {
  126              g_first_serial_dq =
  127                  serial[0].dq();
  128  
  129              g_first_serial_ddq =
  130                  serial[0].ddq();
  131  
  132              g_first_serial_tau =
  133                  serial[0].tau_est();
  134          }
  135  
  136          g_have_parallel =
  137              !parallel.empty();
  138  
  139          if (g_have_parallel)
  140          {
  141              g_first_parallel_dq =
  142                  parallel[0].dq();
  143  
  144              g_first_parallel_ddq =
  145                  parallel[0].ddq();
  146  
  147              g_first_parallel_tau =
  148                  parallel[0].tau_est();
  149          }
  150  
  151          g_have_message = true;
  152      }
  153  
  154      ++g_count;
  155  }
  156  
  157  void PrintUsage(const char* executable)
  158  {
  159      std::cout
  160          << "Usage:\n"
  161          << "  "
  162          << executable
  163          << " <network_interface> [domain_id] [duration_seconds]\n\n"
  164  
  165          << "Example:\n"
  166          << "  "
  167          << executable
  168          << " eth0 0 10\n";
  169  }
  170  
  171  }  // namespace
  172  
  173  int main(int argc, char** argv)
  174  {
  175      if (argc < 2)
  176      {
  177          PrintUsage(argv[0]);
  178  
  179          return 1;
  180      }
  181  
  182      std::signal(
  183          SIGINT,
  184          SignalHandler);
  185  
  186      std::signal(
  187          SIGTERM,
  188          SignalHandler);
  189  
  190      const std::string network_interface =
  191          argv[1];
  192  
  193      int domain_id = 0;
  194  
  195      if (argc >= 3)
  196      {
  197          domain_id =
  198              std::atoi(argv[2]);
  199      }
  200  
  201      int duration_seconds = 10;
  202  
  203      if (argc >= 4)
  204      {
  205          duration_seconds =
  206              std::atoi(argv[3]);
  207      }
  208  
  209      if (network_interface.empty())
  210      {
  211          std::cerr
  212              << "[FAIL] empty network interface"
  213              << std::endl;
  214  
  215          return 1;
  216      }
  217  
  218      if (duration_seconds <= 0)
  219      {
  220          std::cerr
  221              << "[FAIL] duration must be > 0"
  222              << std::endl;
  223  
  224          return 1;
  225      }
  226  
  227      std::cout
  228          << "============================================================\n"
  229          << " BOOSTER T2 REAL LOWSTATE PROBE\n"
  230          << " READ ONLY\n"
  231          << "============================================================\n"
  232          << "topic="
  233          << kLowStateTopic
  234          << "\n"
  235          << "network_interface="
  236          << network_interface
  237          << "\n"
  238          << "domain_id="
  239          << domain_id
  240          << "\n"
  241          << "duration_seconds="
  242          << duration_seconds
  243          << "\n"
  244          << "publishers_created=0\n"
  245          << "LowCmd_sent=false\n"
  246          << "============================================================"
  247          << std::endl;
  248  
  249      /*
  250       * Initialize DDS transport.
  251       */
  252  
  253      ChannelFactory::Instance()->Init(
  254          domain_id,
  255          network_interface);
  256  
  257      /*
  258       * Read-only subscriber.
  259       */
  260  
  261      ChannelSubscriber<LowState> subscriber(
  262          kLowStateTopic,
  263          LowStateHandler);
  264  
  265      subscriber.InitChannel();
  266  
  267      std::this_thread::sleep_for(
  268          std::chrono::seconds(1));
  269  
  270      const auto matched_writers =
  271          subscriber.GetMatchedPublicationsCount();
  272  
  273      std::cout
  274          << "matched_writers="
  275          << matched_writers
  276          << std::endl;
  277  
  278      const auto start =
  279          std::chrono::steady_clock::now();
  280  
  281      std::cout
  282          << "Collecting LowState..."
  283          << std::endl;
  284  
  285      while (g_running)
  286      {
  287          const auto now =
  288              std::chrono::steady_clock::now();
  289  
  290          const auto elapsed =
  291              std::chrono::duration<double>(
  292                  now - start).count();
  293  
  294          if (
  295              elapsed >=
  296              static_cast<double>(
  297                  duration_seconds))
  298          {
  299              break;
  300          }
  301  
  302          std::this_thread::sleep_for(
  303              std::chrono::milliseconds(100));
  304      }
  305  
  306      const auto end =
  307          std::chrono::steady_clock::now();
  308  
  309      const double elapsed =
  310          std::chrono::duration<double>(
  311              end - start).count();
  312  
  313      const uint64_t count =
  314          g_count.load();
  315  
  316      const double rate =
  317          elapsed > 0.0
  318              ? static_cast<double>(
  319                    count) /
  320                    elapsed
  321              : 0.0;
  322  
  323      std::cout
  324          << std::fixed
  325          << std::setprecision(4);
  326  
  327      std::cout
  328          << "============================================================"
  329          << std::endl;
  330  
  331      std::cout
  332          << " LOWSTATE RESULT"
  333          << std::endl;
  334  
  335      std::cout
  336          << "============================================================"
  337          << std::endl;
  338  
  339      std::cout
  340          << "interrupted="
  341          << (!g_running)
  342          << std::endl;
  343  
  344      std::cout
  345          << "elapsed_seconds="
  346          << elapsed
  347          << std::endl;
  348  
  349      std::cout
  350          << "message_count="
  351          << count
  352          << std::endl;
  353  
  354      std::cout
  355          << "rate_hz="
  356          << rate
  357          << std::endl;
  358  
  359      std::cout
  360          << "message_received="
  361          << g_have_message
  362          << std::endl;
  363  
  364      {
  365          std::lock_guard<std::mutex> lock(
  366              g_data_mutex);
  367  
  368          if (g_have_message)
  369          {
  370              std::cout
  371                  << "serial_motor_count="
  372                  << g_serial_count
  373                  << std::endl;
  374  
  375              std::cout
  376                  << "parallel_motor_count="
  377                  << g_parallel_count
  378                  << std::endl;
  379  
  380              std::cout
  381                  << "imu.rpy="
  382                  << g_rpy[0]
  383                  << ","
  384                  << g_rpy[1]
  385                  << ","
  386                  << g_rpy[2]
  387                  << std::endl;
  388  
  389              std::cout
  390                  << "imu.gyro="
  391                  << g_gyro[0]
  392                  << ","
  393                  << g_gyro[1]
  394                  << ","
  395                  << g_gyro[2]
  396                  << std::endl;
  397  
  398              std::cout
  399                  << "imu.acc="
  400                  << g_acc[0]
  401                  << ","
  402                  << g_acc[1]
  403                  << ","
  404                  << g_acc[2]
  405                  << std::endl;
  406  
  407              if (g_have_serial)
  408              {
  409                  std::cout
  410                      << "serial[0].dq="
  411                      << g_first_serial_dq
  412                      << std::endl;
  413  
  414                  std::cout
  415                      << "serial[0].ddq="
  416                      << g_first_serial_ddq
  417                      << std::endl;
  418  
  419                  std::cout
  420                      << "serial[0].tau_est="
  421                      << g_first_serial_tau
  422                      << std::endl;
  423              }
  424  
  425              if (g_have_parallel)
  426              {
  427                  std::cout
  428                      << "parallel[0].dq="
  429                      << g_first_parallel_dq
  430                      << std::endl;
  431  
  432                  std::cout
  433                      << "parallel[0].ddq="
  434                      << g_first_parallel_ddq
  435                      << std::endl;
  436  
  437                  std::cout
  438                      << "parallel[0].tau_est="
  439                      << g_first_parallel_tau
  440                      << std::endl;
  441              }
  442          }
  443      }
  444  
  445      std::cout
  446          << "publishers_created=0"
  447          << std::endl;
  448  
  449      std::cout
  450          << "LowCmd_sent=false"
  451          << std::endl;
  452  
  453      subscriber.CloseChannel();
  454  
  455      if (
  456          matched_writers == 0 &&
  457          count == 0)
  458      {
  459          std::cerr
  460              << "[FAIL] No Booster LowState writer/message detected"
  461              << std::endl;
  462  
  463          return 2;
  464      }
  465  
  466      if (count == 0)
  467      {
  468          std::cerr
  469              << "[FAIL] Writer matched but no LowState message received"
  470              << std::endl;
  471  
  472          return 3;
  473      }
  474  
  475      std::cout
  476          << "[PASS] rt/low_state writer detected"
  477          << std::endl;
  478  
  479      std::cout
  480          << "[PASS] LowState messages received"
  481          << std::endl;
  482  
  483      std::cout
  484          << "[PASS] LowState rate measured"
  485          << std::endl;
  486  
  487      std::cout
  488          << "[PASS] IMU fields readable"
  489          << std::endl;
  490  
  491      std::cout
  492          << "[PASS] Motor-state fields readable"
  493          << std::endl;
  494  
  495      std::cout
  496          << "[PASS] Section 08 real LowState probe"
  497          << std::endl;
  498  
  499      return 0;
  500  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;atomic&gt; | Preprocessor directive | Applies #include &lt;atomic&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;csignal&gt; | Preprocessor directive | Applies #include &lt;csignal&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cstdlib&gt; | Preprocessor directive | Applies #include &lt;cstdlib&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 | #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 | #include &lt;booster/idl/b1/LowState.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/LowState.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | using booster::robot::ChannelFactory; | Type, namespace or function declaration | Introduces using booster::robot::ChannelFactory;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 18 | using booster::robot::ChannelSubscriber; | Type, namespace or function declaration | Introduces using booster::robot::ChannelSubscriber;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | using booster_interface::msg::LowState; | Type, namespace or function declaration | Introduces using booster_interface::msg::LowState;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | constexpr const char* kLowStateTopic = | Statement / continuation | Contributes constexpr const char* kLowStateTopic = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | "rt/low_state"; | Statement / continuation | Contributes "rt/low_state"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | std::atomic&lt;bool&gt; g_running{true}; | Statement / continuation | Contributes std::atomic&lt;bool&gt; g_running{true}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::atomic&lt;uint64_t&gt; g_count{0}; | Statement / continuation | Contributes std::atomic&lt;uint64_t&gt; g_count{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | std::mutex g_data_mutex; | Statement / continuation | Contributes std::mutex g_data_mutex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | std::size_t g_serial_count = 0; | Assignment / declaration | Sets or initializes state with std::size_t g_serial_count = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | std::size_t g_parallel_count = 0; | Assignment / declaration | Sets or initializes state with std::size_t g_parallel_count = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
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
| 48 | double g_first_serial_dq = 0.0; | Assignment / declaration | Sets or initializes state with double g_first_serial_dq = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | double g_first_serial_ddq = 0.0; | Assignment / declaration | Sets or initializes state with double g_first_serial_ddq = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | double g_first_serial_tau = 0.0; | Assignment / declaration | Sets or initializes state with double g_first_serial_tau = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | double g_first_parallel_dq = 0.0; | Assignment / declaration | Sets or initializes state with double g_first_parallel_dq = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | double g_first_parallel_ddq = 0.0; | Assignment / declaration | Sets or initializes state with double g_first_parallel_ddq = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | double g_first_parallel_tau = 0.0; | Assignment / declaration | Sets or initializes state with double g_first_parallel_tau = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | bool g_have_serial = false; | Assignment / declaration | Sets or initializes state with bool g_have_serial = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | bool g_have_parallel = false; | Assignment / declaration | Sets or initializes state with bool g_have_parallel = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | bool g_have_message = false; | Assignment / declaration | Sets or initializes state with bool g_have_message = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | void SignalHandler(int) | Call, signature or argument list | Uses SignalHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SignalHandler |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | g_running = false; | Assignment / declaration | Sets or initializes state with g_running = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | void LowStateHandler(const void* msg) | Call, signature or argument list | Uses LowStateHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowStateHandler |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | if (msg == nullptr) | Branch, loop or handler | Controls the following block with if (msg == nullptr). | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | const auto* state = | Statement / continuation | Contributes const auto* state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | static_cast&lt;const LowState*&gt;(msg); | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 77 | g_data_mutex); | Statement / continuation | Contributes g_data_mutex); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | const auto& serial = | Statement / continuation | Contributes const auto& serial = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | state-&gt;motor_state_serial(); | Call, signature or argument list | Uses &gt;motor_state_serial in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;motor_state_serial |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | const auto& parallel = | Statement / continuation | Contributes const auto& parallel = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | state-&gt;motor_state_parallel(); | Call, signature or argument list | Uses &gt;motor_state_parallel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;motor_state_parallel |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | const auto& imu = | Statement / continuation | Contributes const auto& imu = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | state-&gt;imu_state(); | Call, signature or argument list | Uses &gt;imu_state in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;imu_state |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | g_serial_count = | Statement / continuation | Contributes g_serial_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | serial.size(); | Call, signature or argument list | Uses serial.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | serial.size |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | g_parallel_count = | Statement / continuation | Contributes g_parallel_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | parallel.size(); | Call, signature or argument list | Uses parallel.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | parallel.size |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | g_rpy[0] = | Statement / continuation | Contributes g_rpy[0] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | imu.rpy()[0]; | Call, signature or argument list | Uses imu.rpy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.rpy |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | g_rpy[1] = | Statement / continuation | Contributes g_rpy[1] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | imu.rpy()[1]; | Call, signature or argument list | Uses imu.rpy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.rpy |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | g_rpy[2] = | Statement / continuation | Contributes g_rpy[2] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | imu.rpy()[2]; | Call, signature or argument list | Uses imu.rpy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.rpy |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | g_gyro[0] = | Statement / continuation | Contributes g_gyro[0] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | imu.gyro()[0]; | Call, signature or argument list | Uses imu.gyro in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.gyro |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | g_gyro[1] = | Statement / continuation | Contributes g_gyro[1] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | imu.gyro()[1]; | Call, signature or argument list | Uses imu.gyro in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.gyro |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | g_gyro[2] = | Statement / continuation | Contributes g_gyro[2] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | imu.gyro()[2]; | Call, signature or argument list | Uses imu.gyro in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.gyro |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | g_acc[0] = | Statement / continuation | Contributes g_acc[0] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | imu.acc()[0]; | Call, signature or argument list | Uses imu.acc in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.acc |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | g_acc[1] = | Statement / continuation | Contributes g_acc[1] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | imu.acc()[1]; | Call, signature or argument list | Uses imu.acc in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.acc |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | g_acc[2] = | Statement / continuation | Contributes g_acc[2] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | imu.acc()[2]; | Call, signature or argument list | Uses imu.acc in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.acc |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | g_have_serial = | Statement / continuation | Contributes g_have_serial = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | !serial.empty(); | Call, signature or argument list | Uses serial.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | serial.empty |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | if (g_have_serial) | Branch, loop or handler | Controls the following block with if (g_have_serial). | Can change which calls and state updates execute. | Enclosing implementation |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | g_first_serial_dq = | Statement / continuation | Contributes g_first_serial_dq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | serial[0].dq(); | Call, signature or argument list | Uses .dq in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .dq |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | g_first_serial_ddq = | Statement / continuation | Contributes g_first_serial_ddq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | serial[0].ddq(); | Call, signature or argument list | Uses .ddq in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .ddq |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | g_first_serial_tau = | Statement / continuation | Contributes g_first_serial_tau = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | serial[0].tau_est(); | Call, signature or argument list | Uses .tau_est in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .tau_est |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | g_have_parallel = | Statement / continuation | Contributes g_have_parallel = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | !parallel.empty(); | Call, signature or argument list | Uses parallel.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | parallel.empty |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | if (g_have_parallel) | Branch, loop or handler | Controls the following block with if (g_have_parallel). | Can change which calls and state updates execute. | Enclosing implementation |
| 140 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | g_first_parallel_dq = | Statement / continuation | Contributes g_first_parallel_dq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | parallel[0].dq(); | Call, signature or argument list | Uses .dq in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .dq |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | g_first_parallel_ddq = | Statement / continuation | Contributes g_first_parallel_ddq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | parallel[0].ddq(); | Call, signature or argument list | Uses .ddq in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .ddq |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | g_first_parallel_tau = | Statement / continuation | Contributes g_first_parallel_tau = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | parallel[0].tau_est(); | Call, signature or argument list | Uses .tau_est in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .tau_est |
| 149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | g_have_message = true; | Assignment / declaration | Sets or initializes state with g_have_message = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | ++g_count; | Statement / continuation | Contributes ++g_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | void PrintUsage(const char* executable) | Call, signature or argument list | Uses PrintUsage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintUsage |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 | &lt;&lt; executable | JSX or markup | Contributes &lt;&lt; executable to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 163 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [duration_seconds]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [duration_seconds]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | &lt;&lt; "Example:\\n" | JSX or markup | Contributes &lt;&lt; "Example:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | &lt;&lt; executable | JSX or markup | Contributes &lt;&lt; executable to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 | &lt;&lt; " eth0 0 10\\n"; | JSX or markup | Contributes &lt;&lt; " eth0 0 10\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 174 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 176 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | PrintUsage(argv[0]); | Call, signature or argument list | Uses PrintUsage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintUsage |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 180 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | std::signal( | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 183 | SIGINT, | Statement / continuation | Contributes SIGINT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | SignalHandler); | Statement / continuation | Contributes SignalHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | std::signal( | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 187 | SIGTERM, | Statement / continuation | Contributes SIGTERM, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | SignalHandler); | Statement / continuation | Contributes SignalHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | const std::string network_interface = | Statement / continuation | Contributes const std::string network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | if (argc &gt;= 3) | Branch, loop or handler | Controls the following block with if (argc &gt;= 3). | Can change which calls and state updates execute. | Enclosing implementation |
| 196 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | domain_id = | Statement / continuation | Contributes domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | std::atoi(argv[2]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 199 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | int duration_seconds = 10; | Assignment / declaration | Sets or initializes state with int duration_seconds = 10;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | if (argc &gt;= 4) | Branch, loop or handler | Controls the following block with if (argc &gt;= 4). | Can change which calls and state updates execute. | Enclosing implementation |
| 204 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | duration_seconds = | Statement / continuation | Contributes duration_seconds = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | std::atoi(argv[3]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 207 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | if (network_interface.empty()) | Branch, loop or handler | Controls the following block with if (network_interface.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 210 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | &lt;&lt; "[FAIL] empty network interface" | JSX or markup | Contributes &lt;&lt; "[FAIL] empty network interface" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | if (duration_seconds &lt;= 0) | Branch, loop or handler | Controls the following block with if (duration_seconds &lt;= 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 219 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | &lt;&lt; "[FAIL] duration must be &gt; 0" | JSX or markup | Contributes &lt;&lt; "[FAIL] duration must be &gt; 0" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 225 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 | &lt;&lt; " BOOSTER T2 REAL LOWSTATE PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL LOWSTATE PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 | &lt;&lt; " READ ONLY\\n" | JSX or markup | Contributes &lt;&lt; " READ ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | &lt;&lt; "topic=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "topic=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 233 | &lt;&lt; kLowStateTopic | JSX or markup | Contributes &lt;&lt; kLowStateTopic to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 | &lt;&lt; "network_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "network_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 236 | &lt;&lt; network_interface | JSX or markup | Contributes &lt;&lt; network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 238 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 239 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 240 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 | &lt;&lt; "duration_seconds=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_seconds=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 242 | &lt;&lt; duration_seconds | JSX or markup | Contributes &lt;&lt; duration_seconds to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 243 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 | &lt;&lt; "publishers_created=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 245 | &lt;&lt; "LowCmd_sent=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LowCmd_sent=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 246 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 247 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | * Initialize DDS transport. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChannelFactory::Instance |
| 254 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | network_interface); | Statement / continuation | Contributes network_interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 258 | * Read-only subscriber. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 259 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | ChannelSubscriber&lt;LowState&gt; subscriber( | Call, signature or argument list | Uses subscriber in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber |
| 262 | kLowStateTopic, | Statement / continuation | Contributes kLowStateTopic, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | LowStateHandler); | Statement / continuation | Contributes LowStateHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | subscriber.InitChannel(); | Call, signature or argument list | Uses subscriber.InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.InitChannel |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 268 | std::chrono::seconds(1)); | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | const auto matched_writers = | Statement / continuation | Contributes const auto matched_writers = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | subscriber.GetMatchedPublicationsCount(); | Call, signature or argument list | Uses subscriber.GetMatchedPublicationsCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.GetMatchedPublicationsCount |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | &lt;&lt; "matched_writers=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "matched_writers=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 275 | &lt;&lt; matched_writers | JSX or markup | Contributes &lt;&lt; matched_writers to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 276 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | const auto start = | Statement / continuation | Contributes const auto start = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | &lt;&lt; "Collecting LowState..." | JSX or markup | Contributes &lt;&lt; "Collecting LowState..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 283 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | while (g_running) | Branch, loop or handler | Controls the following block with while (g_running). | Can change which calls and state updates execute. | Enclosing implementation |
| 286 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | const auto now = | Statement / continuation | Contributes const auto now = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | const auto elapsed = | Statement / continuation | Contributes const auto elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 292 | now - start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 295 | elapsed &gt;= | Statement / continuation | Contributes elapsed &gt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | static_cast&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 297 | duration_seconds)) | Statement / continuation | Contributes duration_seconds)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 300 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 303 | std::chrono::milliseconds(100)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 304 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | const auto end = | Statement / continuation | Contributes const auto end = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | const double elapsed = | Statement / continuation | Contributes const double elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 311 | end - start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | const uint64_t count = | Statement / continuation | Contributes const uint64_t count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | g_count.load(); | Call, signature or argument list | Uses g_count.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_count.load |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | const double rate = | Statement / continuation | Contributes const double rate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | elapsed &gt; 0.0 | Statement / continuation | Contributes elapsed &gt; 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | ? static_cast&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 319 | count) / | Statement / continuation | Contributes count) / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | elapsed | Statement / continuation | Contributes elapsed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | : 0.0; | Statement / continuation | Contributes : 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 325 | &lt;&lt; std::setprecision(4); | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 329 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | &lt;&lt; " LOWSTATE RESULT" | JSX or markup | Contributes &lt;&lt; " LOWSTATE RESULT" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 333 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 337 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 339 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | &lt;&lt; "interrupted=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interrupted=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 341 | &lt;&lt; (!g_running) | JSX or markup | Contributes &lt;&lt; (!g_running) to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 342 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | &lt;&lt; "elapsed_seconds=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "elapsed_seconds=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 346 | &lt;&lt; elapsed | JSX or markup | Contributes &lt;&lt; elapsed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 347 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | &lt;&lt; "message_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 351 | &lt;&lt; count | JSX or markup | Contributes &lt;&lt; count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 352 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | &lt;&lt; "rate_hz=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rate_hz=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 356 | &lt;&lt; rate | JSX or markup | Contributes &lt;&lt; rate to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 357 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 358 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 359 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | &lt;&lt; "message_received=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message_received=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 361 | &lt;&lt; g_have_message | JSX or markup | Contributes &lt;&lt; g_have_message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 362 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 364 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 366 | g_data_mutex); | Statement / continuation | Contributes g_data_mutex); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | if (g_have_message) | Branch, loop or handler | Controls the following block with if (g_have_message). | Can change which calls and state updates execute. | Enclosing implementation |
| 369 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | &lt;&lt; "serial_motor_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial_motor_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 372 | &lt;&lt; g_serial_count | JSX or markup | Contributes &lt;&lt; g_serial_count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 373 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | &lt;&lt; "parallel_motor_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "parallel_motor_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 377 | &lt;&lt; g_parallel_count | JSX or markup | Contributes &lt;&lt; g_parallel_count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 378 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | &lt;&lt; "imu.rpy=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "imu.rpy=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 382 | &lt;&lt; g_rpy[0] | JSX or markup | Contributes &lt;&lt; g_rpy[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 383 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 384 | &lt;&lt; g_rpy[1] | JSX or markup | Contributes &lt;&lt; g_rpy[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 385 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 386 | &lt;&lt; g_rpy[2] | JSX or markup | Contributes &lt;&lt; g_rpy[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 387 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | &lt;&lt; "imu.gyro=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "imu.gyro=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 391 | &lt;&lt; g_gyro[0] | JSX or markup | Contributes &lt;&lt; g_gyro[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 392 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 393 | &lt;&lt; g_gyro[1] | JSX or markup | Contributes &lt;&lt; g_gyro[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 394 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 395 | &lt;&lt; g_gyro[2] | JSX or markup | Contributes &lt;&lt; g_gyro[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 396 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 397 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 398 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 399 | &lt;&lt; "imu.acc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "imu.acc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 400 | &lt;&lt; g_acc[0] | JSX or markup | Contributes &lt;&lt; g_acc[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 401 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 402 | &lt;&lt; g_acc[1] | JSX or markup | Contributes &lt;&lt; g_acc[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 403 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 404 | &lt;&lt; g_acc[2] | JSX or markup | Contributes &lt;&lt; g_acc[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 405 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 | if (g_have_serial) | Branch, loop or handler | Controls the following block with if (g_have_serial). | Can change which calls and state updates execute. | Enclosing implementation |
| 408 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 409 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | &lt;&lt; "serial[0].dq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial[0].dq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 411 | &lt;&lt; g_first_serial_dq | JSX or markup | Contributes &lt;&lt; g_first_serial_dq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 412 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 415 | &lt;&lt; "serial[0].ddq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial[0].ddq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 416 | &lt;&lt; g_first_serial_ddq | JSX or markup | Contributes &lt;&lt; g_first_serial_ddq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 417 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | &lt;&lt; "serial[0].tau_est=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial[0].tau_est=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 421 | &lt;&lt; g_first_serial_tau | JSX or markup | Contributes &lt;&lt; g_first_serial_tau to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 422 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 423 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | if (g_have_parallel) | Branch, loop or handler | Controls the following block with if (g_have_parallel). | Can change which calls and state updates execute. | Enclosing implementation |
| 426 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 427 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 428 | &lt;&lt; "parallel[0].dq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "parallel[0].dq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 429 | &lt;&lt; g_first_parallel_dq | JSX or markup | Contributes &lt;&lt; g_first_parallel_dq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 430 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 431 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 432 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 433 | &lt;&lt; "parallel[0].ddq=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "parallel[0].ddq=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 434 | &lt;&lt; g_first_parallel_ddq | JSX or markup | Contributes &lt;&lt; g_first_parallel_ddq to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 435 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | &lt;&lt; "parallel[0].tau_est=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "parallel[0].tau_est=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 439 | &lt;&lt; g_first_parallel_tau | JSX or markup | Contributes &lt;&lt; g_first_parallel_tau to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 440 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 441 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 443 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 444 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 445 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | &lt;&lt; "publishers_created=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 447 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 448 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 449 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 | &lt;&lt; "LowCmd_sent=false" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LowCmd_sent=false". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 451 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 452 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 453 | subscriber.CloseChannel(); | Call, signature or argument list | Uses subscriber.CloseChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.CloseChannel |
| 454 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 455 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 456 | matched_writers == 0 && | Statement / continuation | Contributes matched_writers == 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 457 | count == 0) | Statement / continuation | Contributes count == 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 458 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 459 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 | &lt;&lt; "[FAIL] No Booster LowState writer/message detected" | JSX or markup | Contributes &lt;&lt; "[FAIL] No Booster LowState writer/message detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 461 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 462 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 463 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 464 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 465 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 466 | if (count == 0) | Branch, loop or handler | Controls the following block with if (count == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 467 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 468 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 469 | &lt;&lt; "[FAIL] Writer matched but no LowState message received" | JSX or markup | Contributes &lt;&lt; "[FAIL] Writer matched but no LowState message received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 470 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 471 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 472 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 473 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 474 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 475 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 476 | &lt;&lt; "[PASS] rt/low_state writer detected" | JSX or markup | Contributes &lt;&lt; "[PASS] rt/low_state writer detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 477 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 478 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 479 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 480 | &lt;&lt; "[PASS] LowState messages received" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState messages received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 481 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 482 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 483 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 484 | &lt;&lt; "[PASS] LowState rate measured" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState rate measured" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 485 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 486 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 487 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 488 | &lt;&lt; "[PASS] IMU fields readable" | JSX or markup | Contributes &lt;&lt; "[PASS] IMU fields readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 489 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 490 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 491 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 492 | &lt;&lt; "[PASS] Motor-state fields readable" | JSX or markup | Contributes &lt;&lt; "[PASS] Motor-state fields readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 493 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 494 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 495 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 496 | &lt;&lt; "[PASS] Section 08 real LowState probe" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 08 real LowState probe" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 497 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 498 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 499 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 500 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-11403ab86469f2"></a>

#### 10.1207 Booster_T2/tools/booster_real_mode_status_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 242 lines.
- Role booster real mode status probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cstdlib>
    2  #include <iostream>
    3  #include <string>
    4  
    5  #include <booster/robot/channel/channel_factory.hpp>
    6  #include <booster/robot/b1/b1_loco_client.hpp>
    7  
    8  int main(int argc, char** argv)
    9  {
   10      if (argc < 2)
   11      {
   12          std::cerr
   13              << "Usage: "
   14              << argv[0]
   15              << " <network_interface> [domain_id] [robot_name]"
   16              << std::endl;
   17  
   18          return 1;
   19      }
   20  
   21      const std::string network_interface =
   22          argv[1];
   23  
   24      int domain_id = 0;
   25  
   26      if (argc >= 3)
   27      {
   28          domain_id =
   29              std::atoi(argv[2]);
   30      }
   31  
   32      std::string robot_name;
   33  
   34      if (argc >= 4)
   35      {
   36          robot_name =
   37              argv[3];
   38      }
   39  
   40      std::cout
   41          << "============================================================\n"
   42          << " BOOSTER T2 REAL MODE / STATUS PROBE\n"
   43          << " READ ONLY\n"
   44          << "============================================================\n"
   45          << "network_interface="
   46          << network_interface
   47          << "\n"
   48          << "domain_id="
   49          << domain_id
   50          << "\n"
   51          << "commands_sent=0\n"
   52          << "ChangeMode_called=false\n"
   53          << "============================================================"
   54          << std::endl;
   55  
   56      /*
   57       * Transport must be initialized before B1LocoClient::Init().
   58       */
   59  
   60      booster::robot::ChannelFactory::Instance()->Init(
   61          domain_id,
   62          network_interface);
   63  
   64      booster::robot::b1::B1LocoClient client;
   65  
   66      if (robot_name.empty())
   67      {
   68          client.Init();
   69      }
   70      else
   71      {
   72          client.Init(robot_name);
   73      }
   74  
   75      /*
   76       * Wait for the RPC service.
   77       *
   78       * This is still read-only.
   79       */
   80  
   81      const bool service_ready =
   82          client.WaitForService(
   83              5000,
   84              true);
   85  
   86      std::cout
   87          << "service_ready="
   88          << service_ready
   89          << std::endl;
   90  
   91      if (!service_ready)
   92      {
   93          std::cerr
   94              << "[FAIL] locomotion service unavailable"
   95              << std::endl;
   96  
   97          return 2;
   98      }
   99  
  100      /*
  101       * --------------------------------------------------------
  102       * GET MODE
  103       * --------------------------------------------------------
  104       */
  105  
  106      booster::robot::b1::GetModeResponse mode_response;
  107  
  108      const int32_t mode_ret =
  109          client.GetMode(
  110              mode_response);
  111  
  112      std::cout
  113          << "get_mode.ret="
  114          << mode_ret
  115          << std::endl;
  116  
  117      if (mode_ret == 0)
  118      {
  119          std::cout
  120              << "current_mode="
  121              << static_cast<int>(
  122                  mode_response.mode_)
  123              << std::endl;
  124      }
  125  
  126      /*
  127       * --------------------------------------------------------
  128       * GET STATUS
  129       * --------------------------------------------------------
  130       */
  131  
  132      booster::robot::b1::GetStatusResponse status_response;
  133  
  134      const int32_t status_ret =
  135          client.GetStatus(
  136              status_response);
  137  
  138      std::cout
  139          << "get_status.ret="
  140          << status_ret
  141          << std::endl;
  142  
  143      if (status_ret == 0)
  144      {
  145          std::cout
  146              << "status.current_mode="
  147              << static_cast<int>(
  148                  status_response.current_mode_)
  149              << std::endl;
  150  
  151          std::cout
  152              << "status.current_body_control="
  153              << static_cast<int>(
  154                  status_response.current_body_control_)
  155              << std::endl;
  156  
  157          std::cout
  158              << "status.action_count="
  159              << status_response.current_actions_.size()
  160              << std::endl;
  161  
  162          for (
  163              std::size_t i = 0;
  164              i <
  165              status_response.current_actions_.size();
  166              ++i)
  167          {
  168              std::cout
  169                  << "status.action["
  170                  << i
  171                  << "]="
  172                  << static_cast<int>(
  173                      status_response.current_actions_[i])
  174                  << std::endl;
  175          }
  176      }
  177  
  178      /*
  179       * Strong consistency check:
  180       *
  181       * GetMode() and GetStatus().current_mode should agree
  182       * when both RPC calls succeed close together.
  183       */
  184  
  185      if (
  186          mode_ret == 0 &&
  187          status_ret == 0)
  188      {
  189          const int mode_a =
  190              static_cast<int>(
  191                  mode_response.mode_);
  192  
  193          const int mode_b =
  194              static_cast<int>(
  195                  status_response.current_mode_);
  196  
  197          std::cout
  198              << "mode_consistent="
  199              << (mode_a == mode_b)
  200              << std::endl;
  201  
  202          if (mode_a != mode_b)
  203          {
  204              std::cerr
  205                  << "[WARN] GetMode and GetStatus returned different modes"
  206                  << std::endl;
  207          }
  208      }
  209  
  210      std::cout
  211          << "commands_sent=0"
  212          << std::endl;
  213  
  214      std::cout
  215          << "ChangeMode_called=false"
  216          << std::endl;
  217  
  218      if (
  219          mode_ret != 0 ||
  220          status_ret != 0)
  221      {
  222          std::cerr
  223              << "[FAIL] mode/status RPC query"
  224              << std::endl;
  225  
  226          return 3;
  227      }
  228  
  229      std::cout
  230          << "[PASS] GetMode"
  231          << std::endl;
  232  
  233      std::cout
  234          << "[PASS] GetStatus"
  235          << std::endl;
  236  
  237      std::cout
  238          << "[PASS] Section 07 real mode/status probe"
  239          << std::endl;
  240  
  241      return 0;
  242  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cstdlib&gt; | Preprocessor directive | Applies #include &lt;cstdlib&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 14 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [robot_name]" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [robot_name]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const std::string network_interface = | Statement / continuation | Contributes const std::string network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | if (argc &gt;= 3) | Branch, loop or handler | Controls the following block with if (argc &gt;= 3). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | domain_id = | Statement / continuation | Contributes domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | std::atoi(argv[2]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | std::string robot_name; | Statement / continuation | Contributes std::string robot_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | if (argc &gt;= 4) | Branch, loop or handler | Controls the following block with if (argc &gt;= 4). | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | robot_name = | Statement / continuation | Contributes robot_name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | argv[3]; | Statement / continuation | Contributes argv[3]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; " BOOSTER T2 REAL MODE / STATUS PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL MODE / STATUS PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; " READ ONLY\\n" | JSX or markup | Contributes &lt;&lt; " READ ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; "network_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "network_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; network_interface | JSX or markup | Contributes &lt;&lt; network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; "commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | &lt;&lt; "ChangeMode_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ChangeMode_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * Transport must be initialized before B1LocoClient::Init(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 61 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | network_interface); | Statement / continuation | Contributes network_interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | if (robot_name.empty()) | Branch, loop or handler | Controls the following block with if (robot_name.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 71 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | client.Init(robot_name); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | * Wait for the RPC service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | * This is still read-only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | const bool service_ready = | Statement / continuation | Contributes const bool service_ready = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | client.WaitForService( | Call, signature or argument list | Uses client.WaitForService in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.WaitForService |
| 83 | 5000, | Statement / continuation | Contributes 5000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | true); | Statement / continuation | Contributes true); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | &lt;&lt; "service_ready=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "service_ready=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | &lt;&lt; service_ready | JSX or markup | Contributes &lt;&lt; service_ready to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | if (!service_ready) | Branch, loop or handler | Controls the following block with if (!service_ready). | Can change which calls and state updates execute. | Enclosing implementation |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | &lt;&lt; "[FAIL] locomotion service unavailable" | JSX or markup | Contributes &lt;&lt; "[FAIL] locomotion service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | * GET MODE | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | booster::robot::b1::GetModeResponse mode_response; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode_response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | const int32_t mode_ret = | Statement / continuation | Contributes const int32_t mode_ret = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | client.GetMode( | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 110 | mode_response); | Statement / continuation | Contributes mode_response); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | &lt;&lt; "get_mode.ret=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "get_mode.ret=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 114 | &lt;&lt; mode_ret | JSX or markup | Contributes &lt;&lt; mode_ret to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | if (mode_ret == 0) | Branch, loop or handler | Controls the following block with if (mode_ret == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | &lt;&lt; "current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 122 | mode_response.mode_) | Statement / continuation | Contributes mode_response.mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 128 | * GET STATUS | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 129 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | booster::robot::b1::GetStatusResponse status_response; | Statement / continuation | Contributes booster::robot::b1::GetStatusResponse status_response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | const int32_t status_ret = | Statement / continuation | Contributes const int32_t status_ret = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | client.GetStatus( | Call, signature or argument list | Uses client.GetStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetStatus |
| 136 | status_response); | Statement / continuation | Contributes status_response); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | &lt;&lt; "get_status.ret=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "get_status.ret=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 140 | &lt;&lt; status_ret | JSX or markup | Contributes &lt;&lt; status_ret to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | if (status_ret == 0) | Branch, loop or handler | Controls the following block with if (status_ret == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 144 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | &lt;&lt; "status.current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status.current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 148 | status_response.current_mode_) | Statement / continuation | Contributes status_response.current_mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | &lt;&lt; "status.current_body_control=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status.current_body_control=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 153 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 154 | status_response.current_body_control_) | Statement / continuation | Contributes status_response.current_body_control_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | &lt;&lt; "status.action_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status.action_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 159 | &lt;&lt; status_response.current_actions_.size() | Call, signature or argument list | Uses status_response.current_actions_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status_response.current_actions_.size |
| 160 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 163 | std::size_t i = 0; | Assignment / declaration | Sets or initializes state with std::size_t i = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | i &lt; | Statement / continuation | Contributes i &lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | status_response.current_actions_.size(); | Call, signature or argument list | Uses status_response.current_actions_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status_response.current_actions_.size |
| 166 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | &lt;&lt; "status.action[" | JSX or markup | Contributes &lt;&lt; "status.action[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; i | JSX or markup | Contributes &lt;&lt; i to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 | &lt;&lt; "]=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "]=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 172 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 173 | status_response.current_actions_[i]) | Statement / continuation | Contributes status_response.current_actions_[i]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | * Strong consistency check: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | * GetMode() and GetStatus().current_mode should agree | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | * when both RPC calls succeed close together. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 186 | mode_ret == 0 && | Statement / continuation | Contributes mode_ret == 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | status_ret == 0) | Statement / continuation | Contributes status_ret == 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | const int mode_a = | Statement / continuation | Contributes const int mode_a = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 191 | mode_response.mode_); | Statement / continuation | Contributes mode_response.mode_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | const int mode_b = | Statement / continuation | Contributes const int mode_b = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 195 | status_response.current_mode_); | Statement / continuation | Contributes status_response.current_mode_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | &lt;&lt; "mode_consistent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mode_consistent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 199 | &lt;&lt; (mode_a == mode_b) | JSX or markup | Contributes &lt;&lt; (mode_a == mode_b) to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | if (mode_a != mode_b) | Branch, loop or handler | Controls the following block with if (mode_a != mode_b). | Can change which calls and state updates execute. | Enclosing implementation |
| 203 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | &lt;&lt; "[WARN] GetMode and GetStatus returned different modes" | JSX or markup | Contributes &lt;&lt; "[WARN] GetMode and GetStatus returned different modes" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | &lt;&lt; "commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | &lt;&lt; "ChangeMode_called=false" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ChangeMode_called=false". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 216 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 219 | mode_ret != 0 \|\| | Statement / continuation | Contributes mode_ret != 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | status_ret != 0) | Statement / continuation | Contributes status_ret != 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | &lt;&lt; "[FAIL] mode/status RPC query" | JSX or markup | Contributes &lt;&lt; "[FAIL] mode/status RPC query" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 227 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | &lt;&lt; "[PASS] GetMode" | JSX or markup | Contributes &lt;&lt; "[PASS] GetMode" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | &lt;&lt; "[PASS] GetStatus" | JSX or markup | Contributes &lt;&lt; "[PASS] GetStatus" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | &lt;&lt; "[PASS] Section 07 real mode/status probe" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 07 real mode/status probe" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 239 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 242 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-5a07808d9a6c55"></a>

#### 10.1208 Booster_T2/tools/booster_real_odometry_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 444 lines.
- Role booster real odometry probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
   14  #include <booster/idl/b1/Odometer.h>
   15  #include <booster/robot/b1/b1_api_const.hpp>
   16  
   17  namespace {
   18  
   19  using booster::robot::ChannelFactory;
   20  using booster::robot::ChannelSubscriber;
   21  using booster_interface::msg::Odometer;
   22  
   23  std::atomic<bool> g_running{true};
   24  
   25  std::atomic<uint64_t> g_count{0};
   26  
   27  std::mutex g_mutex;
   28  
   29  bool g_have_sample = false;
   30  
   31  double g_x = 0.0;
   32  double g_y = 0.0;
   33  double g_theta = 0.0;
   34  
   35  bool g_have_previous = false;
   36  
   37  double g_previous_x = 0.0;
   38  double g_previous_y = 0.0;
   39  double g_previous_theta = 0.0;
   40  
   41  double g_max_position_jump = 0.0;
   42  double g_max_theta_jump = 0.0;
   43  
   44  void SignalHandler(int)
   45  {
   46      g_running = false;
   47  }
   48  
   49  void Handler(const void* msg)
   50  {
   51      if (msg == nullptr)
   52      {
   53          return;
   54      }
   55  
   56      const auto* odom =
   57          static_cast<const Odometer*>(msg);
   58  
   59      const double x =
   60          odom->x();
   61  
   62      const double y =
   63          odom->y();
   64  
   65      const double theta =
   66          odom->theta();
   67  
   68      {
   69          std::lock_guard<std::mutex> lock(
   70              g_mutex);
   71  
   72          if (g_have_previous)
   73          {
   74              const double dx =
   75                  x - g_previous_x;
   76  
   77              const double dy =
   78                  y - g_previous_y;
   79  
   80              const double dtheta =
   81                  theta -
   82                  g_previous_theta;
   83  
   84              const double distance =
   85                  std::sqrt(
   86                      dx * dx +
   87                      dy * dy);
   88  
   89              if (
   90                  distance >
   91                  g_max_position_jump)
   92              {
   93                  g_max_position_jump =
   94                      distance;
   95              }
   96  
   97              if (
   98                  std::abs(dtheta) >
   99                  g_max_theta_jump)
  100              {
  101                  g_max_theta_jump =
  102                      std::abs(dtheta);
  103              }
  104          }
  105  
  106          g_previous_x =
  107              x;
  108  
  109          g_previous_y =
  110              y;
  111  
  112          g_previous_theta =
  113              theta;
  114  
  115          g_have_previous =
  116              true;
  117  
  118          g_x =
  119              x;
  120  
  121          g_y =
  122              y;
  123  
  124          g_theta =
  125              theta;
  126  
  127          g_have_sample =
  128              true;
  129      }
  130  
  131      ++g_count;
  132  }
  133  
  134  void PrintUsage(
  135      const char* executable)
  136  {
  137      std::cout
  138          << "Usage:\n"
  139          << "  "
  140          << executable
  141          << " <network_interface> [domain_id] [duration_seconds]\n\n"
  142          << "Example:\n"
  143          << "  "
  144          << executable
  145          << " eth0 0 10\n";
  146  }
  147  
  148  }  // namespace
  149  
  150  int main(
  151      int argc,
  152      char** argv)
  153  {
  154      if (argc < 2)
  155      {
  156          PrintUsage(argv[0]);
  157  
  158          return 1;
  159      }
  160  
  161      std::signal(
  162          SIGINT,
  163          SignalHandler);
  164  
  165      std::signal(
  166          SIGTERM,
  167          SignalHandler);
  168  
  169      const std::string network_interface =
  170          argv[1];
  171  
  172      int domain_id = 0;
  173  
  174      if (argc >= 3)
  175      {
  176          domain_id =
  177              std::atoi(argv[2]);
  178      }
  179  
  180      int duration_seconds = 10;
  181  
  182      if (argc >= 4)
  183      {
  184          duration_seconds =
  185              std::atoi(argv[3]);
  186      }
  187  
  188      if (network_interface.empty())
  189      {
  190          std::cerr
  191              << "[FAIL] empty network interface"
  192              << std::endl;
  193  
  194          return 1;
  195      }
  196  
  197      if (duration_seconds <= 0)
  198      {
  199          std::cerr
  200              << "[FAIL] duration must be > 0"
  201              << std::endl;
  202  
  203          return 1;
  204      }
  205  
  206      std::cout
  207          << "============================================================\n"
  208          << " BOOSTER T2 REAL ODOMETRY PROBE\n"
  209          << " READ ONLY\n"
  210          << "============================================================\n"
  211          << "network_interface="
  212          << network_interface
  213          << "\n"
  214          << "domain_id="
  215          << domain_id
  216          << "\n"
  217          << "duration_seconds="
  218          << duration_seconds
  219          << "\n"
  220          << "publishers_created=0\n"
  221          << "motion_commands_sent=0\n"
  222          << "============================================================"
  223          << std::endl;
  224  
  225      ChannelFactory::Instance()->Init(
  226          domain_id,
  227          network_interface);
  228  
  229      ChannelSubscriber<Odometer> subscriber(
  230          booster::robot::b1::kTopicOdometerState,
  231          Handler);
  232  
  233      subscriber.InitChannel();
  234  
  235      std::this_thread::sleep_for(
  236          std::chrono::seconds(1));
  237  
  238      const auto matched =
  239          subscriber.GetMatchedPublicationsCount();
  240  
  241      std::cout
  242          << "matched_writers="
  243          << matched
  244          << std::endl;
  245  
  246      const auto start =
  247          std::chrono::steady_clock::now();
  248  
  249      std::cout
  250          << "Collecting odometry..."
  251          << std::endl;
  252  
  253      while (g_running)
  254      {
  255          const auto now =
  256              std::chrono::steady_clock::now();
  257  
  258          const double elapsed =
  259              std::chrono::duration<double>(
  260                  now - start).count();
  261  
  262          if (
  263              elapsed >=
  264              static_cast<double>(
  265                  duration_seconds))
  266          {
  267              break;
  268          }
  269  
  270          std::this_thread::sleep_for(
  271              std::chrono::milliseconds(100));
  272      }
  273  
  274      const auto end =
  275          std::chrono::steady_clock::now();
  276  
  277      const double elapsed =
  278          std::chrono::duration<double>(
  279              end - start).count();
  280  
  281      const uint64_t count =
  282          g_count.load();
  283  
  284      const double rate =
  285          elapsed > 0.0
  286              ? static_cast<double>(
  287                    count) /
  288                    elapsed
  289              : 0.0;
  290  
  291      bool finite = false;
  292  
  293      std::cout
  294          << std::fixed
  295          << std::setprecision(6);
  296  
  297      std::cout
  298          << "============================================================"
  299          << std::endl;
  300  
  301      std::cout
  302          << " ODOMETRY RESULT"
  303          << std::endl;
  304  
  305      std::cout
  306          << "============================================================"
  307          << std::endl;
  308  
  309      std::cout
  310          << "interrupted="
  311          << (!g_running)
  312          << std::endl;
  313  
  314      std::cout
  315          << "message_count="
  316          << count
  317          << std::endl;
  318  
  319      std::cout
  320          << "rate_hz="
  321          << rate
  322          << std::endl;
  323  
  324      std::cout
  325          << "message_received="
  326          << g_have_sample
  327          << std::endl;
  328  
  329      {
  330          std::lock_guard<std::mutex> lock(
  331              g_mutex);
  332  
  333          if (g_have_sample)
  334          {
  335              std::cout
  336                  << "x="
  337                  << g_x
  338                  << std::endl;
  339  
  340              std::cout
  341                  << "y="
  342                  << g_y
  343                  << std::endl;
  344  
  345              std::cout
  346                  << "theta="
  347                  << g_theta
  348                  << std::endl;
  349  
  350              finite =
  351                  std::isfinite(g_x) &&
  352                  std::isfinite(g_y) &&
  353                  std::isfinite(g_theta);
  354  
  355              std::cout
  356                  << "finite="
  357                  << finite
  358                  << std::endl;
  359  
  360              std::cout
  361                  << "max_position_jump="
  362                  << g_max_position_jump
  363                  << std::endl;
  364  
  365              std::cout
  366                  << "max_theta_jump="
  367                  << g_max_theta_jump
  368                  << std::endl;
  369          }
  370      }
  371  
  372      std::cout
  373          << "publishers_created=0"
  374          << std::endl;
  375  
  376      std::cout
  377          << "motion_commands_sent=0"
  378          << std::endl;
  379  
  380      subscriber.CloseChannel();
  381  
  382      if (
  383          matched == 0 &&
  384          count == 0)
  385      {
  386          std::cerr
  387              << "[FAIL] No Booster odometry writer detected"
  388              << std::endl;
  389  
  390          return 2;
  391      }
  392  
  393      if (count == 0)
  394      {
  395          std::cerr
  396              << "[FAIL] No odometry samples received"
  397              << std::endl;
  398  
  399          return 3;
  400      }
  401  
  402      if (!finite)
  403      {
  404          std::cerr
  405              << "[FAIL] Odometry contains non-finite values"
  406              << std::endl;
  407  
  408          return 4;
  409      }
  410  
  411      std::cout
  412          << "[PASS] odometry writer detected"
  413          << std::endl;
  414  
  415      std::cout
  416          << "[PASS] odometry samples received"
  417          << std::endl;
  418  
  419      std::cout
  420          << "[PASS] odometry rate measured"
  421          << std::endl;
  422  
  423      std::cout
  424          << "[PASS] x readable"
  425          << std::endl;
  426  
  427      std::cout
  428          << "[PASS] y readable"
  429          << std::endl;
  430  
  431      std::cout
  432          << "[PASS] theta readable"
  433          << std::endl;
  434  
  435      std::cout
  436          << "[PASS] finite-value validation"
  437          << std::endl;
  438  
  439      std::cout
  440          << "[PASS] Section 10 real odometry probe"
  441          << std::endl;
  442  
  443      return 0;
  444  }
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
| 14 | #include &lt;booster/idl/b1/Odometer.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/Odometer.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 15 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | using booster::robot::ChannelFactory; | Type, namespace or function declaration | Introduces using booster::robot::ChannelFactory;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 | using booster::robot::ChannelSubscriber; | Type, namespace or function declaration | Introduces using booster::robot::ChannelSubscriber;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | using booster_interface::msg::Odometer; | Type, namespace or function declaration | Introduces using booster_interface::msg::Odometer;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | std::atomic&lt;bool&gt; g_running{true}; | Statement / continuation | Contributes std::atomic&lt;bool&gt; g_running{true}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | std::atomic&lt;uint64_t&gt; g_count{0}; | Statement / continuation | Contributes std::atomic&lt;uint64_t&gt; g_count{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | std::mutex g_mutex; | Statement / continuation | Contributes std::mutex g_mutex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | bool g_have_sample = false; | Assignment / declaration | Sets or initializes state with bool g_have_sample = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | double g_x = 0.0; | Assignment / declaration | Sets or initializes state with double g_x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | double g_y = 0.0; | Assignment / declaration | Sets or initializes state with double g_y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | double g_theta = 0.0; | Assignment / declaration | Sets or initializes state with double g_theta = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | bool g_have_previous = false; | Assignment / declaration | Sets or initializes state with bool g_have_previous = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | double g_previous_x = 0.0; | Assignment / declaration | Sets or initializes state with double g_previous_x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | double g_previous_y = 0.0; | Assignment / declaration | Sets or initializes state with double g_previous_y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | double g_previous_theta = 0.0; | Assignment / declaration | Sets or initializes state with double g_previous_theta = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | double g_max_position_jump = 0.0; | Assignment / declaration | Sets or initializes state with double g_max_position_jump = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | double g_max_theta_jump = 0.0; | Assignment / declaration | Sets or initializes state with double g_max_theta_jump = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | void SignalHandler(int) | Call, signature or argument list | Uses SignalHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SignalHandler |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | g_running = false; | Assignment / declaration | Sets or initializes state with g_running = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | void Handler(const void* msg) | Call, signature or argument list | Uses Handler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Handler |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | if (msg == nullptr) | Branch, loop or handler | Controls the following block with if (msg == nullptr). | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | const auto* odom = | Statement / continuation | Contributes const auto* odom = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | static_cast&lt;const Odometer*&gt;(msg); | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | const double x = | Statement / continuation | Contributes const double x = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | odom-&gt;x(); | Call, signature or argument list | Uses &gt;x in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;x |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | const double y = | Statement / continuation | Contributes const double y = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | odom-&gt;y(); | Call, signature or argument list | Uses &gt;y in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;y |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | const double theta = | Statement / continuation | Contributes const double theta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | odom-&gt;theta(); | Call, signature or argument list | Uses &gt;theta in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;theta |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 70 | g_mutex); | Statement / continuation | Contributes g_mutex); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | if (g_have_previous) | Branch, loop or handler | Controls the following block with if (g_have_previous). | Can change which calls and state updates execute. | Enclosing implementation |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | const double dx = | Statement / continuation | Contributes const double dx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | x - g_previous_x; | Statement / continuation | Contributes x - g_previous_x; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | const double dy = | Statement / continuation | Contributes const double dy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | y - g_previous_y; | Statement / continuation | Contributes y - g_previous_y; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | const double dtheta = | Statement / continuation | Contributes const double dtheta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | theta - | Statement / continuation | Contributes theta - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | g_previous_theta; | Statement / continuation | Contributes g_previous_theta; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | const double distance = | Statement / continuation | Contributes const double distance = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | std::sqrt( | Call, signature or argument list | Uses std::sqrt in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::sqrt |
| 86 | dx * dx + | Statement / continuation | Contributes dx * dx + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | dy * dy); | Statement / continuation | Contributes dy * dy); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 90 | distance &gt; | Statement / continuation | Contributes distance &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | g_max_position_jump) | Statement / continuation | Contributes g_max_position_jump) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | g_max_position_jump = | Statement / continuation | Contributes g_max_position_jump = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | distance; | Statement / continuation | Contributes distance; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 98 | std::abs(dtheta) &gt; | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 99 | g_max_theta_jump) | Statement / continuation | Contributes g_max_theta_jump) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | g_max_theta_jump = | Statement / continuation | Contributes g_max_theta_jump = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | std::abs(dtheta); | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | g_previous_x = | Statement / continuation | Contributes g_previous_x = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | x; | Statement / continuation | Contributes x; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | g_previous_y = | Statement / continuation | Contributes g_previous_y = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | y; | Statement / continuation | Contributes y; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | g_previous_theta = | Statement / continuation | Contributes g_previous_theta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | theta; | Statement / continuation | Contributes theta; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | g_have_previous = | Statement / continuation | Contributes g_have_previous = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | g_x = | Statement / continuation | Contributes g_x = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | x; | Statement / continuation | Contributes x; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | g_y = | Statement / continuation | Contributes g_y = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | y; | Statement / continuation | Contributes y; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | g_theta = | Statement / continuation | Contributes g_theta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | theta; | Statement / continuation | Contributes theta; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | g_have_sample = | Statement / continuation | Contributes g_have_sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | ++g_count; | Statement / continuation | Contributes ++g_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | void PrintUsage( | Call, signature or argument list | Uses PrintUsage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintUsage |
| 135 | const char* executable) | Statement / continuation | Contributes const char* executable) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | &lt;&lt; executable | JSX or markup | Contributes &lt;&lt; executable to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [duration_seconds]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [duration_seconds]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; "Example:\\n" | JSX or markup | Contributes &lt;&lt; "Example:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; executable | JSX or markup | Contributes &lt;&lt; executable to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | &lt;&lt; " eth0 0 10\\n"; | JSX or markup | Contributes &lt;&lt; " eth0 0 10\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 151 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | char** argv) | Statement / continuation | Contributes char** argv) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 155 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | PrintUsage(argv[0]); | Call, signature or argument list | Uses PrintUsage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintUsage |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | std::signal( | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 162 | SIGINT, | Statement / continuation | Contributes SIGINT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | SignalHandler); | Statement / continuation | Contributes SignalHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | std::signal( | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 166 | SIGTERM, | Statement / continuation | Contributes SIGTERM, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | SignalHandler); | Statement / continuation | Contributes SignalHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | const std::string network_interface = | Statement / continuation | Contributes const std::string network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | if (argc &gt;= 3) | Branch, loop or handler | Controls the following block with if (argc &gt;= 3). | Can change which calls and state updates execute. | Enclosing implementation |
| 175 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | domain_id = | Statement / continuation | Contributes domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | std::atoi(argv[2]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 178 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | int duration_seconds = 10; | Assignment / declaration | Sets or initializes state with int duration_seconds = 10;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | if (argc &gt;= 4) | Branch, loop or handler | Controls the following block with if (argc &gt;= 4). | Can change which calls and state updates execute. | Enclosing implementation |
| 183 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | duration_seconds = | Statement / continuation | Contributes duration_seconds = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | std::atoi(argv[3]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 186 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | if (network_interface.empty()) | Branch, loop or handler | Controls the following block with if (network_interface.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 189 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | &lt;&lt; "[FAIL] empty network interface" | JSX or markup | Contributes &lt;&lt; "[FAIL] empty network interface" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 195 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | if (duration_seconds &lt;= 0) | Branch, loop or handler | Controls the following block with if (duration_seconds &lt;= 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 198 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | &lt;&lt; "[FAIL] duration must be &gt; 0" | JSX or markup | Contributes &lt;&lt; "[FAIL] duration must be &gt; 0" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 201 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 204 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 | &lt;&lt; " BOOSTER T2 REAL ODOMETRY PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL ODOMETRY PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 | &lt;&lt; " READ ONLY\\n" | JSX or markup | Contributes &lt;&lt; " READ ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 211 | &lt;&lt; "network_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "network_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 | &lt;&lt; network_interface | JSX or markup | Contributes &lt;&lt; network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 214 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 215 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 216 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 217 | &lt;&lt; "duration_seconds=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_seconds=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 218 | &lt;&lt; duration_seconds | JSX or markup | Contributes &lt;&lt; duration_seconds to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 219 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 | &lt;&lt; "publishers_created=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 221 | &lt;&lt; "motion_commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 222 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 223 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChannelFactory::Instance |
| 226 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | network_interface); | Statement / continuation | Contributes network_interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | ChannelSubscriber&lt;Odometer&gt; subscriber( | Call, signature or argument list | Uses subscriber in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber |
| 230 | booster::robot::b1::kTopicOdometerState, | Statement / continuation | Contributes booster::robot::b1::kTopicOdometerState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | Handler); | Statement / continuation | Contributes Handler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | subscriber.InitChannel(); | Call, signature or argument list | Uses subscriber.InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.InitChannel |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 236 | std::chrono::seconds(1)); | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | const auto matched = | Statement / continuation | Contributes const auto matched = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | subscriber.GetMatchedPublicationsCount(); | Call, signature or argument list | Uses subscriber.GetMatchedPublicationsCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.GetMatchedPublicationsCount |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | &lt;&lt; "matched_writers=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "matched_writers=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 243 | &lt;&lt; matched | JSX or markup | Contributes &lt;&lt; matched to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | const auto start = | Statement / continuation | Contributes const auto start = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | &lt;&lt; "Collecting odometry..." | JSX or markup | Contributes &lt;&lt; "Collecting odometry..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 251 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | while (g_running) | Branch, loop or handler | Controls the following block with while (g_running). | Can change which calls and state updates execute. | Enclosing implementation |
| 254 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | const auto now = | Statement / continuation | Contributes const auto now = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | const double elapsed = | Statement / continuation | Contributes const double elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 260 | now - start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 263 | elapsed &gt;= | Statement / continuation | Contributes elapsed &gt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | static_cast&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 265 | duration_seconds)) | Statement / continuation | Contributes duration_seconds)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 268 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 271 | std::chrono::milliseconds(100)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 272 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | const auto end = | Statement / continuation | Contributes const auto end = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | const double elapsed = | Statement / continuation | Contributes const double elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 279 | end - start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | const uint64_t count = | Statement / continuation | Contributes const uint64_t count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | g_count.load(); | Call, signature or argument list | Uses g_count.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_count.load |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | const double rate = | Statement / continuation | Contributes const double rate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | elapsed &gt; 0.0 | Statement / continuation | Contributes elapsed &gt; 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | ? static_cast&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 287 | count) / | Statement / continuation | Contributes count) / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | elapsed | Statement / continuation | Contributes elapsed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | : 0.0; | Statement / continuation | Contributes : 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 295 | &lt;&lt; std::setprecision(6); | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 299 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | &lt;&lt; " ODOMETRY RESULT" | JSX or markup | Contributes &lt;&lt; " ODOMETRY RESULT" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 303 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 307 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | &lt;&lt; "interrupted=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interrupted=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 311 | &lt;&lt; (!g_running) | JSX or markup | Contributes &lt;&lt; (!g_running) to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 312 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | &lt;&lt; "message_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 316 | &lt;&lt; count | JSX or markup | Contributes &lt;&lt; count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 317 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | &lt;&lt; "rate_hz=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rate_hz=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 321 | &lt;&lt; rate | JSX or markup | Contributes &lt;&lt; rate to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 322 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | &lt;&lt; "message_received=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message_received=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 326 | &lt;&lt; g_have_sample | JSX or markup | Contributes &lt;&lt; g_have_sample to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 327 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 331 | g_mutex); | Statement / continuation | Contributes g_mutex); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | if (g_have_sample) | Branch, loop or handler | Controls the following block with if (g_have_sample). | Can change which calls and state updates execute. | Enclosing implementation |
| 334 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 335 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | &lt;&lt; "x=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "x=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 337 | &lt;&lt; g_x | JSX or markup | Contributes &lt;&lt; g_x to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 338 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | &lt;&lt; "y=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "y=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 342 | &lt;&lt; g_y | JSX or markup | Contributes &lt;&lt; g_y to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 343 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | &lt;&lt; "theta=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "theta=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 347 | &lt;&lt; g_theta | JSX or markup | Contributes &lt;&lt; g_theta to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 348 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | finite = | Statement / continuation | Contributes finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | std::isfinite(g_x) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 352 | std::isfinite(g_y) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 353 | std::isfinite(g_theta); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 356 | &lt;&lt; "finite=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "finite=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 357 | &lt;&lt; finite | JSX or markup | Contributes &lt;&lt; finite to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 358 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | &lt;&lt; "max_position_jump=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "max_position_jump=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 362 | &lt;&lt; g_max_position_jump | JSX or markup | Contributes &lt;&lt; g_max_position_jump to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 363 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 365 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | &lt;&lt; "max_theta_jump=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "max_theta_jump=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 367 | &lt;&lt; g_max_theta_jump | JSX or markup | Contributes &lt;&lt; g_max_theta_jump to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 368 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 369 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | &lt;&lt; "publishers_created=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 374 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 375 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 376 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 378 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | subscriber.CloseChannel(); | Call, signature or argument list | Uses subscriber.CloseChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.CloseChannel |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 383 | matched == 0 && | Statement / continuation | Contributes matched == 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | count == 0) | Statement / continuation | Contributes count == 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 386 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 | &lt;&lt; "[FAIL] No Booster odometry writer detected" | JSX or markup | Contributes &lt;&lt; "[FAIL] No Booster odometry writer detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 388 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 389 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 390 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 391 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | if (count == 0) | Branch, loop or handler | Controls the following block with if (count == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 394 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 395 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 | &lt;&lt; "[FAIL] No odometry samples received" | JSX or markup | Contributes &lt;&lt; "[FAIL] No odometry samples received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 397 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 398 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 399 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 400 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 401 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 402 | if (!finite) | Branch, loop or handler | Controls the following block with if (!finite). | Can change which calls and state updates execute. | Enclosing implementation |
| 403 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 404 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | &lt;&lt; "[FAIL] Odometry contains non-finite values" | JSX or markup | Contributes &lt;&lt; "[FAIL] Odometry contains non-finite values" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 406 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 409 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 412 | &lt;&lt; "[PASS] odometry writer detected" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry writer detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 413 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 414 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 415 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 416 | &lt;&lt; "[PASS] odometry samples received" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry samples received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 417 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | &lt;&lt; "[PASS] odometry rate measured" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry rate measured" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 421 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 424 | &lt;&lt; "[PASS] x readable" | JSX or markup | Contributes &lt;&lt; "[PASS] x readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 425 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 426 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 427 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 428 | &lt;&lt; "[PASS] y readable" | JSX or markup | Contributes &lt;&lt; "[PASS] y readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 429 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 430 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 431 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 432 | &lt;&lt; "[PASS] theta readable" | JSX or markup | Contributes &lt;&lt; "[PASS] theta readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 433 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 434 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 435 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 436 | &lt;&lt; "[PASS] finite-value validation" | JSX or markup | Contributes &lt;&lt; "[PASS] finite-value validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 437 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 438 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 439 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | &lt;&lt; "[PASS] Section 10 real odometry probe" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 10 real odometry probe" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 441 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 443 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 444 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-85b590e8500894"></a>

#### 10.1209 Booster_T2/tools/booster_real_omni_motion_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 429 lines.
- Role booster real omni motion probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
   20  bool StopRobot(
   21      booster::robot::b1::B1LocoClient& client,
   22      const std::string& label)
   23  {
   24      const int32_t rc =
   25          client.Move(
   26              0.0F,
   27              0.0F,
   28              0.0F);
   29  
   30      std::cout
   31          << label
   32          << "_stop_rpc_code="
   33          << rc
   34          << std::endl;
   35  
   36      return RpcOk(rc);
   37  }
   38  
   39  void PrintStatus(
   40      booster::robot::b1::B1LocoClient& client,
   41      const std::string& prefix)
   42  {
   43      booster::robot::b1::GetModeResponse mode;
   44      booster::robot::b1::GetStatusResponse status;
   45  
   46      const int32_t mode_rc =
   47          client.GetMode(mode);
   48  
   49      const int32_t status_rc =
   50          client.GetStatus(status);
   51  
   52      std::cout
   53          << prefix
   54          << ".get_mode_rc="
   55          << mode_rc
   56          << std::endl;
   57  
   58      if (RpcOk(mode_rc))
   59      {
   60          std::cout
   61              << prefix
   62              << ".mode="
   63              << static_cast<int>(
   64                     mode.mode_)
   65              << std::endl;
   66      }
   67  
   68      std::cout
   69          << prefix
   70          << ".get_status_rc="
   71          << status_rc
   72          << std::endl;
   73  
   74      if (RpcOk(status_rc))
   75      {
   76          std::cout
   77              << prefix
   78              << ".current_mode="
   79              << static_cast<int>(
   80                     status.current_mode_)
   81              << std::endl;
   82  
   83          std::cout
   84              << prefix
   85              << ".body_control="
   86              << static_cast<int>(
   87                     status.current_body_control_)
   88              << std::endl;
   89  
   90          std::cout
   91              << prefix
   92              << ".action_count="
   93              << status.current_actions_.size()
   94              << std::endl;
   95      }
   96  }
   97  
   98  }  // namespace
   99  
  100  int main(int argc, char** argv)
  101  {
  102      if (argc < 2)
  103      {
  104          std::cout
  105              << "Usage:\n"
  106              << "  "
  107              << argv[0]
  108              << " <network_interface> [domain_id] [--execute]\n\n"
  109  
  110              << "Default:\n"
  111              << "  service/status only\n\n"
  112  
  113              << "Physical combined motion:\n"
  114              << "  add --execute\n";
  115  
  116          return 1;
  117      }
  118  
  119      const std::string interface =
  120          argv[1];
  121  
  122      const int domain_id =
  123          argc >= 3
  124              ? std::atoi(argv[2])
  125              : 0;
  126  
  127      bool execute = false;
  128  
  129      for (int i = 3; i < argc; ++i)
  130      {
  131          if (
  132              std::string(argv[i]) ==
  133              "--execute")
  134          {
  135              execute = true;
  136          }
  137      }
  138  
  139      /*
  140       * Conservative application development values.
  141       * NOT asserted as T2 hardware limits.
  142       */
  143      constexpr float kVx =
  144          0.08F;
  145  
  146      constexpr float kVy =
  147          0.06F;
  148  
  149      constexpr float kVyaw =
  150          0.15F;
  151  
  152      constexpr int kDurationMs =
  153          1000;
  154  
  155      std::cout
  156          << "============================================================\n"
  157          << " BOOSTER T2 REAL OMNIDIRECTIONAL PROBE\n"
  158          << "============================================================\n"
  159          << "interface="
  160          << interface
  161          << "\n"
  162          << "domain_id="
  163          << domain_id
  164          << "\n"
  165          << "execute="
  166          << execute
  167          << "\n"
  168          << "test_vx="
  169          << kVx
  170          << "\n"
  171          << "test_vy="
  172          << kVy
  173          << "\n"
  174          << "test_vyaw="
  175          << kVyaw
  176          << "\n"
  177          << "test_duration_ms="
  178          << kDurationMs
  179          << "\n"
  180          << "vy_direction_validation=pending\n"
  181          << "vyaw_direction_validation=pending\n"
  182          << "low_level_publishers=0\n"
  183          << "joint_ctrl_used=false\n"
  184          << "custom_gait=false\n"
  185          << "============================================================"
  186          << std::endl;
  187  
  188      booster::robot::ChannelFactory::Instance()->Init(
  189          domain_id,
  190          interface);
  191  
  192      booster::robot::b1::B1LocoClient client;
  193  
  194      client.Init();
  195  
  196      std::cout
  197          << "Waiting for Loco service..."
  198          << std::endl;
  199  
  200      if (!client.WaitForService(3000))
  201      {
  202          std::cout
  203              << "[REAL TEST NOT READY] "
  204              << "B1LocoClient service unavailable"
  205              << std::endl;
  206  
  207          return 2;
  208      }
  209  
  210      std::cout
  211          << "[PASS] B1LocoClient service available"
  212          << std::endl;
  213  
  214      PrintStatus(
  215          client,
  216          "before");
  217  
  218      if (!execute)
  219      {
  220          std::cout
  221              << "[PASS] REAL DRY-RUN"
  222              << std::endl;
  223  
  224          std::cout
  225              << "motion_commands_sent=0"
  226              << std::endl;
  227  
  228          return 0;
  229      }
  230  
  231      std::cout
  232          << "============================================================"
  233          << std::endl;
  234  
  235      std::cout
  236          << " PHYSICAL OMNIDIRECTIONAL MOTION ENABLED"
  237          << std::endl;
  238  
  239      std::cout
  240          << "============================================================"
  241          << std::endl;
  242  
  243      std::cout
  244          << "Step 1: ChangeMode(kWalking)"
  245          << std::endl;
  246  
  247      const int32_t walking_rc =
  248          client.ChangeMode(
  249              booster::robot::RobotMode::kWalking);
  250  
  251      std::cout
  252          << "walking_mode_rpc_code="
  253          << walking_rc
  254          << std::endl;
  255  
  256      if (!RpcOk(walking_rc))
  257      {
  258          std::cerr
  259              << "[FAIL] ChangeMode(kWalking)"
  260              << std::endl;
  261  
  262          return 3;
  263      }
  264  
  265      std::this_thread::sleep_for(
  266          std::chrono::milliseconds(1500));
  267  
  268      PrintStatus(
  269          client,
  270          "walking");
  271  
  272      /*
  273       * Combined positive command.
  274       */
  275      std::cout
  276          << "Step 2: Combined +vx +vy +vyaw"
  277          << std::endl;
  278  
  279      const int32_t positive_rc =
  280          client.Move(
  281              +kVx,
  282              +kVy,
  283              +kVyaw);
  284  
  285      std::cout
  286          << "positive_combined_rpc_code="
  287          << positive_rc
  288          << std::endl;
  289  
  290      if (!RpcOk(positive_rc))
  291      {
  292          StopRobot(
  293              client,
  294              "positive_failure");
  295  
  296          std::cerr
  297              << "[FAIL] combined positive Move()"
  298              << std::endl;
  299  
  300          return 4;
  301      }
  302  
  303      std::this_thread::sleep_for(
  304          std::chrono::milliseconds(
  305              kDurationMs));
  306  
  307      if (!StopRobot(
  308              client,
  309              "positive"))
  310      {
  311          std::cerr
  312              << "[FAIL] stop after combined positive"
  313              << std::endl;
  314  
  315          return 5;
  316      }
  317  
  318      std::this_thread::sleep_for(
  319          std::chrono::milliseconds(1500));
  320  
  321      /*
  322       * Combined opposite command.
  323       */
  324      std::cout
  325          << "Step 3: Combined -vx -vy -vyaw"
  326          << std::endl;
  327  
  328      const int32_t negative_rc =
  329          client.Move(
  330              -kVx,
  331              -kVy,
  332              -kVyaw);
  333  
  334      std::cout
  335          << "negative_combined_rpc_code="
  336          << negative_rc
  337          << std::endl;
  338  
  339      if (!RpcOk(negative_rc))
  340      {
  341          StopRobot(
  342              client,
  343              "negative_failure");
  344  
  345          std::cerr
  346              << "[FAIL] combined negative Move()"
  347              << std::endl;
  348  
  349          return 6;
  350      }
  351  
  352      std::this_thread::sleep_for(
  353          std::chrono::milliseconds(
  354              kDurationMs));
  355  
  356      if (!StopRobot(
  357              client,
  358              "negative"))
  359      {
  360          std::cerr
  361              << "[FAIL] stop after combined negative"
  362              << std::endl;
  363  
  364          return 7;
  365      }
  366  
  367      std::this_thread::sleep_for(
  368          std::chrono::milliseconds(1000));
  369  
  370      PrintStatus(
  371          client,
  372          "after");
  373  
  374      std::cout
  375          << "Step 4: Return to kPrepare"
  376          << std::endl;
  377  
  378      const int32_t prepare_rc =
  379          client.ChangeMode(
  380              booster::robot::RobotMode::kPrepare);
  381  
  382      std::cout
  383          << "prepare_rpc_code="
  384          << prepare_rc
  385          << std::endl;
  386  
  387      if (!RpcOk(prepare_rc))
  388      {
  389          std::cerr
  390              << "[WARN] Could not return to kPrepare"
  391              << std::endl;
  392  
  393          return 8;
  394      }
  395  
  396      std::cout
  397          << "[PASS] walking mode accepted"
  398          << std::endl;
  399  
  400      std::cout
  401          << "[PASS] combined positive Move() accepted"
  402          << std::endl;
  403  
  404      std::cout
  405          << "[PASS] positive stop accepted"
  406          << std::endl;
  407  
  408      std::cout
  409          << "[PASS] combined negative Move() accepted"
  410          << std::endl;
  411  
  412      std::cout
  413          << "[PASS] negative stop accepted"
  414          << std::endl;
  415  
  416      std::cout
  417          << "[PASS] returned to kPrepare"
  418          << std::endl;
  419  
  420      std::cout
  421          << "[IMPORTANT] Physically validate vy and vyaw sign conventions."
  422          << std::endl;
  423  
  424      std::cout
  425          << "[PASS] Section 16 real API path"
  426          << std::endl;
  427  
  428      return 0;
  429  }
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
| 20 | bool StopRobot( | Call, signature or argument list | Uses StopRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StopRobot |
| 21 | booster::robot::b1::B1LocoClient& client, | Statement / continuation | Contributes booster::robot::b1::B1LocoClient& client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | const std::string& label) | Statement / continuation | Contributes const std::string& label) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 26 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | &lt;&lt; label | JSX or markup | Contributes &lt;&lt; label to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "_stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "_stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return RpcOk(rc); | Control transfer | Executes return RpcOk(rc); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | void PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 40 | booster::robot::b1::B1LocoClient& client, | Statement / continuation | Contributes booster::robot::b1::B1LocoClient& client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | const std::string& prefix) | Statement / continuation | Contributes const std::string& prefix) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | booster::robot::b1::GetStatusResponse status; | Statement / continuation | Contributes booster::robot::b1::GetStatusResponse status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | client.GetMode(mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | const int32_t status_rc = | Statement / continuation | Contributes const int32_t status_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | client.GetStatus(status); | Call, signature or argument list | Uses client.GetStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetStatus |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; ".get_mode_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".get_mode_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | if (RpcOk(mode_rc)) | Branch, loop or handler | Controls the following block with if (RpcOk(mode_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; ".mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 64 | mode.mode_) | Statement / continuation | Contributes mode.mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | &lt;&lt; ".get_status_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".get_status_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | &lt;&lt; status_rc | JSX or markup | Contributes &lt;&lt; status_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | if (RpcOk(status_rc)) | Branch, loop or handler | Controls the following block with if (RpcOk(status_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; ".current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 80 | status.current_mode_) | Statement / continuation | Contributes status.current_mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; ".body_control=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".body_control=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 87 | status.current_body_control_) | Statement / continuation | Contributes status.current_body_control_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; ".action_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".action_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 | &lt;&lt; status.current_actions_.size() | Call, signature or argument list | Uses status.current_actions_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status.current_actions_.size |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | &lt;&lt; "Default:\\n" | JSX or markup | Contributes &lt;&lt; "Default:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "  service/status only\\n\\n" | JSX or markup | Contributes &lt;&lt; " service/status only\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | &lt;&lt; "Physical combined motion:\\n" | JSX or markup | Contributes &lt;&lt; "Physical combined motion:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; "  add --execute\\n"; | JSX or markup | Contributes &lt;&lt; " add --execute\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | ? std::atoi(argv[2]) | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 125 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | for (int i = 3; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 3; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 132 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 133 | "--execute") | Statement / continuation | Contributes "--execute") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | * Conservative application development values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | * NOT asserted as T2 hardware limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | constexpr float kVx = | Statement / continuation | Contributes constexpr float kVx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | 0.08F; | Statement / continuation | Contributes 0.08F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | constexpr float kVy = | Statement / continuation | Contributes constexpr float kVy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | 0.06F; | Statement / continuation | Contributes 0.06F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | constexpr float kVyaw = | Statement / continuation | Contributes constexpr float kVyaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | 0.15F; | Statement / continuation | Contributes 0.15F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | constexpr int kDurationMs = | Statement / continuation | Contributes constexpr int kDurationMs = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; " BOOSTER T2 REAL OMNIDIRECTIONAL PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL OMNIDIRECTIONAL PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 160 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 163 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; "execute=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 166 | &lt;&lt; execute | JSX or markup | Contributes &lt;&lt; execute to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 | &lt;&lt; "test_vx=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_vx=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 169 | &lt;&lt; kVx | JSX or markup | Contributes &lt;&lt; kVx to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 | &lt;&lt; "test_vy=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_vy=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 172 | &lt;&lt; kVy | JSX or markup | Contributes &lt;&lt; kVy to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 174 | &lt;&lt; "test_vyaw=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_vyaw=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 175 | &lt;&lt; kVyaw | JSX or markup | Contributes &lt;&lt; kVyaw to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 177 | &lt;&lt; "test_duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 178 | &lt;&lt; kDurationMs | JSX or markup | Contributes &lt;&lt; kDurationMs to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 180 | &lt;&lt; "vy_direction_validation=pending\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vy_direction_validation=pending\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 181 | &lt;&lt; "vyaw_direction_validation=pending\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vyaw_direction_validation=pending\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 182 | &lt;&lt; "low_level_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 183 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 184 | &lt;&lt; "custom_gait=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_gait=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 185 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 189 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | &lt;&lt; "Waiting for Loco service..." | JSX or markup | Contributes &lt;&lt; "Waiting for Loco service..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 201 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 204 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 205 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 208 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 215 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | "before"); | Statement / continuation | Contributes "before"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 219 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | &lt;&lt; "[PASS] REAL DRY-RUN" | JSX or markup | Contributes &lt;&lt; "[PASS] REAL DRY-RUN" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 226 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 229 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | &lt;&lt; " PHYSICAL OMNIDIRECTIONAL MOTION ENABLED" | JSX or markup | Contributes &lt;&lt; " PHYSICAL OMNIDIRECTIONAL MOTION ENABLED" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | &lt;&lt; "Step 1: ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 245 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | const int32_t walking_rc = | Statement / continuation | Contributes const int32_t walking_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 249 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | &lt;&lt; "walking_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "walking_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 253 | &lt;&lt; walking_rc | JSX or markup | Contributes &lt;&lt; walking_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 254 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | if (!RpcOk(walking_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(walking_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 257 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | &lt;&lt; "[FAIL] ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 260 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 263 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 266 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 269 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | "walking"); | Statement / continuation | Contributes "walking"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 273 | * Combined positive command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 274 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | &lt;&lt; "Step 2: Combined +vx +vy +vyaw" | JSX or markup | Contributes &lt;&lt; "Step 2: Combined +vx +vy +vyaw" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 277 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | const int32_t positive_rc = | Statement / continuation | Contributes const int32_t positive_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 281 | +kVx, | Statement / continuation | Contributes +kVx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | +kVy, | Statement / continuation | Contributes +kVy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | +kVyaw); | Statement / continuation | Contributes +kVyaw); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | &lt;&lt; "positive_combined_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "positive_combined_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 287 | &lt;&lt; positive_rc | JSX or markup | Contributes &lt;&lt; positive_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 288 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | if (!RpcOk(positive_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(positive_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 291 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | StopRobot( | Call, signature or argument list | Uses StopRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StopRobot |
| 293 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | "positive_failure"); | Statement / continuation | Contributes "positive_failure"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | &lt;&lt; "[FAIL] combined positive Move()" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 298 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 301 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 304 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 305 | kDurationMs)); | Statement / continuation | Contributes kDurationMs)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | if (!StopRobot( | Branch, loop or handler | Controls the following block with if (!StopRobot(. | Can change which calls and state updates execute. | Enclosing implementation |
| 308 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | "positive")) | Statement / continuation | Contributes "positive")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 311 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | &lt;&lt; "[FAIL] stop after combined positive" | JSX or markup | Contributes &lt;&lt; "[FAIL] stop after combined positive" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 313 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | return 5; | Control transfer | Executes return 5; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 316 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 319 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 322 | * Combined opposite command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 323 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 324 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | &lt;&lt; "Step 3: Combined -vx -vy -vyaw" | JSX or markup | Contributes &lt;&lt; "Step 3: Combined -vx -vy -vyaw" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 326 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | const int32_t negative_rc = | Statement / continuation | Contributes const int32_t negative_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 330 | -kVx, | Statement / continuation | Contributes -kVx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | -kVy, | Statement / continuation | Contributes -kVy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | -kVyaw); | Statement / continuation | Contributes -kVyaw); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | &lt;&lt; "negative_combined_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "negative_combined_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 336 | &lt;&lt; negative_rc | JSX or markup | Contributes &lt;&lt; negative_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 337 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 339 | if (!RpcOk(negative_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(negative_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 340 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 341 | StopRobot( | Call, signature or argument list | Uses StopRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StopRobot |
| 342 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | "negative_failure"); | Statement / continuation | Contributes "negative_failure"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | &lt;&lt; "[FAIL] combined negative Move()" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 347 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | return 6; | Control transfer | Executes return 6; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 350 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 353 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 354 | kDurationMs)); | Statement / continuation | Contributes kDurationMs)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | if (!StopRobot( | Branch, loop or handler | Controls the following block with if (!StopRobot(. | Can change which calls and state updates execute. | Enclosing implementation |
| 357 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | "negative")) | Statement / continuation | Contributes "negative")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 360 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | &lt;&lt; "[FAIL] stop after combined negative" | JSX or markup | Contributes &lt;&lt; "[FAIL] stop after combined negative" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 362 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 364 | return 7; | Control transfer | Executes return 7; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 365 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 368 | std::chrono::milliseconds(1000)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 371 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | "after"); | Statement / continuation | Contributes "after"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | &lt;&lt; "Step 4: Return to kPrepare" | JSX or markup | Contributes &lt;&lt; "Step 4: Return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 376 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 377 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 378 | const int32_t prepare_rc = | Statement / continuation | Contributes const int32_t prepare_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 380 | booster::robot::RobotMode::kPrepare); | Statement / continuation | Contributes booster::robot::RobotMode::kPrepare); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | &lt;&lt; "prepare_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "prepare_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 384 | &lt;&lt; prepare_rc | JSX or markup | Contributes &lt;&lt; prepare_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 385 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | if (!RpcOk(prepare_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(prepare_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 388 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 389 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | &lt;&lt; "[WARN] Could not return to kPrepare" | JSX or markup | Contributes &lt;&lt; "[WARN] Could not return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 391 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | return 8; | Control transfer | Executes return 8; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 394 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 397 | &lt;&lt; "[PASS] walking mode accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] walking mode accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 398 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | &lt;&lt; "[PASS] combined positive Move() accepted" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 402 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | &lt;&lt; "[PASS] positive stop accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] positive stop accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 406 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 | &lt;&lt; "[PASS] combined negative Move() accepted" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 410 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 413 | &lt;&lt; "[PASS] negative stop accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] negative stop accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 414 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 417 | &lt;&lt; "[PASS] returned to kPrepare" | JSX or markup | Contributes &lt;&lt; "[PASS] returned to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 418 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 419 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 420 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | &lt;&lt; "[IMPORTANT] Physically validate vy and vyaw sign conventions." | JSX or markup | Contributes &lt;&lt; "[IMPORTANT] Physically validate vy and vyaw sign conventions." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 422 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 425 | &lt;&lt; "[PASS] Section 16 real API path" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 16 real API path" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 426 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 427 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 428 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 429 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-97b49cdec2d0e0"></a>

#### 10.1210 Booster_T2/tools/booster_real_posture_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 309 lines.
- Role booster real posture probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
   13  void PrintStatus(
   14      booster::robot::b1::B1LocoClient& client,
   15      const std::string& prefix)
   16  {
   17      booster::robot::b1::GetModeResponse mode;
   18      booster::robot::b1::GetStatusResponse status;
   19  
   20      const int32_t mode_rc =
   21          client.GetMode(mode);
   22  
   23      const int32_t status_rc =
   24          client.GetStatus(status);
   25  
   26      std::cout
   27          << prefix
   28          << ".get_mode_rc="
   29          << mode_rc
   30          << std::endl;
   31  
   32      if (
   33          mode_rc ==
   34          booster::robot::kRpcStatusCodeSuccess)
   35      {
   36          std::cout
   37              << prefix
   38              << ".mode="
   39              << static_cast<int>(mode.mode_)
   40              << std::endl;
   41      }
   42  
   43      std::cout
   44          << prefix
   45          << ".get_status_rc="
   46          << status_rc
   47          << std::endl;
   48  
   49      if (
   50          status_rc ==
   51          booster::robot::kRpcStatusCodeSuccess)
   52      {
   53          std::cout
   54              << prefix
   55              << ".current_mode="
   56              << static_cast<int>(
   57                     status.current_mode_)
   58              << std::endl;
   59  
   60          std::cout
   61              << prefix
   62              << ".body_control="
   63              << static_cast<int>(
   64                     status.current_body_control_)
   65              << std::endl;
   66  
   67          std::cout
   68              << prefix
   69              << ".action_count="
   70              << status.current_actions_.size()
   71              << std::endl;
   72      }
   73  }
   74  
   75  }  // namespace
   76  
   77  int main(
   78      int argc,
   79      char** argv)
   80  {
   81      if (argc < 2)
   82      {
   83          std::cout
   84              << "Usage:\n"
   85              << "  "
   86              << argv[0]
   87              << " <network_interface> [domain_id] [robot_name] [--execute]\n\n"
   88  
   89              << "Default mode:\n"
   90              << "  READ-ONLY service/status verification\n\n"
   91  
   92              << "Physical command mode:\n"
   93              << "  add --execute\n";
   94  
   95          return 1;
   96      }
   97  
   98      const std::string interface =
   99          argv[1];
  100  
  101      int domain_id = 0;
  102  
  103      if (argc >= 3)
  104      {
  105          domain_id =
  106              std::atoi(argv[2]);
  107      }
  108  
  109      std::string robot_name;
  110  
  111      bool execute = false;
  112  
  113      for (int i = 3; i < argc; ++i)
  114      {
  115          const std::string arg =
  116              argv[i];
  117  
  118          if (arg == "--execute")
  119          {
  120              execute = true;
  121          }
  122          else
  123          {
  124              robot_name = arg;
  125          }
  126      }
  127  
  128      std::cout
  129          << "============================================================\n"
  130          << " BOOSTER T2 REAL POSTURE PROBE\n"
  131          << "============================================================\n"
  132          << "interface="
  133          << interface
  134          << "\n"
  135          << "domain_id="
  136          << domain_id
  137          << "\n"
  138          << "robot_name="
  139          << (
  140              robot_name.empty()
  141                  ? "<default>"
  142                  : robot_name)
  143          << "\n"
  144          << "execute="
  145          << execute
  146          << "\n"
  147          << "low_level_publishers=0\n"
  148          << "joint_ctrl_used=false\n"
  149          << "custom_controller=false\n"
  150          << "============================================================"
  151          << std::endl;
  152  
  153      booster::robot::ChannelFactory::Instance()->Init(
  154          domain_id,
  155          interface);
  156  
  157      booster::robot::b1::B1LocoClient client;
  158  
  159      if (robot_name.empty())
  160      {
  161          client.Init();
  162      }
  163      else
  164      {
  165          client.Init(robot_name);
  166      }
  167  
  168      std::cout
  169          << "Waiting for Loco service..."
  170          << std::endl;
  171  
  172      if (!client.WaitForService(3000))
  173      {
  174          std::cout
  175              << "[REAL TEST NOT READY] "
  176              << "B1LocoClient service unavailable"
  177              << std::endl;
  178  
  179          return 2;
  180      }
  181  
  182      std::cout
  183          << "[PASS] B1LocoClient service available"
  184          << std::endl;
  185  
  186      PrintStatus(
  187          client,
  188          "before");
  189  
  190      if (!execute)
  191      {
  192          std::cout
  193              << "============================================================"
  194              << std::endl;
  195  
  196          std::cout
  197              << "[PASS] REAL DRY-RUN"
  198              << std::endl;
  199  
  200          std::cout
  201              << "Commands sent=0"
  202              << std::endl;
  203  
  204          std::cout
  205              << "To physically test standing:"
  206              << std::endl;
  207  
  208          std::cout
  209              << "rerun with --execute"
  210              << std::endl;
  211  
  212          return 0;
  213      }
  214  
  215      std::cout
  216          << "============================================================"
  217          << std::endl;
  218  
  219      std::cout
  220          << " EXECUTING PHYSICAL POSTURE COMMANDS"
  221          << std::endl;
  222  
  223      std::cout
  224          << "============================================================"
  225          << std::endl;
  226  
  227      std::cout
  228          << "Step 1: ChangeMode(kPrepare)"
  229          << std::endl;
  230  
  231      const int32_t prepare_rc =
  232          client.ChangeMode(
  233              booster::robot::RobotMode::kPrepare);
  234  
  235      std::cout
  236          << "prepare_rpc_code="
  237          << prepare_rc
  238          << std::endl;
  239  
  240      if (
  241          prepare_rc !=
  242          booster::robot::kRpcStatusCodeSuccess)
  243      {
  244          std::cerr
  245              << "[FAIL] ChangeMode(kPrepare)"
  246              << std::endl;
  247  
  248          return 3;
  249      }
  250  
  251      std::this_thread::sleep_for(
  252          std::chrono::seconds(2));
  253  
  254      PrintStatus(
  255          client,
  256          "after_prepare");
  257  
  258      std::cout
  259          << "Step 2: GetUp()"
  260          << std::endl;
  261  
  262      const int32_t get_up_rc =
  263          client.GetUp();
  264  
  265      std::cout
  266          << "get_up_rpc_code="
  267          << get_up_rc
  268          << std::endl;
  269  
  270      if (
  271          get_up_rc !=
  272          booster::robot::kRpcStatusCodeSuccess)
  273      {
  274          std::cerr
  275              << "[FAIL] GetUp()"
  276              << std::endl;
  277  
  278          return 4;
  279      }
  280  
  281      std::this_thread::sleep_for(
  282          std::chrono::seconds(6));
  283  
  284      PrintStatus(
  285          client,
  286          "after_get_up");
  287  
  288      std::cout
  289          << "low_level_publishers=0"
  290          << std::endl;
  291  
  292      std::cout
  293          << "joint_ctrl_used=false"
  294          << std::endl;
  295  
  296      std::cout
  297          << "[PASS] Prepare command accepted"
  298          << std::endl;
  299  
  300      std::cout
  301          << "[PASS] GetUp command accepted"
  302          << std::endl;
  303  
  304      std::cout
  305          << "[PASS] Section 12 real posture command path"
  306          << std::endl;
  307  
  308      return 0;
  309  }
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
| 13 | void PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 14 | booster::robot::b1::B1LocoClient& client, | Statement / continuation | Contributes booster::robot::b1::B1LocoClient& client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | const std::string& prefix) | Statement / continuation | Contributes const std::string& prefix) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | booster::robot::b1::GetStatusResponse status; | Statement / continuation | Contributes booster::robot::b1::GetStatusResponse status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | const int32_t mode_rc = | Statement / continuation | Contributes const int32_t mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | client.GetMode(mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const int32_t status_rc = | Statement / continuation | Contributes const int32_t status_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | client.GetStatus(status); | Call, signature or argument list | Uses client.GetStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetStatus |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; ".get_mode_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".get_mode_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | &lt;&lt; mode_rc | JSX or markup | Contributes &lt;&lt; mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | mode_rc == | Statement / continuation | Contributes mode_rc == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | booster::robot::kRpcStatusCodeSuccess) | Statement / continuation | Contributes booster::robot::kRpcStatusCodeSuccess) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; ".mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; static_cast&lt;int&gt;(mode.mode_) | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 40 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; ".get_status_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".get_status_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;&lt; status_rc | JSX or markup | Contributes &lt;&lt; status_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | status_rc == | Statement / continuation | Contributes status_rc == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | booster::robot::kRpcStatusCodeSuccess) | Statement / continuation | Contributes booster::robot::kRpcStatusCodeSuccess) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;&lt; ".current_mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".current_mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 57 | status.current_mode_) | Statement / continuation | Contributes status.current_mode_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; ".body_control=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".body_control=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 64 | status.current_body_control_) | Statement / continuation | Contributes status.current_body_control_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; ".action_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".action_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | &lt;&lt; status.current_actions_.size() | Call, signature or argument list | Uses status.current_actions_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status.current_actions_.size |
| 71 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 78 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | char** argv) | Statement / continuation | Contributes char** argv) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [robot_name] [--execute]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [robot_name] [--execute]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | &lt;&lt; "Default mode:\\n" | JSX or markup | Contributes &lt;&lt; "Default mode:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "  READ-ONLY service/status verification\\n\\n" | JSX or markup | Contributes &lt;&lt; " READ-ONLY service/status verification\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | &lt;&lt; "Physical command mode:\\n" | JSX or markup | Contributes &lt;&lt; "Physical command mode:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; "  add --execute\\n"; | JSX or markup | Contributes &lt;&lt; " add --execute\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | if (argc &gt;= 3) | Branch, loop or handler | Controls the following block with if (argc &gt;= 3). | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | domain_id = | Statement / continuation | Contributes domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | std::atoi(argv[2]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | std::string robot_name; | Statement / continuation | Contributes std::string robot_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | for (int i = 3; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 3; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | if (arg == "--execute") | Branch, loop or handler | Controls the following block with if (arg == "--execute"). | Can change which calls and state updates execute. | Enclosing implementation |
| 119 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 123 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | robot_name = arg; | Assignment / declaration | Sets or initializes state with robot_name = arg;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; " BOOSTER T2 REAL POSTURE PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL POSTURE PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 133 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; "robot_name=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_name=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 139 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | robot_name.empty() | Call, signature or argument list | Uses robot_name.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot_name.empty |
| 141 | ? "&lt;default&gt;" | Statement / continuation | Contributes ? "&lt;default&gt;" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | : robot_name) | Statement / continuation | Contributes : robot_name) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; "execute=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 145 | &lt;&lt; execute | JSX or markup | Contributes &lt;&lt; execute to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | &lt;&lt; "low_level_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 | &lt;&lt; "custom_controller=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_controller=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 150 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 154 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | if (robot_name.empty()) | Branch, loop or handler | Controls the following block with if (robot_name.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 160 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 162 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | client.Init(robot_name); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | &lt;&lt; "Waiting for Loco service..." | JSX or markup | Contributes &lt;&lt; "Waiting for Loco service..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 177 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 180 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 187 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | "before"); | Statement / continuation | Contributes "before"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 191 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | &lt;&lt; "[PASS] REAL DRY-RUN" | JSX or markup | Contributes &lt;&lt; "[PASS] REAL DRY-RUN" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | &lt;&lt; "Commands sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "Commands sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | &lt;&lt; "To physically test standing:" | JSX or markup | Contributes &lt;&lt; "To physically test standing:" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | &lt;&lt; "rerun with --execute" | JSX or markup | Contributes &lt;&lt; "rerun with --execute" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 213 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 217 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | &lt;&lt; " EXECUTING PHYSICAL POSTURE COMMANDS" | JSX or markup | Contributes &lt;&lt; " EXECUTING PHYSICAL POSTURE COMMANDS" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 225 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | &lt;&lt; "Step 1: ChangeMode(kPrepare)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 229 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | const int32_t prepare_rc = | Statement / continuation | Contributes const int32_t prepare_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 233 | booster::robot::RobotMode::kPrepare); | Statement / continuation | Contributes booster::robot::RobotMode::kPrepare); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | &lt;&lt; "prepare_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "prepare_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 237 | &lt;&lt; prepare_rc | JSX or markup | Contributes &lt;&lt; prepare_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 238 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 241 | prepare_rc != | Statement / continuation | Contributes prepare_rc != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | booster::robot::kRpcStatusCodeSuccess) | Statement / continuation | Contributes booster::robot::kRpcStatusCodeSuccess) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | &lt;&lt; "[FAIL] ChangeMode(kPrepare)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 246 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 249 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 252 | std::chrono::seconds(2)); | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 255 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | "after_prepare"); | Statement / continuation | Contributes "after_prepare"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | &lt;&lt; "Step 2: GetUp()" | Call, signature or argument list | Uses GetUp in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GetUp |
| 260 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | const int32_t get_up_rc = | Statement / continuation | Contributes const int32_t get_up_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | client.GetUp(); | Call, signature or argument list | Uses client.GetUp in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetUp |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | &lt;&lt; "get_up_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "get_up_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 267 | &lt;&lt; get_up_rc | JSX or markup | Contributes &lt;&lt; get_up_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 268 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 271 | get_up_rc != | Statement / continuation | Contributes get_up_rc != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | booster::robot::kRpcStatusCodeSuccess) | Statement / continuation | Contributes booster::robot::kRpcStatusCodeSuccess) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | &lt;&lt; "[FAIL] GetUp()" | Call, signature or argument list | Uses GetUp in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GetUp |
| 276 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 279 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 282 | std::chrono::seconds(6)); | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 285 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | "after_get_up"); | Statement / continuation | Contributes "after_get_up"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | &lt;&lt; "low_level_publishers=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 290 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | &lt;&lt; "joint_ctrl_used=false" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 294 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | &lt;&lt; "[PASS] Prepare command accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] Prepare command accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 298 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | &lt;&lt; "[PASS] GetUp command accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] GetUp command accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 302 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | &lt;&lt; "[PASS] Section 12 real posture command path" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 12 real posture command path" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 306 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 309 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-c026651312c85f"></a>

#### 10.1211 Booster_T2/tools/booster_real_readonly_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 523 lines.
- Role booster real readonly probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <atomic>
    2  #include <chrono>
    3  #include <cstdlib>
    4  #include <iostream>
    5  #include <string>
    6  #include <thread>
    7  
    8  #include <booster/robot/channel/channel_factory.hpp>
    9  #include <booster/robot/channel/channel_subscriber.hpp>
   10  
   11  #include <booster/idl/b1/LowState.h>
   12  #include <booster/idl/b1/BatteryState.h>
   13  #include <booster/idl/b1/Odometer.h>
   14  
   15  #include <booster/robot/b1/b1_api_const.hpp>
   16  
   17  using booster::robot::ChannelFactory;
   18  using booster::robot::ChannelSubscriber;
   19  
   20  using booster_interface::msg::LowState;
   21  using booster_interface::msg::BatteryState;
   22  using booster_interface::msg::Odometer;
   23  
   24  namespace {
   25  
   26  std::atomic<uint64_t> g_low_state_count{0};
   27  std::atomic<uint64_t> g_battery_count{0};
   28  std::atomic<uint64_t> g_odometry_count{0};
   29  
   30  std::atomic<bool> g_low_state_valid{false};
   31  std::atomic<bool> g_battery_valid{false};
   32  std::atomic<bool> g_odometry_valid{false};
   33  
   34  void LowStateHandler(const void* msg)
   35  {
   36      if (msg == nullptr)
   37      {
   38          return;
   39      }
   40  
   41      const auto* state =
   42          static_cast<const LowState*>(msg);
   43  
   44      ++g_low_state_count;
   45  
   46      /*
   47       * A received LowState itself is already evidence
   48       * that the Booster DDS data path is active.
   49       *
   50       * We additionally touch the fields used by the
   51       * official SDK example so type compatibility is
   52       * validated at compile/runtime.
   53       */
   54  
   55      const auto serial_count =
   56          state->motor_state_serial().size();
   57  
   58      const auto parallel_count =
   59          state->motor_state_parallel().size();
   60  
   61      const auto& imu =
   62          state->imu_state();
   63  
   64      const auto& rpy =
   65          imu.rpy();
   66  
   67      const auto& gyro =
   68          imu.gyro();
   69  
   70      const auto& acc =
   71          imu.acc();
   72  
   73      (void)serial_count;
   74      (void)parallel_count;
   75      (void)rpy;
   76      (void)gyro;
   77      (void)acc;
   78  
   79      g_low_state_valid = true;
   80  }
   81  
   82  void BatteryHandler(const void* msg)
   83  {
   84      if (msg == nullptr)
   85      {
   86          return;
   87      }
   88  
   89      const auto* battery =
   90          static_cast<const BatteryState*>(msg);
   91  
   92      ++g_battery_count;
   93  
   94      const auto voltage =
   95          battery->voltage();
   96  
   97      const auto current =
   98          battery->current();
   99  
  100      const auto soc =
  101          battery->soc();
  102  
  103      const auto average_voltage =
  104          battery->average_voltage();
  105  
  106      (void)voltage;
  107      (void)current;
  108      (void)soc;
  109      (void)average_voltage;
  110  
  111      g_battery_valid = true;
  112  }
  113  
  114  void OdometerHandler(const void* msg)
  115  {
  116      if (msg == nullptr)
  117      {
  118          return;
  119      }
  120  
  121      const auto* odom =
  122          static_cast<const Odometer*>(msg);
  123  
  124      ++g_odometry_count;
  125  
  126      const auto x =
  127          odom->x();
  128  
  129      const auto y =
  130          odom->y();
  131  
  132      const auto theta =
  133          odom->theta();
  134  
  135      (void)x;
  136      (void)y;
  137      (void)theta;
  138  
  139      g_odometry_valid = true;
  140  }
  141  
  142  void PrintUsage(const char* executable)
  143  {
  144      std::cout
  145          << "Usage:\n"
  146          << "  "
  147          << executable
  148          << " <network_interface> [domain_id] [duration_seconds]\n\n"
  149  
  150          << "Example:\n"
  151          << "  "
  152          << executable
  153          << " eth0 0 10\n";
  154  }
  155  
  156  }  // namespace
  157  
  158  int main(int argc, char** argv)
  159  {
  160      if (argc < 2)
  161      {
  162          PrintUsage(argv[0]);
  163  
  164          return 1;
  165      }
  166  
  167      const std::string network_interface =
  168          argv[1];
  169  
  170      int domain_id = 0;
  171  
  172      if (argc >= 3)
  173      {
  174          domain_id =
  175              std::atoi(argv[2]);
  176      }
  177  
  178      int duration_seconds = 10;
  179  
  180      if (argc >= 4)
  181      {
  182          duration_seconds =
  183              std::atoi(argv[3]);
  184      }
  185  
  186      if (network_interface.empty())
  187      {
  188          std::cerr
  189              << "[FAIL] network interface is empty"
  190              << std::endl;
  191  
  192          return 1;
  193      }
  194  
  195      if (duration_seconds <= 0)
  196      {
  197          std::cerr
  198              << "[FAIL] duration must be > 0"
  199              << std::endl;
  200  
  201          return 1;
  202      }
  203  
  204      std::cout
  205          << "============================================================\n"
  206          << " BOOSTER T2 REAL READ-ONLY DDS PROBE\n"
  207          << "============================================================\n"
  208          << "network_interface="
  209          << network_interface
  210          << "\n"
  211          << "domain_id="
  212          << domain_id
  213          << "\n"
  214          << "duration_seconds="
  215          << duration_seconds
  216          << "\n"
  217          << "commands_enabled=false\n"
  218          << "publishers_created=0\n"
  219          << "============================================================"
  220          << std::endl;
  221  
  222      /*
  223       * --------------------------------------------------------
  224       * 06-08
  225       * REAL CHANNEL FACTORY INITIALIZATION
  226       * --------------------------------------------------------
  227       */
  228  
  229      std::cout
  230          << "[06-08] Initializing Booster DDS..."
  231          << std::endl;
  232  
  233      ChannelFactory::Instance()->Init(
  234          domain_id,
  235          network_interface);
  236  
  237      std::cout
  238          << "[06-08] ChannelFactory Init() returned"
  239          << std::endl;
  240  
  241      /*
  242       * --------------------------------------------------------
  243       * READ-ONLY SUBSCRIBERS
  244       * --------------------------------------------------------
  245       *
  246       * Exact channels/types come from the installed Booster SDK.
  247       *
  248       * No ChannelPublisher is created anywhere in this program.
  249       */
  250  
  251      ChannelSubscriber<LowState> low_state_subscriber(
  252          "rt/low_state",
  253          LowStateHandler);
  254  
  255      ChannelSubscriber<BatteryState> battery_subscriber(
  256          "rt/battery_state",
  257          BatteryHandler);
  258  
  259      ChannelSubscriber<Odometer> odometry_subscriber(
  260          booster::robot::b1::kTopicOdometerState,
  261          OdometerHandler);
  262  
  263      low_state_subscriber.InitChannel();
  264  
  265      battery_subscriber.InitChannel();
  266  
  267      odometry_subscriber.InitChannel();
  268  
  269      std::cout
  270          << "[06-09] Subscribers initialized"
  271          << std::endl;
  272  
  273      /*
  274       * Give DDS some time to discover matching writers.
  275       */
  276  
  277      std::this_thread::sleep_for(
  278          std::chrono::seconds(1));
  279  
  280      const auto low_writers =
  281          low_state_subscriber.GetMatchedPublicationsCount();
  282  
  283      const auto battery_writers =
  284          battery_subscriber.GetMatchedPublicationsCount();
  285  
  286      const auto odom_writers =
  287          odometry_subscriber.GetMatchedPublicationsCount();
  288  
  289      std::cout
  290          << "matched.low_state="
  291          << low_writers
  292          << std::endl;
  293  
  294      std::cout
  295          << "matched.battery="
  296          << battery_writers
  297          << std::endl;
  298  
  299      std::cout
  300          << "matched.odometry="
  301          << odom_writers
  302          << std::endl;
  303  
  304      /*
  305       * --------------------------------------------------------
  306       * 06-10
  307       * DDS DATA VERIFICATION WINDOW
  308       * --------------------------------------------------------
  309       */
  310  
  311      std::cout
  312          << "[06-10] Collecting read-only state..."
  313          << std::endl;
  314  
  315      const auto start =
  316          std::chrono::steady_clock::now();
  317  
  318      std::this_thread::sleep_for(
  319          std::chrono::seconds(
  320              duration_seconds));
  321  
  322      const auto end =
  323          std::chrono::steady_clock::now();
  324  
  325      const double elapsed =
  326          std::chrono::duration<double>(
  327              end - start).count();
  328  
  329      const auto low_count =
  330          g_low_state_count.load();
  331  
  332      const auto battery_count =
  333          g_battery_count.load();
  334  
  335      const auto odom_count =
  336          g_odometry_count.load();
  337  
  338      const double low_rate =
  339          elapsed > 0.0
  340              ? static_cast<double>(low_count) / elapsed
  341              : 0.0;
  342  
  343      const double battery_rate =
  344          elapsed > 0.0
  345              ? static_cast<double>(battery_count) / elapsed
  346              : 0.0;
  347  
  348      const double odom_rate =
  349          elapsed > 0.0
  350              ? static_cast<double>(odom_count) / elapsed
  351              : 0.0;
  352  
  353      std::cout
  354          << "============================================================"
  355          << std::endl;
  356  
  357      std::cout
  358          << "06-10 DDS VERIFICATION"
  359          << std::endl;
  360  
  361      std::cout
  362          << "============================================================"
  363          << std::endl;
  364  
  365      std::cout
  366          << "low_state.count="
  367          << low_count
  368          << std::endl;
  369  
  370      std::cout
  371          << "low_state.rate_hz="
  372          << low_rate
  373          << std::endl;
  374  
  375      std::cout
  376          << "low_state.valid="
  377          << g_low_state_valid.load()
  378          << std::endl;
  379  
  380      std::cout
  381          << "battery.count="
  382          << battery_count
  383          << std::endl;
  384  
  385      std::cout
  386          << "battery.rate_hz="
  387          << battery_rate
  388          << std::endl;
  389  
  390      std::cout
  391          << "battery.valid="
  392          << g_battery_valid.load()
  393          << std::endl;
  394  
  395      std::cout
  396          << "odometry.count="
  397          << odom_count
  398          << std::endl;
  399  
  400      std::cout
  401          << "odometry.rate_hz="
  402          << odom_rate
  403          << std::endl;
  404  
  405      std::cout
  406          << "odometry.valid="
  407          << g_odometry_valid.load()
  408          << std::endl;
  409  
  410      /*
  411       * --------------------------------------------------------
  412       * 06-11
  413       * DISCOVERY ACCEPTANCE
  414       * --------------------------------------------------------
  415       */
  416  
  417      const bool any_writer =
  418          low_writers > 0 ||
  419          battery_writers > 0 ||
  420          odom_writers > 0;
  421  
  422      const bool low_received =
  423          low_count > 0 &&
  424          g_low_state_valid.load();
  425  
  426      const bool robot_discovered =
  427          any_writer &&
  428          low_received;
  429  
  430      std::cout
  431          << "============================================================"
  432          << std::endl;
  433  
  434      std::cout
  435          << "06-11 DISCOVERY ACCEPTANCE"
  436          << std::endl;
  437  
  438      std::cout
  439          << "============================================================"
  440          << std::endl;
  441  
  442      std::cout
  443          << "dds_writer_detected="
  444          << any_writer
  445          << std::endl;
  446  
  447      std::cout
  448          << "low_state_received="
  449          << low_received
  450          << std::endl;
  451  
  452      std::cout
  453          << "robot_discovered="
  454          << robot_discovered
  455          << std::endl;
  456  
  457      std::cout
  458          << "commands_enabled=false"
  459          << std::endl;
  460  
  461      std::cout
  462          << "command_publishers=0"
  463          << std::endl;
  464  
  465      /*
  466       * Close only readers created by this process.
  467       */
  468  
  469      low_state_subscriber.CloseChannel();
  470  
  471      battery_subscriber.CloseChannel();
  472  
  473      odometry_subscriber.CloseChannel();
  474  
  475      if (!robot_discovered)
  476      {
  477          std::cerr
  478              << "[FAIL] Booster T2 was not discovered"
  479              << std::endl;
  480  
  481          return 2;
  482      }
  483  
  484      std::cout
  485          << "[PASS] Real Booster DDS communication"
  486          << std::endl;
  487  
  488      std::cout
  489          << "[PASS] LowState received"
  490          << std::endl;
  491  
  492      if (g_battery_valid.load())
  493      {
  494          std::cout
  495              << "[PASS] BatteryState received"
  496              << std::endl;
  497      }
  498      else
  499      {
  500          std::cout
  501              << "[WARN] BatteryState not received"
  502              << std::endl;
  503      }
  504  
  505      if (g_odometry_valid.load())
  506      {
  507          std::cout
  508              << "[PASS] Odometer received"
  509              << std::endl;
  510      }
  511      else
  512      {
  513          std::cout
  514              << "[WARN] Odometer not received"
  515              << std::endl;
  516      }
  517  
  518      std::cout
  519          << "[PASS] Section 06 real discovery acceptance"
  520          << std::endl;
  521  
  522      return 0;
  523  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;atomic&gt; | Preprocessor directive | Applies #include &lt;atomic&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;cstdlib&gt; | Preprocessor directive | Applies #include &lt;cstdlib&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | #include &lt;booster/idl/b1/LowState.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/LowState.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 | #include &lt;booster/idl/b1/BatteryState.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/BatteryState.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 | #include &lt;booster/idl/b1/Odometer.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/Odometer.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | using booster::robot::ChannelFactory; | Type, namespace or function declaration | Introduces using booster::robot::ChannelFactory;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 18 | using booster::robot::ChannelSubscriber; | Type, namespace or function declaration | Introduces using booster::robot::ChannelSubscriber;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | using booster_interface::msg::LowState; | Type, namespace or function declaration | Introduces using booster_interface::msg::LowState;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | using booster_interface::msg::BatteryState; | Type, namespace or function declaration | Introduces using booster_interface::msg::BatteryState;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | using booster_interface::msg::Odometer; | Type, namespace or function declaration | Introduces using booster_interface::msg::Odometer;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::atomic&lt;uint64_t&gt; g_low_state_count{0}; | Statement / continuation | Contributes std::atomic&lt;uint64_t&gt; g_low_state_count{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | std::atomic&lt;uint64_t&gt; g_battery_count{0}; | Statement / continuation | Contributes std::atomic&lt;uint64_t&gt; g_battery_count{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | std::atomic&lt;uint64_t&gt; g_odometry_count{0}; | Statement / continuation | Contributes std::atomic&lt;uint64_t&gt; g_odometry_count{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | std::atomic&lt;bool&gt; g_low_state_valid{false}; | Statement / continuation | Contributes std::atomic&lt;bool&gt; g_low_state_valid{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | std::atomic&lt;bool&gt; g_battery_valid{false}; | Statement / continuation | Contributes std::atomic&lt;bool&gt; g_battery_valid{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | std::atomic&lt;bool&gt; g_odometry_valid{false}; | Statement / continuation | Contributes std::atomic&lt;bool&gt; g_odometry_valid{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | void LowStateHandler(const void* msg) | Call, signature or argument list | Uses LowStateHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowStateHandler |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | if (msg == nullptr) | Branch, loop or handler | Controls the following block with if (msg == nullptr). | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | const auto* state = | Statement / continuation | Contributes const auto* state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | static_cast&lt;const LowState*&gt;(msg); | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | ++g_low_state_count; | Statement / continuation | Contributes ++g_low_state_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | * A received LowState itself is already evidence | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | * that the Booster DDS data path is active. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | * We additionally touch the fields used by the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | * official SDK example so type compatibility is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | * validated at compile/runtime. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | const auto serial_count = | Statement / continuation | Contributes const auto serial_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | state-&gt;motor_state_serial().size(); | Call, signature or argument list | Uses &gt;motor_state_serial in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;motor_state_serial |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | const auto parallel_count = | Statement / continuation | Contributes const auto parallel_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | state-&gt;motor_state_parallel().size(); | Call, signature or argument list | Uses &gt;motor_state_parallel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;motor_state_parallel |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | const auto& imu = | Statement / continuation | Contributes const auto& imu = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | state-&gt;imu_state(); | Call, signature or argument list | Uses &gt;imu_state in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;imu_state |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | const auto& rpy = | Statement / continuation | Contributes const auto& rpy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | imu.rpy(); | Call, signature or argument list | Uses imu.rpy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.rpy |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | const auto& gyro = | Statement / continuation | Contributes const auto& gyro = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | imu.gyro(); | Call, signature or argument list | Uses imu.gyro in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.gyro |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | const auto& acc = | Statement / continuation | Contributes const auto& acc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | imu.acc(); | Call, signature or argument list | Uses imu.acc in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imu.acc |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | (void)serial_count; | Statement / continuation | Contributes (void)serial_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | (void)parallel_count; | Statement / continuation | Contributes (void)parallel_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | (void)rpy; | Statement / continuation | Contributes (void)rpy; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | (void)gyro; | Statement / continuation | Contributes (void)gyro; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | (void)acc; | Statement / continuation | Contributes (void)acc; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | g_low_state_valid = true; | Assignment / declaration | Sets or initializes state with g_low_state_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | void BatteryHandler(const void* msg) | Call, signature or argument list | Uses BatteryHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BatteryHandler |
| 83 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | if (msg == nullptr) | Branch, loop or handler | Controls the following block with if (msg == nullptr). | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | const auto* battery = | Statement / continuation | Contributes const auto* battery = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | static_cast&lt;const BatteryState*&gt;(msg); | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | ++g_battery_count; | Statement / continuation | Contributes ++g_battery_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | const auto voltage = | Statement / continuation | Contributes const auto voltage = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | battery-&gt;voltage(); | Call, signature or argument list | Uses &gt;voltage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;voltage |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | const auto current = | Statement / continuation | Contributes const auto current = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | battery-&gt;current(); | Call, signature or argument list | Uses &gt;current in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;current |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | const auto soc = | Statement / continuation | Contributes const auto soc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | battery-&gt;soc(); | Call, signature or argument list | Uses &gt;soc in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;soc |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | const auto average_voltage = | Statement / continuation | Contributes const auto average_voltage = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | battery-&gt;average_voltage(); | Call, signature or argument list | Uses &gt;average_voltage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;average_voltage |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | (void)voltage; | Statement / continuation | Contributes (void)voltage; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | (void)current; | Statement / continuation | Contributes (void)current; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | (void)soc; | Statement / continuation | Contributes (void)soc; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | (void)average_voltage; | Statement / continuation | Contributes (void)average_voltage; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | g_battery_valid = true; | Assignment / declaration | Sets or initializes state with g_battery_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | void OdometerHandler(const void* msg) | Call, signature or argument list | Uses OdometerHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometerHandler |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | if (msg == nullptr) | Branch, loop or handler | Controls the following block with if (msg == nullptr). | Can change which calls and state updates execute. | Enclosing implementation |
| 117 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | const auto* odom = | Statement / continuation | Contributes const auto* odom = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | static_cast&lt;const Odometer*&gt;(msg); | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | ++g_odometry_count; | Statement / continuation | Contributes ++g_odometry_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | const auto x = | Statement / continuation | Contributes const auto x = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | odom-&gt;x(); | Call, signature or argument list | Uses &gt;x in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;x |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | const auto y = | Statement / continuation | Contributes const auto y = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | odom-&gt;y(); | Call, signature or argument list | Uses &gt;y in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;y |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | const auto theta = | Statement / continuation | Contributes const auto theta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | odom-&gt;theta(); | Call, signature or argument list | Uses &gt;theta in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;theta |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | (void)x; | Statement / continuation | Contributes (void)x; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | (void)y; | Statement / continuation | Contributes (void)y; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | (void)theta; | Statement / continuation | Contributes (void)theta; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | g_odometry_valid = true; | Assignment / declaration | Sets or initializes state with g_odometry_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 140 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | void PrintUsage(const char* executable) | Call, signature or argument list | Uses PrintUsage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintUsage |
| 143 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | &lt;&lt; executable | JSX or markup | Contributes &lt;&lt; executable to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [duration_seconds]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [duration_seconds]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | &lt;&lt; "Example:\\n" | JSX or markup | Contributes &lt;&lt; "Example:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; executable | JSX or markup | Contributes &lt;&lt; executable to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; " eth0 0 10\\n"; | JSX or markup | Contributes &lt;&lt; " eth0 0 10\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 159 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | PrintUsage(argv[0]); | Call, signature or argument list | Uses PrintUsage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintUsage |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | const std::string network_interface = | Statement / continuation | Contributes const std::string network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | if (argc &gt;= 3) | Branch, loop or handler | Controls the following block with if (argc &gt;= 3). | Can change which calls and state updates execute. | Enclosing implementation |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | domain_id = | Statement / continuation | Contributes domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | std::atoi(argv[2]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 176 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | int duration_seconds = 10; | Assignment / declaration | Sets or initializes state with int duration_seconds = 10;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | if (argc &gt;= 4) | Branch, loop or handler | Controls the following block with if (argc &gt;= 4). | Can change which calls and state updates execute. | Enclosing implementation |
| 181 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | duration_seconds = | Statement / continuation | Contributes duration_seconds = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | std::atoi(argv[3]); | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | if (network_interface.empty()) | Branch, loop or handler | Controls the following block with if (network_interface.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 187 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | &lt;&lt; "[FAIL] network interface is empty" | JSX or markup | Contributes &lt;&lt; "[FAIL] network interface is empty" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | if (duration_seconds &lt;= 0) | Branch, loop or handler | Controls the following block with if (duration_seconds &lt;= 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 196 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | &lt;&lt; "[FAIL] duration must be &gt; 0" | JSX or markup | Contributes &lt;&lt; "[FAIL] duration must be &gt; 0" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 202 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 | &lt;&lt; " BOOSTER T2 REAL READ-ONLY DDS PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL READ-ONLY DDS PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 | &lt;&lt; "network_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "network_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 209 | &lt;&lt; network_interface | JSX or markup | Contributes &lt;&lt; network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 211 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 214 | &lt;&lt; "duration_seconds=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_seconds=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 215 | &lt;&lt; duration_seconds | JSX or markup | Contributes &lt;&lt; duration_seconds to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 216 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 217 | &lt;&lt; "commands_enabled=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_enabled=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 218 | &lt;&lt; "publishers_created=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 219 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 223 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 224 | * 06-08 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 225 | * REAL CHANNEL FACTORY INITIALIZATION | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 226 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | &lt;&lt; "[06-08] Initializing Booster DDS..." | JSX or markup | Contributes &lt;&lt; "[06-08] Initializing Booster DDS..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChannelFactory::Instance |
| 234 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | network_interface); | Statement / continuation | Contributes network_interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | &lt;&lt; "[06-08] ChannelFactory Init() returned" | Call, signature or argument list | Uses Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Init |
| 239 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 242 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 243 | * READ-ONLY SUBSCRIBERS | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 244 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 245 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | * Exact channels/types come from the installed Booster SDK. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 247 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | * No ChannelPublisher is created anywhere in this program. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | ChannelSubscriber&lt;LowState&gt; low_state_subscriber( | Call, signature or argument list | Uses low_state_subscriber in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | low_state_subscriber |
| 252 | "rt/low_state", | Statement / continuation | Contributes "rt/low_state", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | LowStateHandler); | Statement / continuation | Contributes LowStateHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | ChannelSubscriber&lt;BatteryState&gt; battery_subscriber( | Call, signature or argument list | Uses battery_subscriber in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | battery_subscriber |
| 256 | "rt/battery_state", | Statement / continuation | Contributes "rt/battery_state", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | BatteryHandler); | Statement / continuation | Contributes BatteryHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | ChannelSubscriber&lt;Odometer&gt; odometry_subscriber( | Call, signature or argument list | Uses odometry_subscriber in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | odometry_subscriber |
| 260 | booster::robot::b1::kTopicOdometerState, | Statement / continuation | Contributes booster::robot::b1::kTopicOdometerState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | OdometerHandler); | Statement / continuation | Contributes OdometerHandler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | low_state_subscriber.InitChannel(); | Call, signature or argument list | Uses low_state_subscriber.InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | low_state_subscriber.InitChannel |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | battery_subscriber.InitChannel(); | Call, signature or argument list | Uses battery_subscriber.InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | battery_subscriber.InitChannel |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | odometry_subscriber.InitChannel(); | Call, signature or argument list | Uses odometry_subscriber.InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | odometry_subscriber.InitChannel |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | &lt;&lt; "[06-09] Subscribers initialized" | JSX or markup | Contributes &lt;&lt; "[06-09] Subscribers initialized" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 271 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 274 | * Give DDS some time to discover matching writers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 278 | std::chrono::seconds(1)); | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | const auto low_writers = | Statement / continuation | Contributes const auto low_writers = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | low_state_subscriber.GetMatchedPublicationsCount(); | Call, signature or argument list | Uses low_state_subscriber.GetMatchedPublicationsCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | low_state_subscriber.GetMatchedPublicationsCount |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | const auto battery_writers = | Statement / continuation | Contributes const auto battery_writers = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | battery_subscriber.GetMatchedPublicationsCount(); | Call, signature or argument list | Uses battery_subscriber.GetMatchedPublicationsCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | battery_subscriber.GetMatchedPublicationsCount |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | const auto odom_writers = | Statement / continuation | Contributes const auto odom_writers = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | odometry_subscriber.GetMatchedPublicationsCount(); | Call, signature or argument list | Uses odometry_subscriber.GetMatchedPublicationsCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | odometry_subscriber.GetMatchedPublicationsCount |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | &lt;&lt; "matched.low_state=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "matched.low_state=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 291 | &lt;&lt; low_writers | JSX or markup | Contributes &lt;&lt; low_writers to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 292 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | &lt;&lt; "matched.battery=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "matched.battery=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 296 | &lt;&lt; battery_writers | JSX or markup | Contributes &lt;&lt; battery_writers to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 297 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | &lt;&lt; "matched.odometry=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "matched.odometry=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 301 | &lt;&lt; odom_writers | JSX or markup | Contributes &lt;&lt; odom_writers to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 302 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 305 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 306 | * 06-10 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 307 | * DDS DATA VERIFICATION WINDOW | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 308 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 309 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | &lt;&lt; "[06-10] Collecting read-only state..." | JSX or markup | Contributes &lt;&lt; "[06-10] Collecting read-only state..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 313 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | const auto start = | Statement / continuation | Contributes const auto start = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 319 | std::chrono::seconds( | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 320 | duration_seconds)); | Statement / continuation | Contributes duration_seconds)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | const auto end = | Statement / continuation | Contributes const auto end = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | const double elapsed = | Statement / continuation | Contributes const double elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 327 | end - start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | const auto low_count = | Statement / continuation | Contributes const auto low_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | g_low_state_count.load(); | Call, signature or argument list | Uses g_low_state_count.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_low_state_count.load |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | const auto battery_count = | Statement / continuation | Contributes const auto battery_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | g_battery_count.load(); | Call, signature or argument list | Uses g_battery_count.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_battery_count.load |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | const auto odom_count = | Statement / continuation | Contributes const auto odom_count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | g_odometry_count.load(); | Call, signature or argument list | Uses g_odometry_count.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_odometry_count.load |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | const double low_rate = | Statement / continuation | Contributes const double low_rate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | elapsed &gt; 0.0 | Statement / continuation | Contributes elapsed &gt; 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | ? static_cast&lt;double&gt;(low_count) / elapsed | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 341 | : 0.0; | Statement / continuation | Contributes : 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | const double battery_rate = | Statement / continuation | Contributes const double battery_rate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | elapsed &gt; 0.0 | Statement / continuation | Contributes elapsed &gt; 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | ? static_cast&lt;double&gt;(battery_count) / elapsed | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 346 | : 0.0; | Statement / continuation | Contributes : 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | const double odom_rate = | Statement / continuation | Contributes const double odom_rate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | elapsed &gt; 0.0 | Statement / continuation | Contributes elapsed &gt; 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | ? static_cast&lt;double&gt;(odom_count) / elapsed | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 351 | : 0.0; | Statement / continuation | Contributes : 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 355 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | &lt;&lt; "06-10 DDS VERIFICATION" | JSX or markup | Contributes &lt;&lt; "06-10 DDS VERIFICATION" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 359 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 363 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 365 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | &lt;&lt; "low_state.count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_state.count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 367 | &lt;&lt; low_count | JSX or markup | Contributes &lt;&lt; low_count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 368 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | &lt;&lt; "low_state.rate_hz=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_state.rate_hz=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 372 | &lt;&lt; low_rate | JSX or markup | Contributes &lt;&lt; low_rate to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 373 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | &lt;&lt; "low_state.valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_state.valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 377 | &lt;&lt; g_low_state_valid.load() | Call, signature or argument list | Uses g_low_state_valid.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_low_state_valid.load |
| 378 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | &lt;&lt; "battery.count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "battery.count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 382 | &lt;&lt; battery_count | JSX or markup | Contributes &lt;&lt; battery_count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 383 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | &lt;&lt; "battery.rate_hz=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "battery.rate_hz=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 387 | &lt;&lt; battery_rate | JSX or markup | Contributes &lt;&lt; battery_rate to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 388 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 389 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 390 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | &lt;&lt; "battery.valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "battery.valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 392 | &lt;&lt; g_battery_valid.load() | Call, signature or argument list | Uses g_battery_valid.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_battery_valid.load |
| 393 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 | &lt;&lt; "odometry.count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "odometry.count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 397 | &lt;&lt; odom_count | JSX or markup | Contributes &lt;&lt; odom_count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 398 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | &lt;&lt; "odometry.rate_hz=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "odometry.rate_hz=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 402 | &lt;&lt; odom_rate | JSX or markup | Contributes &lt;&lt; odom_rate to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 403 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 405 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 406 | &lt;&lt; "odometry.valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "odometry.valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 407 | &lt;&lt; g_odometry_valid.load() | Call, signature or argument list | Uses g_odometry_valid.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_odometry_valid.load |
| 408 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 411 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 412 | * 06-11 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 413 | * DISCOVERY ACCEPTANCE | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 414 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 415 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | const bool any_writer = | Statement / continuation | Contributes const bool any_writer = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 418 | low_writers &gt; 0 \|\| | Statement / continuation | Contributes low_writers &gt; 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 419 | battery_writers &gt; 0 \|\| | Statement / continuation | Contributes battery_writers &gt; 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | odom_writers &gt; 0; | Statement / continuation | Contributes odom_writers &gt; 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | const bool low_received = | Statement / continuation | Contributes const bool low_received = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 | low_count &gt; 0 && | Statement / continuation | Contributes low_count &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 424 | g_low_state_valid.load(); | Call, signature or argument list | Uses g_low_state_valid.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_low_state_valid.load |
| 425 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 426 | const bool robot_discovered = | Statement / continuation | Contributes const bool robot_discovered = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | any_writer && | Statement / continuation | Contributes any_writer && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 428 | low_received; | Statement / continuation | Contributes low_received; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 432 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 433 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 434 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 435 | &lt;&lt; "06-11 DISCOVERY ACCEPTANCE" | JSX or markup | Contributes &lt;&lt; "06-11 DISCOVERY ACCEPTANCE" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 436 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 440 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 441 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 442 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | &lt;&lt; "dds_writer_detected=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "dds_writer_detected=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 444 | &lt;&lt; any_writer | JSX or markup | Contributes &lt;&lt; any_writer to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 445 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 446 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 447 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | &lt;&lt; "low_state_received=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_state_received=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 449 | &lt;&lt; low_received | JSX or markup | Contributes &lt;&lt; low_received to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 450 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 451 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 452 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 453 | &lt;&lt; "robot_discovered=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_discovered=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 454 | &lt;&lt; robot_discovered | JSX or markup | Contributes &lt;&lt; robot_discovered to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 455 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 456 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 457 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 458 | &lt;&lt; "commands_enabled=false" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_enabled=false". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 459 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 462 | &lt;&lt; "command_publishers=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_publishers=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 463 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 464 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 465 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 466 | * Close only readers created by this process. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 467 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 468 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 469 | low_state_subscriber.CloseChannel(); | Call, signature or argument list | Uses low_state_subscriber.CloseChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | low_state_subscriber.CloseChannel |
| 470 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 471 | battery_subscriber.CloseChannel(); | Call, signature or argument list | Uses battery_subscriber.CloseChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | battery_subscriber.CloseChannel |
| 472 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 473 | odometry_subscriber.CloseChannel(); | Call, signature or argument list | Uses odometry_subscriber.CloseChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | odometry_subscriber.CloseChannel |
| 474 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 475 | if (!robot_discovered) | Branch, loop or handler | Controls the following block with if (!robot_discovered). | Can change which calls and state updates execute. | Enclosing implementation |
| 476 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 477 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 478 | &lt;&lt; "[FAIL] Booster T2 was not discovered" | JSX or markup | Contributes &lt;&lt; "[FAIL] Booster T2 was not discovered" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 479 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 480 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 481 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 482 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 483 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 484 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 485 | &lt;&lt; "[PASS] Real Booster DDS communication" | JSX or markup | Contributes &lt;&lt; "[PASS] Real Booster DDS communication" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 486 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 487 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 488 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 489 | &lt;&lt; "[PASS] LowState received" | JSX or markup | Contributes &lt;&lt; "[PASS] LowState received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 490 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 491 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 492 | if (g_battery_valid.load()) | Branch, loop or handler | Controls the following block with if (g_battery_valid.load()). | Can change which calls and state updates execute. | Enclosing implementation |
| 493 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 494 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 495 | &lt;&lt; "[PASS] BatteryState received" | JSX or markup | Contributes &lt;&lt; "[PASS] BatteryState received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 496 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 497 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 498 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 499 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 500 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 501 | &lt;&lt; "[WARN] BatteryState not received" | JSX or markup | Contributes &lt;&lt; "[WARN] BatteryState not received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 502 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 503 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 505 | if (g_odometry_valid.load()) | Branch, loop or handler | Controls the following block with if (g_odometry_valid.load()). | Can change which calls and state updates execute. | Enclosing implementation |
| 506 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 507 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 508 | &lt;&lt; "[PASS] Odometer received" | JSX or markup | Contributes &lt;&lt; "[PASS] Odometer received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 509 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 510 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 511 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 512 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 513 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 514 | &lt;&lt; "[WARN] Odometer not received" | JSX or markup | Contributes &lt;&lt; "[WARN] Odometer not received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 515 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 516 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 517 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 518 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 519 | &lt;&lt; "[PASS] Section 06 real discovery acceptance" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 06 real discovery acceptance" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 520 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 521 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 522 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 523 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

