# Source atlas · Part 88

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_087.md) · [Next part](part_089.md)

<a id="f-fa30a5261530d8"></a>

#### 10.1212 Booster_T2/tools/booster_real_remote_controller_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 455 lines.
- Role booster real remote controller probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
   14  #include <booster/idl/b1/RemoteControllerState.h>
   15  #include <booster/robot/b1/b1_api_const.hpp>
   16  
   17  namespace {
   18  
   19  using booster::robot::ChannelFactory;
   20  using booster::robot::ChannelSubscriber;
   21  using booster_interface::msg::RemoteControllerState;
   22  
   23  constexpr const char* kTopic =
   24      "rt/remote_controller_state";
   25  
   26  std::atomic<bool> g_running{true};
   27  std::atomic<uint64_t> g_count{0};
   28  
   29  std::mutex g_mutex;
   30  
   31  bool g_have_sample = false;
   32  
   33  uint32_t g_event = 0;
   34  
   35  float g_lx = 0.0F;
   36  float g_ly = 0.0F;
   37  float g_rx = 0.0F;
   38  float g_ry = 0.0F;
   39  
   40  bool g_a = false;
   41  bool g_b = false;
   42  bool g_x = false;
   43  bool g_y = false;
   44  
   45  bool g_lb = false;
   46  bool g_rb = false;
   47  bool g_lt = false;
   48  bool g_rt = false;
   49  
   50  bool g_ls = false;
   51  bool g_rs = false;
   52  
   53  bool g_back = false;
   54  bool g_start = false;
   55  
   56  bool g_hat_c = false;
   57  bool g_hat_u = false;
   58  bool g_hat_d = false;
   59  bool g_hat_l = false;
   60  bool g_hat_r = false;
   61  
   62  bool g_hat_lu = false;
   63  bool g_hat_ld = false;
   64  bool g_hat_ru = false;
   65  bool g_hat_rd = false;
   66  
   67  uint8_t g_reserved = 0;
   68  
   69  void SignalHandler(int)
   70  {
   71      g_running = false;
   72  }
   73  
   74  const char* EventName(uint32_t event)
   75  {
   76      switch (event)
   77      {
   78          case booster::robot::b1::RemoteControllerEvent::NONE:
   79              return "NONE";
   80  
   81          case booster::robot::b1::RemoteControllerEvent::AXIS:
   82              return "AXIS";
   83  
   84          case booster::robot::b1::RemoteControllerEvent::HAT:
   85              return "HAT";
   86  
   87          case booster::robot::b1::RemoteControllerEvent::BUTTON_DOWN:
   88              return "BUTTON_DOWN";
   89  
   90          case booster::robot::b1::RemoteControllerEvent::BUTTON_UP:
   91              return "BUTTON_UP";
   92  
   93          case booster::robot::b1::RemoteControllerEvent::REMOVE:
   94              return "REMOVE";
   95  
   96          default:
   97              return "UNKNOWN_EVENT";
   98      }
   99  }
  100  
  101  void Handler(const void* msg)
  102  {
  103      if (msg == nullptr)
  104      {
  105          return;
  106      }
  107  
  108      const auto* s =
  109          static_cast<const RemoteControllerState*>(
  110              msg);
  111  
  112      {
  113          std::lock_guard<std::mutex> lock(
  114              g_mutex);
  115  
  116          g_event = s->event();
  117  
  118          g_lx = s->lx();
  119          g_ly = s->ly();
  120          g_rx = s->rx();
  121          g_ry = s->ry();
  122  
  123          g_a = s->a();
  124          g_b = s->b();
  125          g_x = s->x();
  126          g_y = s->y();
  127  
  128          g_lb = s->lb();
  129          g_rb = s->rb();
  130          g_lt = s->lt();
  131          g_rt = s->rt();
  132  
  133          g_ls = s->ls();
  134          g_rs = s->rs();
  135  
  136          g_back = s->back();
  137          g_start = s->start();
  138  
  139          g_hat_c = s->hat_c();
  140          g_hat_u = s->hat_u();
  141          g_hat_d = s->hat_d();
  142          g_hat_l = s->hat_l();
  143          g_hat_r = s->hat_r();
  144  
  145          g_hat_lu = s->hat_lu();
  146          g_hat_ld = s->hat_ld();
  147          g_hat_ru = s->hat_ru();
  148          g_hat_rd = s->hat_rd();
  149  
  150          g_reserved = s->reserved();
  151  
  152          g_have_sample = true;
  153      }
  154  
  155      ++g_count;
  156  }
  157  
  158  }  // namespace
  159  
  160  int main(int argc, char** argv)
  161  {
  162      if (argc < 2)
  163      {
  164          std::cout
  165              << "Usage: "
  166              << argv[0]
  167              << " <network_interface> [domain_id] [seconds]"
  168              << std::endl;
  169  
  170          return 1;
  171      }
  172  
  173      std::signal(SIGINT, SignalHandler);
  174      std::signal(SIGTERM, SignalHandler);
  175  
  176      const std::string interface =
  177          argv[1];
  178  
  179      int domain_id =
  180          argc >= 3 ? std::atoi(argv[2]) : 0;
  181  
  182      int duration_seconds =
  183          argc >= 4 ? std::atoi(argv[3]) : 10;
  184  
  185      if (
  186          interface.empty() ||
  187          duration_seconds <= 0)
  188      {
  189          return 1;
  190      }
  191  
  192      std::cout
  193          << "============================================================\n"
  194          << " BOOSTER T2 REAL REMOTE CONTROLLER PROBE\n"
  195          << " READ ONLY\n"
  196          << "============================================================\n"
  197          << "topic="
  198          << kTopic
  199          << "\n"
  200          << "interface="
  201          << interface
  202          << "\n"
  203          << "domain_id="
  204          << domain_id
  205          << "\n"
  206          << "publishers_created=0\n"
  207          << "motion_commands_sent=0\n"
  208          << "============================================================"
  209          << std::endl;
  210  
  211      ChannelFactory::Instance()->Init(
  212          domain_id,
  213          interface);
  214  
  215      ChannelSubscriber<RemoteControllerState>
  216          subscriber(
  217              kTopic,
  218              Handler);
  219  
  220      subscriber.InitChannel();
  221  
  222      std::this_thread::sleep_for(
  223          std::chrono::seconds(1));
  224  
  225      auto matched =
  226          subscriber.GetMatchedPublicationsCount();
  227  
  228      std::cout
  229          << "matched_writers="
  230          << matched
  231          << std::endl;
  232  
  233      const auto start =
  234          std::chrono::steady_clock::now();
  235  
  236      while (g_running)
  237      {
  238          const double elapsed =
  239              std::chrono::duration<double>(
  240                  std::chrono::steady_clock::now() -
  241                  start).count();
  242  
  243          if (
  244              elapsed >=
  245              static_cast<double>(duration_seconds))
  246          {
  247              break;
  248          }
  249  
  250          std::this_thread::sleep_for(
  251              std::chrono::milliseconds(100));
  252      }
  253  
  254      const auto end =
  255          std::chrono::steady_clock::now();
  256  
  257      const double elapsed =
  258          std::chrono::duration<double>(
  259              end - start).count();
  260  
  261      const uint64_t count =
  262          g_count.load();
  263  
  264      const double rate =
  265          elapsed > 0.0
  266              ? static_cast<double>(count) / elapsed
  267              : 0.0;
  268  
  269      bool finite = false;
  270      bool axes_in_range = false;
  271  
  272      std::cout
  273          << std::fixed
  274          << std::setprecision(4);
  275  
  276      std::cout
  277          << "message_count="
  278          << count
  279          << std::endl;
  280  
  281      std::cout
  282          << "rate_hz="
  283          << rate
  284          << std::endl;
  285  
  286      std::cout
  287          << "message_received="
  288          << g_have_sample
  289          << std::endl;
  290  
  291      std::cout
  292          << "interrupted="
  293          << (!g_running)
  294          << std::endl;
  295  
  296      {
  297          std::lock_guard<std::mutex> lock(
  298              g_mutex);
  299  
  300          if (g_have_sample)
  301          {
  302              finite =
  303                  std::isfinite(g_lx) &&
  304                  std::isfinite(g_ly) &&
  305                  std::isfinite(g_rx) &&
  306                  std::isfinite(g_ry);
  307  
  308              axes_in_range =
  309                  g_lx >= -1.10F &&
  310                  g_lx <= 1.10F &&
  311                  g_ly >= -1.10F &&
  312                  g_ly <= 1.10F &&
  313                  g_rx >= -1.10F &&
  314                  g_rx <= 1.10F &&
  315                  g_ry >= -1.10F &&
  316                  g_ry <= 1.10F;
  317  
  318              std::cout
  319                  << "event="
  320                  << g_event
  321                  << std::endl;
  322  
  323              std::cout
  324                  << "event_name="
  325                  << EventName(g_event)
  326                  << std::endl;
  327  
  328              std::cout
  329                  << "lx=" << g_lx
  330                  << " ly=" << g_ly
  331                  << " rx=" << g_rx
  332                  << " ry=" << g_ry
  333                  << std::endl;
  334  
  335              std::cout
  336                  << "A=" << g_a
  337                  << " B=" << g_b
  338                  << " X=" << g_x
  339                  << " Y=" << g_y
  340                  << std::endl;
  341  
  342              std::cout
  343                  << "LB=" << g_lb
  344                  << " RB=" << g_rb
  345                  << " LT=" << g_lt
  346                  << " RT=" << g_rt
  347                  << std::endl;
  348  
  349              std::cout
  350                  << "LS=" << g_ls
  351                  << " RS=" << g_rs
  352                  << " BACK=" << g_back
  353                  << " START=" << g_start
  354                  << std::endl;
  355  
  356              std::cout
  357                  << "HAT_C=" << g_hat_c
  358                  << " HAT_U=" << g_hat_u
  359                  << " HAT_D=" << g_hat_d
  360                  << " HAT_L=" << g_hat_l
  361                  << " HAT_R=" << g_hat_r
  362                  << std::endl;
  363  
  364              std::cout
  365                  << "HAT_LU=" << g_hat_lu
  366                  << " HAT_LD=" << g_hat_ld
  367                  << " HAT_RU=" << g_hat_ru
  368                  << " HAT_RD=" << g_hat_rd
  369                  << std::endl;
  370  
  371              std::cout
  372                  << "reserved="
  373                  << static_cast<unsigned int>(
  374                         g_reserved)
  375                  << std::endl;
  376  
  377              std::cout
  378                  << "finite="
  379                  << finite
  380                  << std::endl;
  381  
  382              std::cout
  383                  << "axes_in_range="
  384                  << axes_in_range
  385                  << std::endl;
  386          }
  387      }
  388  
  389      std::cout
  390          << "publishers_created=0"
  391          << std::endl;
  392  
  393      std::cout
  394          << "motion_commands_sent=0"
  395          << std::endl;
  396  
  397      subscriber.CloseChannel();
  398  
  399      if (
  400          matched == 0 &&
  401          count == 0)
  402      {
  403          std::cout
  404              << "[REAL TEST NOT READY] "
  405              << "No remote-controller writer detected"
  406              << std::endl;
  407  
  408          return 2;
  409      }
  410  
  411      if (count == 0)
  412      {
  413          std::cout
  414              << "[REAL TEST NOT READY] "
  415              << "No remote-controller messages received"
  416              << std::endl;
  417  
  418          return 3;
  419      }
  420  
  421      if (!finite || !axes_in_range)
  422      {
  423          std::cerr
  424              << "[FAIL] Received controller data invalid"
  425              << std::endl;
  426  
  427          return 4;
  428      }
  429  
  430      std::cout
  431          << "[PASS] remote-controller writer detected"
  432          << std::endl;
  433  
  434      std::cout
  435          << "[PASS] remote-controller messages received"
  436          << std::endl;
  437  
  438      std::cout
  439          << "[PASS] axes readable"
  440          << std::endl;
  441  
  442      std::cout
  443          << "[PASS] buttons readable"
  444          << std::endl;
  445  
  446      std::cout
  447          << "[PASS] hat readable"
  448          << std::endl;
  449  
  450      std::cout
  451          << "[PASS] Section 11 real test"
  452          << std::endl;
  453  
  454      return 0;
  455  }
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
| 14 | #include &lt;booster/idl/b1/RemoteControllerState.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/RemoteControllerState.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 15 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | using booster::robot::ChannelFactory; | Type, namespace or function declaration | Introduces using booster::robot::ChannelFactory;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 | using booster::robot::ChannelSubscriber; | Type, namespace or function declaration | Introduces using booster::robot::ChannelSubscriber;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | using booster_interface::msg::RemoteControllerState; | Type, namespace or function declaration | Introduces using booster_interface::msg::RemoteControllerState;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | constexpr const char* kTopic = | Statement / continuation | Contributes constexpr const char* kTopic = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | "rt/remote_controller_state"; | Statement / continuation | Contributes "rt/remote_controller_state"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::atomic&lt;bool&gt; g_running{true}; | Statement / continuation | Contributes std::atomic&lt;bool&gt; g_running{true}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | std::atomic&lt;uint64_t&gt; g_count{0}; | Statement / continuation | Contributes std::atomic&lt;uint64_t&gt; g_count{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | std::mutex g_mutex; | Statement / continuation | Contributes std::mutex g_mutex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | bool g_have_sample = false; | Assignment / declaration | Sets or initializes state with bool g_have_sample = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | uint32_t g_event = 0; | Assignment / declaration | Sets or initializes state with uint32_t g_event = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | float g_lx = 0.0F; | Assignment / declaration | Sets or initializes state with float g_lx = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | float g_ly = 0.0F; | Assignment / declaration | Sets or initializes state with float g_ly = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | float g_rx = 0.0F; | Assignment / declaration | Sets or initializes state with float g_rx = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | float g_ry = 0.0F; | Assignment / declaration | Sets or initializes state with float g_ry = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool g_a = false; | Assignment / declaration | Sets or initializes state with bool g_a = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | bool g_b = false; | Assignment / declaration | Sets or initializes state with bool g_b = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | bool g_x = false; | Assignment / declaration | Sets or initializes state with bool g_x = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | bool g_y = false; | Assignment / declaration | Sets or initializes state with bool g_y = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | bool g_lb = false; | Assignment / declaration | Sets or initializes state with bool g_lb = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | bool g_rb = false; | Assignment / declaration | Sets or initializes state with bool g_rb = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | bool g_lt = false; | Assignment / declaration | Sets or initializes state with bool g_lt = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | bool g_rt = false; | Assignment / declaration | Sets or initializes state with bool g_rt = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | bool g_ls = false; | Assignment / declaration | Sets or initializes state with bool g_ls = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | bool g_rs = false; | Assignment / declaration | Sets or initializes state with bool g_rs = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | bool g_back = false; | Assignment / declaration | Sets or initializes state with bool g_back = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | bool g_start = false; | Assignment / declaration | Sets or initializes state with bool g_start = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | bool g_hat_c = false; | Assignment / declaration | Sets or initializes state with bool g_hat_c = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | bool g_hat_u = false; | Assignment / declaration | Sets or initializes state with bool g_hat_u = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | bool g_hat_d = false; | Assignment / declaration | Sets or initializes state with bool g_hat_d = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | bool g_hat_l = false; | Assignment / declaration | Sets or initializes state with bool g_hat_l = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | bool g_hat_r = false; | Assignment / declaration | Sets or initializes state with bool g_hat_r = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | bool g_hat_lu = false; | Assignment / declaration | Sets or initializes state with bool g_hat_lu = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | bool g_hat_ld = false; | Assignment / declaration | Sets or initializes state with bool g_hat_ld = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | bool g_hat_ru = false; | Assignment / declaration | Sets or initializes state with bool g_hat_ru = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | bool g_hat_rd = false; | Assignment / declaration | Sets or initializes state with bool g_hat_rd = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | uint8_t g_reserved = 0; | Assignment / declaration | Sets or initializes state with uint8_t g_reserved = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | void SignalHandler(int) | Call, signature or argument list | Uses SignalHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SignalHandler |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | g_running = false; | Assignment / declaration | Sets or initializes state with g_running = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | const char* EventName(uint32_t event) | Call, signature or argument list | Uses EventName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EventName |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | switch (event) | Branch, loop or handler | Controls the following block with switch (event). | Can change which calls and state updates execute. | Enclosing implementation |
| 77 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | case booster::robot::b1::RemoteControllerEvent::NONE: | Branch, loop or handler | Controls the following block with case booster::robot::b1::RemoteControllerEvent::NONE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 79 | return "NONE"; | Control transfer | Executes return "NONE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | case booster::robot::b1::RemoteControllerEvent::AXIS: | Branch, loop or handler | Controls the following block with case booster::robot::b1::RemoteControllerEvent::AXIS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 82 | return "AXIS"; | Control transfer | Executes return "AXIS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | case booster::robot::b1::RemoteControllerEvent::HAT: | Branch, loop or handler | Controls the following block with case booster::robot::b1::RemoteControllerEvent::HAT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | return "HAT"; | Control transfer | Executes return "HAT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | case booster::robot::b1::RemoteControllerEvent::BUTTON_DOWN: | Branch, loop or handler | Controls the following block with case booster::robot::b1::RemoteControllerEvent::BUTTON_DOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 88 | return "BUTTON_DOWN"; | Control transfer | Executes return "BUTTON_DOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | case booster::robot::b1::RemoteControllerEvent::BUTTON_UP: | Branch, loop or handler | Controls the following block with case booster::robot::b1::RemoteControllerEvent::BUTTON_UP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | return "BUTTON_UP"; | Control transfer | Executes return "BUTTON_UP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | case booster::robot::b1::RemoteControllerEvent::REMOVE: | Branch, loop or handler | Controls the following block with case booster::robot::b1::RemoteControllerEvent::REMOVE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 94 | return "REMOVE"; | Control transfer | Executes return "REMOVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | return "UNKNOWN_EVENT"; | Control transfer | Executes return "UNKNOWN_EVENT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | void Handler(const void* msg) | Call, signature or argument list | Uses Handler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Handler |
| 102 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | if (msg == nullptr) | Branch, loop or handler | Controls the following block with if (msg == nullptr). | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | const auto* s = | Statement / continuation | Contributes const auto* s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | static_cast&lt;const RemoteControllerState*&gt;( | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 110 | msg); | Statement / continuation | Contributes msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 114 | g_mutex); | Statement / continuation | Contributes g_mutex); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | g_event = s-&gt;event(); | Assignment / declaration | Sets or initializes state with g_event = s-&gt;event();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | g_lx = s-&gt;lx(); | Assignment / declaration | Sets or initializes state with g_lx = s-&gt;lx();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 119 | g_ly = s-&gt;ly(); | Assignment / declaration | Sets or initializes state with g_ly = s-&gt;ly();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | g_rx = s-&gt;rx(); | Assignment / declaration | Sets or initializes state with g_rx = s-&gt;rx();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | g_ry = s-&gt;ry(); | Assignment / declaration | Sets or initializes state with g_ry = s-&gt;ry();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | g_a = s-&gt;a(); | Assignment / declaration | Sets or initializes state with g_a = s-&gt;a();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | g_b = s-&gt;b(); | Assignment / declaration | Sets or initializes state with g_b = s-&gt;b();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | g_x = s-&gt;x(); | Assignment / declaration | Sets or initializes state with g_x = s-&gt;x();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 | g_y = s-&gt;y(); | Assignment / declaration | Sets or initializes state with g_y = s-&gt;y();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | g_lb = s-&gt;lb(); | Assignment / declaration | Sets or initializes state with g_lb = s-&gt;lb();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 | g_rb = s-&gt;rb(); | Assignment / declaration | Sets or initializes state with g_rb = s-&gt;rb();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 130 | g_lt = s-&gt;lt(); | Assignment / declaration | Sets or initializes state with g_lt = s-&gt;lt();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 131 | g_rt = s-&gt;rt(); | Assignment / declaration | Sets or initializes state with g_rt = s-&gt;rt();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | g_ls = s-&gt;ls(); | Assignment / declaration | Sets or initializes state with g_ls = s-&gt;ls();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | g_rs = s-&gt;rs(); | Assignment / declaration | Sets or initializes state with g_rs = s-&gt;rs();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | g_back = s-&gt;back(); | Assignment / declaration | Sets or initializes state with g_back = s-&gt;back();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 137 | g_start = s-&gt;start(); | Assignment / declaration | Sets or initializes state with g_start = s-&gt;start();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | g_hat_c = s-&gt;hat_c(); | Assignment / declaration | Sets or initializes state with g_hat_c = s-&gt;hat_c();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 140 | g_hat_u = s-&gt;hat_u(); | Assignment / declaration | Sets or initializes state with g_hat_u = s-&gt;hat_u();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 141 | g_hat_d = s-&gt;hat_d(); | Assignment / declaration | Sets or initializes state with g_hat_d = s-&gt;hat_d();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 142 | g_hat_l = s-&gt;hat_l(); | Assignment / declaration | Sets or initializes state with g_hat_l = s-&gt;hat_l();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 143 | g_hat_r = s-&gt;hat_r(); | Assignment / declaration | Sets or initializes state with g_hat_r = s-&gt;hat_r();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | g_hat_lu = s-&gt;hat_lu(); | Assignment / declaration | Sets or initializes state with g_hat_lu = s-&gt;hat_lu();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 | g_hat_ld = s-&gt;hat_ld(); | Assignment / declaration | Sets or initializes state with g_hat_ld = s-&gt;hat_ld();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | g_hat_ru = s-&gt;hat_ru(); | Assignment / declaration | Sets or initializes state with g_hat_ru = s-&gt;hat_ru();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 | g_hat_rd = s-&gt;hat_rd(); | Assignment / declaration | Sets or initializes state with g_hat_rd = s-&gt;hat_rd();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | g_reserved = s-&gt;reserved(); | Assignment / declaration | Sets or initializes state with g_reserved = s-&gt;reserved();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | g_have_sample = true; | Assignment / declaration | Sets or initializes state with g_have_sample = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 153 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | ++g_count; | Statement / continuation | Contributes ++g_count; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 163 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [seconds]" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [seconds]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | std::signal(SIGINT, SignalHandler); | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 174 | std::signal(SIGTERM, SignalHandler); | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | int domain_id = | Statement / continuation | Contributes int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | argc &gt;= 3 ? std::atoi(argv[2]) : 0; | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | int duration_seconds = | Statement / continuation | Contributes int duration_seconds = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | argc &gt;= 4 ? std::atoi(argv[3]) : 10; | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 186 | interface.empty() \|\| | Call, signature or argument list | Uses interface.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | interface.empty |
| 187 | duration_seconds &lt;= 0) | Statement / continuation | Contributes duration_seconds &lt;= 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 190 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | &lt;&lt; " BOOSTER T2 REAL REMOTE CONTROLLER PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL REMOTE CONTROLLER PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 | &lt;&lt; " READ ONLY\\n" | JSX or markup | Contributes &lt;&lt; " READ ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | &lt;&lt; "topic=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "topic=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 198 | &lt;&lt; kTopic | JSX or markup | Contributes &lt;&lt; kTopic to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 201 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 204 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 205 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 | &lt;&lt; "publishers_created=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 | &lt;&lt; "motion_commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 208 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChannelFactory::Instance |
| 212 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | ChannelSubscriber&lt;RemoteControllerState&gt; | Statement / continuation | Contributes ChannelSubscriber&lt;RemoteControllerState&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | subscriber( | Call, signature or argument list | Uses subscriber in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber |
| 217 | kTopic, | Statement / continuation | Contributes kTopic, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | Handler); | Statement / continuation | Contributes Handler); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | subscriber.InitChannel(); | Call, signature or argument list | Uses subscriber.InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.InitChannel |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 223 | std::chrono::seconds(1)); | Call, signature or argument list | Uses std::chrono::seconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::seconds |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | auto matched = | Statement / continuation | Contributes auto matched = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | subscriber.GetMatchedPublicationsCount(); | Call, signature or argument list | Uses subscriber.GetMatchedPublicationsCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.GetMatchedPublicationsCount |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | &lt;&lt; "matched_writers=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "matched_writers=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 230 | &lt;&lt; matched | JSX or markup | Contributes &lt;&lt; matched to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | const auto start = | Statement / continuation | Contributes const auto start = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | while (g_running) | Branch, loop or handler | Controls the following block with while (g_running). | Can change which calls and state updates execute. | Enclosing implementation |
| 237 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | const double elapsed = | Statement / continuation | Contributes const double elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 240 | std::chrono::steady_clock::now() - | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 241 | start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 244 | elapsed &gt;= | Statement / continuation | Contributes elapsed &gt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | static_cast&lt;double&gt;(duration_seconds)) | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 246 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 248 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 251 | std::chrono::milliseconds(100)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 252 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | const auto end = | Statement / continuation | Contributes const auto end = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | const double elapsed = | Statement / continuation | Contributes const double elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | std::chrono::duration&lt;double&gt;( | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 259 | end - start).count(); | Call, signature or argument list | Uses .count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .count |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | const uint64_t count = | Statement / continuation | Contributes const uint64_t count = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | g_count.load(); | Call, signature or argument list | Uses g_count.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g_count.load |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | const double rate = | Statement / continuation | Contributes const double rate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | elapsed &gt; 0.0 | Statement / continuation | Contributes elapsed &gt; 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | ? static_cast&lt;double&gt;(count) / elapsed | Call, signature or argument list | Uses double&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt; |
| 267 | : 0.0; | Statement / continuation | Contributes : 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 270 | bool axes_in_range = false; | Assignment / declaration | Sets or initializes state with bool axes_in_range = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 274 | &lt;&lt; std::setprecision(4); | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | &lt;&lt; "message_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 278 | &lt;&lt; count | JSX or markup | Contributes &lt;&lt; count to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 279 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | &lt;&lt; "rate_hz=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rate_hz=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 283 | &lt;&lt; rate | JSX or markup | Contributes &lt;&lt; rate to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 284 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | &lt;&lt; "message_received=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message_received=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 288 | &lt;&lt; g_have_sample | JSX or markup | Contributes &lt;&lt; g_have_sample to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 289 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | &lt;&lt; "interrupted=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interrupted=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 293 | &lt;&lt; (!g_running) | JSX or markup | Contributes &lt;&lt; (!g_running) to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 294 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 | std::lock_guard&lt;std::mutex&gt; lock( | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 298 | g_mutex); | Statement / continuation | Contributes g_mutex); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | if (g_have_sample) | Branch, loop or handler | Controls the following block with if (g_have_sample). | Can change which calls and state updates execute. | Enclosing implementation |
| 301 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 302 | finite = | Statement / continuation | Contributes finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | std::isfinite(g_lx) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 304 | std::isfinite(g_ly) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 305 | std::isfinite(g_rx) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 306 | std::isfinite(g_ry); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | axes_in_range = | Statement / continuation | Contributes axes_in_range = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | g_lx &gt;= -1.10F && | Statement / continuation | Contributes g_lx &gt;= -1.10F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | g_lx &lt;= 1.10F && | Statement / continuation | Contributes g_lx &lt;= 1.10F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | g_ly &gt;= -1.10F && | Statement / continuation | Contributes g_ly &gt;= -1.10F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | g_ly &lt;= 1.10F && | Statement / continuation | Contributes g_ly &lt;= 1.10F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | g_rx &gt;= -1.10F && | Statement / continuation | Contributes g_rx &gt;= -1.10F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | g_rx &lt;= 1.10F && | Statement / continuation | Contributes g_rx &lt;= 1.10F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | g_ry &gt;= -1.10F && | Statement / continuation | Contributes g_ry &gt;= -1.10F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | g_ry &lt;= 1.10F; | Statement / continuation | Contributes g_ry &lt;= 1.10F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | &lt;&lt; "event=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "event=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 320 | &lt;&lt; g_event | JSX or markup | Contributes &lt;&lt; g_event to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 321 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | &lt;&lt; "event_name=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "event_name=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 325 | &lt;&lt; EventName(g_event) | Call, signature or argument list | Uses EventName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EventName |
| 326 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | &lt;&lt; "lx=" &lt;&lt; g_lx | Assignment / declaration | Sets or initializes state with &lt;&lt; "lx=" &lt;&lt; g_lx. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 330 | &lt;&lt; " ly=" &lt;&lt; g_ly | Assignment / declaration | Sets or initializes state with &lt;&lt; " ly=" &lt;&lt; g_ly. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 331 | &lt;&lt; " rx=" &lt;&lt; g_rx | Assignment / declaration | Sets or initializes state with &lt;&lt; " rx=" &lt;&lt; g_rx. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 332 | &lt;&lt; " ry=" &lt;&lt; g_ry | Assignment / declaration | Sets or initializes state with &lt;&lt; " ry=" &lt;&lt; g_ry. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 333 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | &lt;&lt; "A=" &lt;&lt; g_a | Assignment / declaration | Sets or initializes state with &lt;&lt; "A=" &lt;&lt; g_a. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 337 | &lt;&lt; " B=" &lt;&lt; g_b | Assignment / declaration | Sets or initializes state with &lt;&lt; " B=" &lt;&lt; g_b. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 338 | &lt;&lt; " X=" &lt;&lt; g_x | Assignment / declaration | Sets or initializes state with &lt;&lt; " X=" &lt;&lt; g_x. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 339 | &lt;&lt; " Y=" &lt;&lt; g_y | Assignment / declaration | Sets or initializes state with &lt;&lt; " Y=" &lt;&lt; g_y. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 340 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | &lt;&lt; "LB=" &lt;&lt; g_lb | Assignment / declaration | Sets or initializes state with &lt;&lt; "LB=" &lt;&lt; g_lb. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 344 | &lt;&lt; " RB=" &lt;&lt; g_rb | Assignment / declaration | Sets or initializes state with &lt;&lt; " RB=" &lt;&lt; g_rb. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 345 | &lt;&lt; " LT=" &lt;&lt; g_lt | Assignment / declaration | Sets or initializes state with &lt;&lt; " LT=" &lt;&lt; g_lt. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 346 | &lt;&lt; " RT=" &lt;&lt; g_rt | Assignment / declaration | Sets or initializes state with &lt;&lt; " RT=" &lt;&lt; g_rt. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 347 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | &lt;&lt; "LS=" &lt;&lt; g_ls | Assignment / declaration | Sets or initializes state with &lt;&lt; "LS=" &lt;&lt; g_ls. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 351 | &lt;&lt; " RS=" &lt;&lt; g_rs | Assignment / declaration | Sets or initializes state with &lt;&lt; " RS=" &lt;&lt; g_rs. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 352 | &lt;&lt; " BACK=" &lt;&lt; g_back | Assignment / declaration | Sets or initializes state with &lt;&lt; " BACK=" &lt;&lt; g_back. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 353 | &lt;&lt; " START=" &lt;&lt; g_start | Assignment / declaration | Sets or initializes state with &lt;&lt; " START=" &lt;&lt; g_start. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 354 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | &lt;&lt; "HAT_C=" &lt;&lt; g_hat_c | Assignment / declaration | Sets or initializes state with &lt;&lt; "HAT_C=" &lt;&lt; g_hat_c. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 358 | &lt;&lt; " HAT_U=" &lt;&lt; g_hat_u | Assignment / declaration | Sets or initializes state with &lt;&lt; " HAT_U=" &lt;&lt; g_hat_u. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 359 | &lt;&lt; " HAT_D=" &lt;&lt; g_hat_d | Assignment / declaration | Sets or initializes state with &lt;&lt; " HAT_D=" &lt;&lt; g_hat_d. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 360 | &lt;&lt; " HAT_L=" &lt;&lt; g_hat_l | Assignment / declaration | Sets or initializes state with &lt;&lt; " HAT_L=" &lt;&lt; g_hat_l. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 361 | &lt;&lt; " HAT_R=" &lt;&lt; g_hat_r | Assignment / declaration | Sets or initializes state with &lt;&lt; " HAT_R=" &lt;&lt; g_hat_r. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 362 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 364 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | &lt;&lt; "HAT_LU=" &lt;&lt; g_hat_lu | Assignment / declaration | Sets or initializes state with &lt;&lt; "HAT_LU=" &lt;&lt; g_hat_lu. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 366 | &lt;&lt; " HAT_LD=" &lt;&lt; g_hat_ld | Assignment / declaration | Sets or initializes state with &lt;&lt; " HAT_LD=" &lt;&lt; g_hat_ld. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 367 | &lt;&lt; " HAT_RU=" &lt;&lt; g_hat_ru | Assignment / declaration | Sets or initializes state with &lt;&lt; " HAT_RU=" &lt;&lt; g_hat_ru. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 368 | &lt;&lt; " HAT_RD=" &lt;&lt; g_hat_rd | Assignment / declaration | Sets or initializes state with &lt;&lt; " HAT_RD=" &lt;&lt; g_hat_rd. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 369 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | &lt;&lt; "reserved=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reserved=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 373 | &lt;&lt; static_cast&lt;unsigned int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 374 | g_reserved) | Statement / continuation | Contributes g_reserved) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 376 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 377 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | &lt;&lt; "finite=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "finite=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 379 | &lt;&lt; finite | JSX or markup | Contributes &lt;&lt; finite to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 380 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | &lt;&lt; "axes_in_range=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "axes_in_range=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 384 | &lt;&lt; axes_in_range | JSX or markup | Contributes &lt;&lt; axes_in_range to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 385 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 386 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 387 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | &lt;&lt; "publishers_created=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "publishers_created=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 391 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 395 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 | subscriber.CloseChannel(); | Call, signature or argument list | Uses subscriber.CloseChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | subscriber.CloseChannel |
| 398 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 399 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 400 | matched == 0 && | Statement / continuation | Contributes matched == 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | count == 0) | Statement / continuation | Contributes count == 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 403 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 404 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 405 | &lt;&lt; "No remote-controller writer detected" | JSX or markup | Contributes &lt;&lt; "No remote-controller writer detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 406 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 409 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 | if (count == 0) | Branch, loop or handler | Controls the following block with if (count == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 412 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 414 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 415 | &lt;&lt; "No remote-controller messages received" | JSX or markup | Contributes &lt;&lt; "No remote-controller messages received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 416 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 417 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 418 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 419 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 420 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 421 | if (!finite \|\| !axes_in_range) | Branch, loop or handler | Controls the following block with if (!finite \|\| !axes_in_range). | Can change which calls and state updates execute. | Enclosing implementation |
| 422 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 423 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 424 | &lt;&lt; "[FAIL] Received controller data invalid" | JSX or markup | Contributes &lt;&lt; "[FAIL] Received controller data invalid" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 425 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 426 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 427 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 428 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | &lt;&lt; "[PASS] remote-controller writer detected" | JSX or markup | Contributes &lt;&lt; "[PASS] remote-controller writer detected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 432 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 433 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 434 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 435 | &lt;&lt; "[PASS] remote-controller messages received" | JSX or markup | Contributes &lt;&lt; "[PASS] remote-controller messages received" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 436 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | &lt;&lt; "[PASS] axes readable" | JSX or markup | Contributes &lt;&lt; "[PASS] axes readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 440 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 441 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 442 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | &lt;&lt; "[PASS] buttons readable" | JSX or markup | Contributes &lt;&lt; "[PASS] buttons readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 444 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 445 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 446 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | &lt;&lt; "[PASS] hat readable" | JSX or markup | Contributes &lt;&lt; "[PASS] hat readable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 448 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 450 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 451 | &lt;&lt; "[PASS] Section 11 real test" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 11 real test" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 452 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 453 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 454 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 455 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-71f2ceee24bb5f"></a>

#### 10.1213 Booster_T2/tools/booster_real_supervised_motion_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 392 lines.
- Role booster real supervised motion probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/locomotion_supervisor.hpp](part_075.md#f-9f4b437345e5ab), [Booster_T2/include/booster_t2/locomotion_supervisor_formatter.hpp](part_075.md#f-ad8f6c953134be).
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
   11  #include "booster_t2/locomotion_supervisor.hpp"
   12  #include "booster_t2/locomotion_supervisor_formatter.hpp"
   13  
   14  namespace {
   15  
   16  bool RpcOk(int32_t code)
   17  {
   18      return
   19          code ==
   20          booster::robot::kRpcStatusCodeSuccess;
   21  }
   22  
   23  int Stop(
   24      booster::robot::b1::B1LocoClient& client)
   25  {
   26      return
   27          client.Move(
   28              0.0F,
   29              0.0F,
   30              0.0F);
   31  }
   32  
   33  }  // namespace
   34  
   35  int main(int argc, char** argv)
   36  {
   37      if (argc < 2)
   38      {
   39          std::cout
   40              << "Usage:\n"
   41              << "  "
   42              << argv[0]
   43              << " <network_interface> [domain_id] [--execute] [--deadman]\n\n"
   44              << "Physical motion requires BOTH:\n"
   45              << "  --execute\n"
   46              << "  --deadman\n";
   47  
   48          return 1;
   49      }
   50  
   51      const std::string interface =
   52          argv[1];
   53  
   54      const int domain_id =
   55          argc >= 3
   56              ? std::atoi(argv[2])
   57              : 0;
   58  
   59      bool execute = false;
   60      bool deadman = false;
   61  
   62      for (int i = 3; i < argc; ++i)
   63      {
   64          const std::string arg =
   65              argv[i];
   66  
   67          if (arg == "--execute")
   68          {
   69              execute = true;
   70          }
   71          else if (arg == "--deadman")
   72          {
   73              deadman = true;
   74          }
   75      }
   76  
   77      constexpr float kVx =
   78          0.08F;
   79  
   80      constexpr float kVy =
   81          0.00F;
   82  
   83      constexpr float kVyaw =
   84          0.00F;
   85  
   86      constexpr uint32_t kDurationMs =
   87          1000;
   88  
   89      std::cout
   90          << "============================================================\n"
   91          << " BOOSTER T2 REAL SUPERVISED MOTION PROBE\n"
   92          << "============================================================\n"
   93          << "interface="
   94          << interface
   95          << "\n"
   96          << "domain_id="
   97          << domain_id
   98          << "\n"
   99          << "execute="
  100          << execute
  101          << "\n"
  102          << "deadman="
  103          << deadman
  104          << "\n"
  105          << "test_vx="
  106          << kVx
  107          << "\n"
  108          << "test_vy="
  109          << kVy
  110          << "\n"
  111          << "test_vyaw="
  112          << kVyaw
  113          << "\n"
  114          << "test_duration_ms="
  115          << kDurationMs
  116          << "\n"
  117          << "low_level_publishers=0\n"
  118          << "joint_ctrl_used=false\n"
  119          << "custom_controller=false\n"
  120          << "============================================================"
  121          << std::endl;
  122  
  123      booster::robot::ChannelFactory::Instance()->Init(
  124          domain_id,
  125          interface);
  126  
  127      booster::robot::b1::B1LocoClient client;
  128  
  129      client.Init();
  130  
  131      const bool service_available =
  132          client.WaitForService(3000);
  133  
  134      if (!service_available)
  135      {
  136          std::cout
  137              << "[REAL TEST NOT READY] "
  138              << "B1LocoClient service unavailable"
  139              << std::endl;
  140  
  141          return 2;
  142      }
  143  
  144      std::cout
  145          << "[PASS] B1LocoClient service available"
  146          << std::endl;
  147  
  148      booster::robot::b1::GetModeResponse mode;
  149  
  150      const int32_t initial_mode_rc =
  151          client.GetMode(mode);
  152  
  153      std::cout
  154          << "initial_get_mode_rc="
  155          << initial_mode_rc
  156          << std::endl;
  157  
  158      /*
  159       * Status-only path.
  160       */
  161      if (!execute)
  162      {
  163          std::cout
  164              << "[PASS] REAL DRY-RUN"
  165              << std::endl;
  166  
  167          std::cout
  168              << "motion_commands_sent=0"
  169              << std::endl;
  170  
  171          return 0;
  172      }
  173  
  174      /*
  175       * Explicit execute requested, but still require deadman.
  176       */
  177      if (!deadman)
  178      {
  179          std::cout
  180              << "[BLOCKED] --execute supplied without --deadman"
  181              << std::endl;
  182  
  183          std::cout
  184              << "motion_commands_sent=0"
  185              << std::endl;
  186  
  187          return 3;
  188      }
  189  
  190      std::cout
  191          << "Step 1: ChangeMode(kWalking)"
  192          << std::endl;
  193  
  194      const int32_t walking_rc =
  195          client.ChangeMode(
  196              booster::robot::RobotMode::kWalking);
  197  
  198      std::cout
  199          << "walking_mode_rpc_code="
  200          << walking_rc
  201          << std::endl;
  202  
  203      if (!RpcOk(walking_rc))
  204      {
  205          std::cerr
  206              << "[FAIL] ChangeMode(kWalking)"
  207              << std::endl;
  208  
  209          return 4;
  210      }
  211  
  212      std::this_thread::sleep_for(
  213          std::chrono::milliseconds(1500));
  214  
  215      booster::robot::b1::GetModeResponse walking_mode;
  216  
  217      const int32_t walking_mode_query_rc =
  218          client.GetMode(walking_mode);
  219  
  220      const bool mode_query_valid =
  221          RpcOk(walking_mode_query_rc);
  222  
  223      int current_mode = -1;
  224  
  225      if (mode_query_valid)
  226      {
  227          current_mode =
  228              static_cast<int>(
  229                  walking_mode.mode_);
  230      }
  231  
  232      booster_t2::LocomotionCommand command;
  233  
  234      command.vx_mps = kVx;
  235      command.vy_mps = kVy;
  236      command.vyaw_rad_s = kVyaw;
  237      command.duration_ms = kDurationMs;
  238  
  239      booster_t2::LocomotionSupervisorContext context;
  240  
  241      context.enable_hardware = true;
  242      context.enable_commands = true;
  243      context.explicit_execute = execute;
  244  
  245      context.operator_deadman = deadman;
  246  
  247      context.service_available =
  248          service_available;
  249  
  250      /*
  251       * For this real probe, "fresh" means that the immediately
  252       * preceding synchronous GetMode() query succeeded.
  253       * A later integration layer can replace this with the
  254       * timestamped state monitors developed earlier.
  255       */
  256      context.state_fresh =
  257          mode_query_valid;
  258  
  259      context.mode_query_valid =
  260          mode_query_valid;
  261  
  262      context.current_mode =
  263          current_mode;
  264  
  265      booster_t2::LocomotionSupervisor supervisor;
  266  
  267      const auto decision =
  268          supervisor.evaluate(
  269              command,
  270              context);
  271  
  272      booster_t2::LocomotionSupervisorFormatter formatter;
  273  
  274      std::cout
  275          << formatter.toText(decision);
  276  
  277      if (!decision.authorized)
  278      {
  279          const int32_t stop_rc =
  280              Stop(client);
  281  
  282          std::cout
  283              << "blocked_stop_rpc_code="
  284              << stop_rc
  285              << std::endl;
  286  
  287          std::cerr
  288              << "[BLOCKED] Supervisor rejected movement"
  289              << std::endl;
  290  
  291          return 5;
  292      }
  293  
  294      std::cout
  295          << "[PASS] Supervisor authorization"
  296          << std::endl;
  297  
  298      std::cout
  299          << "Step 2: supervised Move()"
  300          << std::endl;
  301  
  302      const int32_t move_rc =
  303          client.Move(
  304              command.vx_mps,
  305              command.vy_mps,
  306              command.vyaw_rad_s);
  307  
  308      std::cout
  309          << "move_rpc_code="
  310          << move_rc
  311          << std::endl;
  312  
  313      if (!RpcOk(move_rc))
  314      {
  315          const int32_t stop_rc =
  316              Stop(client);
  317  
  318          std::cerr
  319              << "stop_after_move_failure_rc="
  320              << stop_rc
  321              << std::endl;
  322  
  323          return 6;
  324      }
  325  
  326      /*
  327       * Time-bounded command watchdog.
  328       */
  329      std::this_thread::sleep_for(
  330          std::chrono::milliseconds(
  331              command.duration_ms));
  332  
  333      const int32_t stop_rc =
  334          Stop(client);
  335  
  336      std::cout
  337          << "watchdog_stop_rpc_code="
  338          << stop_rc
  339          << std::endl;
  340  
  341      if (!RpcOk(stop_rc))
  342      {
  343          std::cerr
  344              << "[FAIL] watchdog stop"
  345              << std::endl;
  346  
  347          return 7;
  348      }
  349  
  350      std::this_thread::sleep_for(
  351          std::chrono::milliseconds(500));
  352  
  353      std::cout
  354          << "Step 3: Return to kPrepare"
  355          << std::endl;
  356  
  357      const int32_t prepare_rc =
  358          client.ChangeMode(
  359              booster::robot::RobotMode::kPrepare);
  360  
  361      std::cout
  362          << "prepare_rpc_code="
  363          << prepare_rc
  364          << std::endl;
  365  
  366      if (!RpcOk(prepare_rc))
  367      {
  368          std::cerr
  369              << "[WARN] Could not return to kPrepare"
  370              << std::endl;
  371  
  372          return 8;
  373      }
  374  
  375      std::cout
  376          << "[PASS] supervised command accepted"
  377          << std::endl;
  378  
  379      std::cout
  380          << "[PASS] watchdog stop accepted"
  381          << std::endl;
  382  
  383      std::cout
  384          << "[PASS] returned to kPrepare"
  385          << std::endl;
  386  
  387      std::cout
  388          << "[PASS] Section 17 real API path"
  389          << std::endl;
  390  
  391      return 0;
  392  }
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
| 11 | #include "booster_t2/locomotion_supervisor.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 | #include "booster_t2/locomotion_supervisor_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | bool RpcOk(int32_t code) | Call, signature or argument list | Uses RpcOk in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RpcOk |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | code == | Statement / continuation | Contributes code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | booster::robot::kRpcStatusCodeSuccess; | Statement / continuation | Contributes booster::robot::kRpcStatusCodeSuccess; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | int Stop( | Call, signature or argument list | Uses Stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Stop |
| 24 | booster::robot::b1::B1LocoClient& client) | Statement / continuation | Contributes booster::robot::b1::B1LocoClient& client) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 28 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | &lt;&lt; "Usage:\\n" | JSX or markup | Contributes &lt;&lt; "Usage:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | &lt;&lt; "  " | JSX or markup | Contributes &lt;&lt; " " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute] [--deadman]\\n\\n" | JSX or markup | Contributes &lt;&lt; " &lt;network_interface&gt; [domain_id] [--execute] [--deadman]\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "Physical motion requires BOTH:\\n" | JSX or markup | Contributes &lt;&lt; "Physical motion requires BOTH:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; "  --execute\\n" | JSX or markup | Contributes &lt;&lt; " --execute\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; "  --deadman\\n"; | JSX or markup | Contributes &lt;&lt; " --deadman\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ? std::atoi(argv[2]) | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 57 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | bool deadman = false; | Assignment / declaration | Sets or initializes state with bool deadman = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | for (int i = 3; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 3; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | if (arg == "--execute") | Branch, loop or handler | Controls the following block with if (arg == "--execute"). | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | else if (arg == "--deadman") | Branch, loop or handler | Controls the following block with else if (arg == "--deadman"). | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | deadman = true; | Assignment / declaration | Sets or initializes state with deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | constexpr float kVx = | Statement / continuation | Contributes constexpr float kVx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | 0.08F; | Statement / continuation | Contributes 0.08F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | constexpr float kVy = | Statement / continuation | Contributes constexpr float kVy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | 0.00F; | Statement / continuation | Contributes 0.00F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | constexpr float kVyaw = | Statement / continuation | Contributes constexpr float kVyaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | 0.00F; | Statement / continuation | Contributes 0.00F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | constexpr uint32_t kDurationMs = | Statement / continuation | Contributes constexpr uint32_t kDurationMs = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; " BOOSTER T2 REAL SUPERVISED MOTION PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL SUPERVISED MOTION PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "execute=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | &lt;&lt; execute | JSX or markup | Contributes &lt;&lt; execute to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; "deadman=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "deadman=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 103 | &lt;&lt; deadman | JSX or markup | Contributes &lt;&lt; deadman to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; "test_vx=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_vx=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | &lt;&lt; kVx | JSX or markup | Contributes &lt;&lt; kVx to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; "test_vy=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_vy=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | &lt;&lt; kVy | JSX or markup | Contributes &lt;&lt; kVy to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "test_vyaw=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_vyaw=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | &lt;&lt; kVyaw | JSX or markup | Contributes &lt;&lt; kVyaw to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; "test_duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | &lt;&lt; kDurationMs | JSX or markup | Contributes &lt;&lt; kDurationMs to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; "low_level_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 118 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 119 | &lt;&lt; "custom_controller=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_controller=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 124 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | const bool service_available = | Statement / continuation | Contributes const bool service_available = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | client.WaitForService(3000); | Call, signature or argument list | Uses client.WaitForService in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.WaitForService |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | if (!service_available) | Branch, loop or handler | Controls the following block with if (!service_available). | Can change which calls and state updates execute. | Enclosing implementation |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 142 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | booster::robot::b1::GetModeResponse mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | const int32_t initial_mode_rc = | Statement / continuation | Contributes const int32_t initial_mode_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | client.GetMode(mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | &lt;&lt; "initial_get_mode_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "initial_get_mode_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 155 | &lt;&lt; initial_mode_rc | JSX or markup | Contributes &lt;&lt; initial_mode_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | * Status-only path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 160 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 162 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | &lt;&lt; "[PASS] REAL DRY-RUN" | JSX or markup | Contributes &lt;&lt; "[PASS] REAL DRY-RUN" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 169 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 172 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | * Explicit execute requested, but still require deadman. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 | if (!deadman) | Branch, loop or handler | Controls the following block with if (!deadman). | Can change which calls and state updates execute. | Enclosing implementation |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | &lt;&lt; "[BLOCKED] --execute supplied without --deadman" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] --execute supplied without --deadman" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 181 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 185 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 188 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | &lt;&lt; "Step 1: ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 192 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | const int32_t walking_rc = | Statement / continuation | Contributes const int32_t walking_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 196 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | &lt;&lt; "walking_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "walking_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 200 | &lt;&lt; walking_rc | JSX or markup | Contributes &lt;&lt; walking_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 201 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | if (!RpcOk(walking_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(walking_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 204 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | &lt;&lt; "[FAIL] ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 207 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 210 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 213 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | booster::robot::b1::GetModeResponse walking_mode; | Statement / continuation | Contributes booster::robot::b1::GetModeResponse walking_mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | const int32_t walking_mode_query_rc = | Statement / continuation | Contributes const int32_t walking_mode_query_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | client.GetMode(walking_mode); | Call, signature or argument list | Uses client.GetMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetMode |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | const bool mode_query_valid = | Statement / continuation | Contributes const bool mode_query_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | RpcOk(walking_mode_query_rc); | Call, signature or argument list | Uses RpcOk in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RpcOk |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | int current_mode = -1; | Assignment / declaration | Sets or initializes state with int current_mode = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | if (mode_query_valid) | Branch, loop or handler | Controls the following block with if (mode_query_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 226 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | current_mode = | Statement / continuation | Contributes current_mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 229 | walking_mode.mode_); | Statement / continuation | Contributes walking_mode.mode_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | booster_t2::LocomotionCommand command; | Statement / continuation | Contributes booster_t2::LocomotionCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | command.vx_mps = kVx; | Assignment / declaration | Sets or initializes state with command.vx_mps = kVx;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 235 | command.vy_mps = kVy; | Assignment / declaration | Sets or initializes state with command.vy_mps = kVy;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 236 | command.vyaw_rad_s = kVyaw; | Assignment / declaration | Sets or initializes state with command.vyaw_rad_s = kVyaw;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 237 | command.duration_ms = kDurationMs; | Assignment / declaration | Sets or initializes state with command.duration_ms = kDurationMs;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | booster_t2::LocomotionSupervisorContext context; | Statement / continuation | Contributes booster_t2::LocomotionSupervisorContext context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | context.enable_hardware = true; | Assignment / declaration | Sets or initializes state with context.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 242 | context.enable_commands = true; | Assignment / declaration | Sets or initializes state with context.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 243 | context.explicit_execute = execute; | Assignment / declaration | Sets or initializes state with context.explicit_execute = execute;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | context.operator_deadman = deadman; | Assignment / declaration | Sets or initializes state with context.operator_deadman = deadman;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | context.service_available = | Statement / continuation | Contributes context.service_available = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | service_available; | Statement / continuation | Contributes service_available; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | * For this real probe, "fresh" means that the immediately | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | * preceding synchronous GetMode() query succeeded. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | * A later integration layer can replace this with the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | * timestamped state monitors developed earlier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 256 | context.state_fresh = | Statement / continuation | Contributes context.state_fresh = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | mode_query_valid; | Statement / continuation | Contributes mode_query_valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | context.mode_query_valid = | Statement / continuation | Contributes context.mode_query_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | mode_query_valid; | Statement / continuation | Contributes mode_query_valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | context.current_mode = | Statement / continuation | Contributes context.current_mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | current_mode; | Statement / continuation | Contributes current_mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | booster_t2::LocomotionSupervisor supervisor; | Statement / continuation | Contributes booster_t2::LocomotionSupervisor supervisor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | const auto decision = | Statement / continuation | Contributes const auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | supervisor.evaluate( | Call, signature or argument list | Uses supervisor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | supervisor.evaluate |
| 269 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | booster_t2::LocomotionSupervisorFormatter formatter; | Statement / continuation | Contributes booster_t2::LocomotionSupervisorFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | &lt;&lt; formatter.toText(decision); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | if (!decision.authorized) | Branch, loop or handler | Controls the following block with if (!decision.authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 278 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | const int32_t stop_rc = | Statement / continuation | Contributes const int32_t stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | Stop(client); | Call, signature or argument list | Uses Stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Stop |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | &lt;&lt; "blocked_stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "blocked_stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 284 | &lt;&lt; stop_rc | JSX or markup | Contributes &lt;&lt; stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 285 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | &lt;&lt; "[BLOCKED] Supervisor rejected movement" | JSX or markup | Contributes &lt;&lt; "[BLOCKED] Supervisor rejected movement" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 289 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | return 5; | Control transfer | Executes return 5; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 292 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | &lt;&lt; "[PASS] Supervisor authorization" | JSX or markup | Contributes &lt;&lt; "[PASS] Supervisor authorization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 296 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | &lt;&lt; "Step 2: supervised Move()" | Call, signature or argument list | Uses Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Move |
| 300 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | const int32_t move_rc = | Statement / continuation | Contributes const int32_t move_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 304 | command.vx_mps, | Statement / continuation | Contributes command.vx_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | command.vy_mps, | Statement / continuation | Contributes command.vy_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | command.vyaw_rad_s); | Statement / continuation | Contributes command.vyaw_rad_s); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | &lt;&lt; "move_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "move_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 310 | &lt;&lt; move_rc | JSX or markup | Contributes &lt;&lt; move_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 311 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | if (!RpcOk(move_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(move_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 314 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | const int32_t stop_rc = | Statement / continuation | Contributes const int32_t stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | Stop(client); | Call, signature or argument list | Uses Stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Stop |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | &lt;&lt; "stop_after_move_failure_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_after_move_failure_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 320 | &lt;&lt; stop_rc | JSX or markup | Contributes &lt;&lt; stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 321 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | return 6; | Control transfer | Executes return 6; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 324 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 327 | * Time-bounded command watchdog. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 328 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 329 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 330 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 331 | command.duration_ms)); | Statement / continuation | Contributes command.duration_ms)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | const int32_t stop_rc = | Statement / continuation | Contributes const int32_t stop_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | Stop(client); | Call, signature or argument list | Uses Stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Stop |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | &lt;&lt; "watchdog_stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "watchdog_stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 338 | &lt;&lt; stop_rc | JSX or markup | Contributes &lt;&lt; stop_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 339 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | if (!RpcOk(stop_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(stop_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 342 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | &lt;&lt; "[FAIL] watchdog stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] watchdog stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 345 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | return 7; | Control transfer | Executes return 7; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 348 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 351 | std::chrono::milliseconds(500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | &lt;&lt; "Step 3: Return to kPrepare" | JSX or markup | Contributes &lt;&lt; "Step 3: Return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 355 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 | const int32_t prepare_rc = | Statement / continuation | Contributes const int32_t prepare_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 359 | booster::robot::RobotMode::kPrepare); | Statement / continuation | Contributes booster::robot::RobotMode::kPrepare); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | &lt;&lt; "prepare_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "prepare_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 363 | &lt;&lt; prepare_rc | JSX or markup | Contributes &lt;&lt; prepare_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 364 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | if (!RpcOk(prepare_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(prepare_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 367 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 368 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | &lt;&lt; "[WARN] Could not return to kPrepare" | JSX or markup | Contributes &lt;&lt; "[WARN] Could not return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 370 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | return 8; | Control transfer | Executes return 8; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 373 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | &lt;&lt; "[PASS] supervised command accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] supervised command accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 377 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | &lt;&lt; "[PASS] watchdog stop accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] watchdog stop accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 381 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 382 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 383 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | &lt;&lt; "[PASS] returned to kPrepare" | JSX or markup | Contributes &lt;&lt; "[PASS] returned to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 385 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 388 | &lt;&lt; "[PASS] Section 17 real API path" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 17 real API path" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 389 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 391 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 392 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2f1e6b544f2379"></a>

#### 10.1214 Booster_T2/tools/booster_real_trained_trajectory_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 133 lines.
- Role booster real trained trajectory probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
    7  #include <booster/robot/common/robot_shared.hpp>
    8  
    9  int main(int argc, char** argv)
   10  {
   11      if (argc < 2)
   12      {
   13          std::cout
   14              << "Usage: "
   15              << argv[0]
   16              << " <iface> [domain_id]"
   17              << std::endl;
   18  
   19          return 1;
   20      }
   21  
   22      const std::string interface =
   23          argv[1];
   24  
   25      const int domain_id =
   26          argc >= 3
   27              ? std::stoi(argv[2])
   28              : 0;
   29  
   30      std::cout
   31          << "============================================================\n"
   32          << " BOOSTER T2 SECTION 27 REAL PROBE\n"
   33          << " TRAINED TRAJECTORY STATUS ONLY\n"
   34          << "============================================================\n"
   35          << "interface=" << interface << "\n"
   36          << "domain_id=" << domain_id << "\n"
   37          << "commands_sent=0\n"
   38          << "LoadCustomTrainedTraj_called=false\n"
   39          << "ActivateCustomTrainedTraj_called=false\n"
   40          << "UnloadCustomTrainedTraj_called=false\n"
   41          << "RecordTrajectory_called=false\n"
   42          << "ReplayTrajectory_called=false\n"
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
   64      booster::robot::b1::
   65          GetTrainedTrajStatusResponse response;
   66  
   67      const int32_t rc =
   68          client.GetTrainedTrajStatus(
   69              response);
   70  
   71      std::cout
   72          << "GetTrainedTrajStatus rc="
   73          << rc
   74          << std::endl;
   75  
   76      if (rc != 0)
   77      {
   78          std::cout
   79              << "[REVIEW] trained trajectory status query failed"
   80              << std::endl;
   81  
   82          return 3;
   83      }
   84  
   85      const int status_value =
   86          static_cast<int>(
   87              response.status_);
   88  
   89      std::cout
   90          << "status="
   91          << status_value
   92          << std::endl;
   93  
   94      std::cout
   95          << "traj_id="
   96          << response.traj_id_
   97          << std::endl;
   98  
   99      if (
  100          response.status_ ==
  101          booster::robot::
  102              TrainedTrajStatus::kIdle)
  103      {
  104          std::cout
  105              << "state=IDLE"
  106              << std::endl;
  107      }
  108      else if (
  109          response.status_ ==
  110          booster::robot::
  111              TrainedTrajStatus::kRunning)
  112      {
  113          std::cout
  114              << "state=RUNNING"
  115              << std::endl;
  116      }
  117      else
  118      {
  119          std::cout
  120              << "state=UNKNOWN"
  121              << std::endl;
  122      }
  123  
  124      std::cout
  125          << "commands_sent=0"
  126          << std::endl;
  127  
  128      std::cout
  129          << "[PASS] trained trajectory status query"
  130          << std::endl;
  131  
  132      return 0;
  133  }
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
| 7 | #include &lt;booster/robot/common/robot_shared.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/robot_shared.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; " &lt;iface&gt; [domain_id]" | JSX or markup | Contributes &lt;&lt; " &lt;iface&gt; [domain_id]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | ? std::stoi(argv[2]) | Call, signature or argument list | Uses std::stoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::stoi |
| 28 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; " BOOSTER T2 SECTION 27 REAL PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 SECTION 27 REAL PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; " TRAINED TRAJECTORY STATUS ONLY\\n" | JSX or markup | Contributes &lt;&lt; " TRAINED TRAJECTORY STATUS ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=" &lt;&lt; interface &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=" &lt;&lt; domain_id &lt;&lt; "\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; "commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | &lt;&lt; "LoadCustomTrainedTraj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "LoadCustomTrainedTraj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; "ActivateCustomTrainedTraj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ActivateCustomTrainedTraj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | &lt;&lt; "UnloadCustomTrainedTraj_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "UnloadCustomTrainedTraj_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; "RecordTrajectory_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "RecordTrajectory_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | &lt;&lt; "ReplayTrajectory_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ReplayTrajectory_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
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
| 64 | booster::robot::b1:: | Statement / continuation | Contributes booster::robot::b1:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | GetTrainedTrajStatusResponse response; | Statement / continuation | Contributes GetTrainedTrajStatusResponse response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | client.GetTrainedTrajStatus( | Call, signature or argument list | Uses client.GetTrainedTrajStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.GetTrainedTrajStatus |
| 69 | response); | Statement / continuation | Contributes response); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | &lt;&lt; "GetTrainedTrajStatus rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "GetTrainedTrajStatus rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | if (rc != 0) | Branch, loop or handler | Controls the following block with if (rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 77 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | &lt;&lt; "[REVIEW] trained trajectory status query failed" | JSX or markup | Contributes &lt;&lt; "[REVIEW] trained trajectory status query failed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | const int status_value = | Statement / continuation | Contributes const int status_value = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 87 | response.status_); | Statement / continuation | Contributes response.status_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | &lt;&lt; status_value | JSX or markup | Contributes &lt;&lt; status_value to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | &lt;&lt; "traj_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "traj_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | &lt;&lt; response.traj_id_ | JSX or markup | Contributes &lt;&lt; response.traj_id_ to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 100 | response.status_ == | Statement / continuation | Contributes response.status_ == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | booster::robot:: | Statement / continuation | Contributes booster::robot:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | TrainedTrajStatus::kIdle) | Statement / continuation | Contributes TrainedTrajStatus::kIdle) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | &lt;&lt; "state=IDLE" | Assignment / declaration | Sets or initializes state with &lt;&lt; "state=IDLE". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | else if ( | Branch, loop or handler | Controls the following block with else if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 109 | response.status_ == | Statement / continuation | Contributes response.status_ == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | booster::robot:: | Statement / continuation | Contributes booster::robot:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | TrainedTrajStatus::kRunning) | Statement / continuation | Contributes TrainedTrajStatus::kRunning) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | &lt;&lt; "state=RUNNING" | Assignment / declaration | Sets or initializes state with &lt;&lt; "state=RUNNING". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | &lt;&lt; "state=UNKNOWN" | Assignment / declaration | Sets or initializes state with &lt;&lt; "state=UNKNOWN". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | &lt;&lt; "commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | &lt;&lt; "[PASS] trained trajectory status query" | JSX or markup | Contributes &lt;&lt; "[PASS] trained trajectory status query" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-854db789d5380b"></a>

#### 10.1215 Booster_T2/tools/booster_real_turning_motion_probe.cpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 417 lines.
- Role booster real turning motion probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
   70  
   71          std::cout
   72              << prefix
   73              << ".action_count="
   74              << status.current_actions_.size()
   75              << std::endl;
   76      }
   77  }
   78  
   79  bool StopRobot(
   80      booster::robot::b1::B1LocoClient& client,
   81      const std::string& label)
   82  {
   83      const int32_t rc =
   84          client.Move(
   85              0.0F,
   86              0.0F,
   87              0.0F);
   88  
   89      std::cout
   90          << label
   91          << "_stop_rpc_code="
   92          << rc
   93          << std::endl;
   94  
   95      return RpcOk(rc);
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
  109              << "Default:\n"
  110              << "  status-only; no turning command\n\n"
  111              << "Physical test:\n"
  112              << "  add --execute\n";
  113  
  114          return 1;
  115      }
  116  
  117      const std::string interface =
  118          argv[1];
  119  
  120      const int domain_id =
  121          argc >= 3
  122              ? std::atoi(argv[2])
  123              : 0;
  124  
  125      bool execute = false;
  126  
  127      for (int i = 3; i < argc; ++i)
  128      {
  129          if (
  130              std::string(argv[i]) ==
  131              "--execute")
  132          {
  133              execute = true;
  134          }
  135      }
  136  
  137      /*
  138       * Development test only.
  139       * Not asserted as the robot's maximum yaw rate.
  140       */
  141      constexpr float kTestYawRate =
  142          0.20F;
  143  
  144      constexpr int kTurnDurationMs =
  145          1000;
  146  
  147      std::cout
  148          << "============================================================\n"
  149          << " BOOSTER T2 REAL TURNING MOTION PROBE\n"
  150          << "============================================================\n"
  151          << "interface="
  152          << interface
  153          << "\n"
  154          << "domain_id="
  155          << domain_id
  156          << "\n"
  157          << "execute="
  158          << execute
  159          << "\n"
  160          << "test_yaw_rate_rad_s="
  161          << kTestYawRate
  162          << "\n"
  163          << "test_duration_ms="
  164          << kTurnDurationMs
  165          << "\n"
  166          << "development_mapping=+vyaw LEFT_CCW / -vyaw RIGHT_CW\n"
  167          << "physical_mapping_validation=pending\n"
  168          << "low_level_publishers=0\n"
  169          << "joint_ctrl_used=false\n"
  170          << "custom_gait=false\n"
  171          << "============================================================"
  172          << std::endl;
  173  
  174      booster::robot::ChannelFactory::Instance()->Init(
  175          domain_id,
  176          interface);
  177  
  178      booster::robot::b1::B1LocoClient client;
  179  
  180      client.Init();
  181  
  182      std::cout
  183          << "Waiting for Loco service..."
  184          << std::endl;
  185  
  186      if (!client.WaitForService(3000))
  187      {
  188          std::cout
  189              << "[REAL TEST NOT READY] "
  190              << "B1LocoClient service unavailable"
  191              << std::endl;
  192  
  193          return 2;
  194      }
  195  
  196      std::cout
  197          << "[PASS] B1LocoClient service available"
  198          << std::endl;
  199  
  200      PrintStatus(
  201          client,
  202          "before");
  203  
  204      if (!execute)
  205      {
  206          std::cout
  207              << "[PASS] REAL DRY-RUN"
  208              << std::endl;
  209  
  210          std::cout
  211              << "motion_commands_sent=0"
  212              << std::endl;
  213  
  214          return 0;
  215      }
  216  
  217      std::cout
  218          << "============================================================"
  219          << std::endl;
  220  
  221      std::cout
  222          << " PHYSICAL TURNING ENABLED"
  223          << std::endl;
  224  
  225      std::cout
  226          << "============================================================"
  227          << std::endl;
  228  
  229      std::cout
  230          << "Step 1: ChangeMode(kWalking)"
  231          << std::endl;
  232  
  233      const int32_t walking_rc =
  234          client.ChangeMode(
  235              booster::robot::RobotMode::kWalking);
  236  
  237      std::cout
  238          << "walking_mode_rpc_code="
  239          << walking_rc
  240          << std::endl;
  241  
  242      if (!RpcOk(walking_rc))
  243      {
  244          std::cerr
  245              << "[FAIL] ChangeMode(kWalking)"
  246              << std::endl;
  247  
  248          return 3;
  249      }
  250  
  251      std::this_thread::sleep_for(
  252          std::chrono::milliseconds(1500));
  253  
  254      PrintStatus(
  255          client,
  256          "walking");
  257  
  258      /*
  259       * Development convention:
  260       * +vyaw intended LEFT / CCW.
  261       */
  262      std::cout
  263          << "Step 2: intended LEFT / CCW (+vyaw)"
  264          << std::endl;
  265  
  266      const int32_t left_rc =
  267          client.Move(
  268              0.0F,
  269              0.0F,
  270              +kTestYawRate);
  271  
  272      std::cout
  273          << "left_turn_rpc_code="
  274          << left_rc
  275          << std::endl;
  276  
  277      if (!RpcOk(left_rc))
  278      {
  279          StopRobot(
  280              client,
  281              "left_failure");
  282  
  283          std::cerr
  284              << "[FAIL] intended-left turn"
  285              << std::endl;
  286  
  287          return 4;
  288      }
  289  
  290      std::this_thread::sleep_for(
  291          std::chrono::milliseconds(
  292              kTurnDurationMs));
  293  
  294      if (!StopRobot(
  295              client,
  296              "left"))
  297      {
  298          std::cerr
  299              << "[FAIL] stop after left turn"
  300              << std::endl;
  301  
  302          return 5;
  303      }
  304  
  305      std::this_thread::sleep_for(
  306          std::chrono::milliseconds(1500));
  307  
  308      /*
  309       * Development convention:
  310       * -vyaw intended RIGHT / CW.
  311       */
  312      std::cout
  313          << "Step 3: intended RIGHT / CW (-vyaw)"
  314          << std::endl;
  315  
  316      const int32_t right_rc =
  317          client.Move(
  318              0.0F,
  319              0.0F,
  320              -kTestYawRate);
  321  
  322      std::cout
  323          << "right_turn_rpc_code="
  324          << right_rc
  325          << std::endl;
  326  
  327      if (!RpcOk(right_rc))
  328      {
  329          StopRobot(
  330              client,
  331              "right_failure");
  332  
  333          std::cerr
  334              << "[FAIL] intended-right turn"
  335              << std::endl;
  336  
  337          return 6;
  338      }
  339  
  340      std::this_thread::sleep_for(
  341          std::chrono::milliseconds(
  342              kTurnDurationMs));
  343  
  344      if (!StopRobot(
  345              client,
  346              "right"))
  347      {
  348          std::cerr
  349              << "[FAIL] stop after right turn"
  350              << std::endl;
  351  
  352          return 7;
  353      }
  354  
  355      std::this_thread::sleep_for(
  356          std::chrono::milliseconds(1000));
  357  
  358      PrintStatus(
  359          client,
  360          "after");
  361  
  362      std::cout
  363          << "Step 4: Return to kPrepare"
  364          << std::endl;
  365  
  366      const int32_t prepare_rc =
  367          client.ChangeMode(
  368              booster::robot::RobotMode::kPrepare);
  369  
  370      std::cout
  371          << "prepare_rpc_code="
  372          << prepare_rc
  373          << std::endl;
  374  
  375      if (!RpcOk(prepare_rc))
  376      {
  377          std::cerr
  378              << "[WARN] Could not return to kPrepare"
  379              << std::endl;
  380  
  381          return 8;
  382      }
  383  
  384      std::cout
  385          << "[PASS] walking mode accepted"
  386          << std::endl;
  387  
  388      std::cout
  389          << "[PASS] +vyaw command accepted"
  390          << std::endl;
  391  
  392      std::cout
  393          << "[PASS] stop after +vyaw accepted"
  394          << std::endl;
  395  
  396      std::cout
  397          << "[PASS] -vyaw command accepted"
  398          << std::endl;
  399  
  400      std::cout
  401          << "[PASS] stop after -vyaw accepted"
  402          << std::endl;
  403  
  404      std::cout
  405          << "[PASS] returned to kPrepare"
  406          << std::endl;
  407  
  408      std::cout
  409          << "[IMPORTANT] Physically confirm yaw direction signs."
  410          << std::endl;
  411  
  412      std::cout
  413          << "[PASS] Section 15 real API path"
  414          << std::endl;
  415  
  416      return 0;
  417  }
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
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | &lt;&lt; prefix | JSX or markup | Contributes &lt;&lt; prefix to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | &lt;&lt; ".action_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; ".action_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | &lt;&lt; status.current_actions_.size() | Call, signature or argument list | Uses status.current_actions_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status.current_actions_.size |
| 75 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | bool StopRobot( | Call, signature or argument list | Uses StopRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StopRobot |
| 80 | booster::robot::b1::B1LocoClient& client, | Statement / continuation | Contributes booster::robot::b1::B1LocoClient& client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | const std::string& label) | Statement / continuation | Contributes const std::string& label) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 85 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | 0.0F); | Statement / continuation | Contributes 0.0F); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | &lt;&lt; label | JSX or markup | Contributes &lt;&lt; label to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; "_stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "_stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | &lt;&lt; rc | JSX or markup | Contributes &lt;&lt; rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | return RpcOk(rc); | Control transfer | Executes return RpcOk(rc); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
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
| 109 | &lt;&lt; "Default:\\n" | JSX or markup | Contributes &lt;&lt; "Default:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; "  status-only; no turning command\\n\\n" | JSX or markup | Contributes &lt;&lt; " status-only; no turning command\\n\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "Physical test:\\n" | JSX or markup | Contributes &lt;&lt; "Physical test:\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; "  add --execute\\n"; | JSX or markup | Contributes &lt;&lt; " add --execute\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | const std::string interface = | Statement / continuation | Contributes const std::string interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | const int domain_id = | Statement / continuation | Contributes const int domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | argc &gt;= 3 | Statement / continuation | Contributes argc &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | ? std::atoi(argv[2]) | Call, signature or argument list | Uses std::atoi in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::atoi |
| 123 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | for (int i = 3; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 3; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 128 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 131 | "--execute") | Statement / continuation | Contributes "--execute") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | execute = true; | Assignment / declaration | Sets or initializes state with execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | * Development test only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | * Not asserted as the robot's maximum yaw rate. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | constexpr float kTestYawRate = | Statement / continuation | Contributes constexpr float kTestYawRate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | 0.20F; | Statement / continuation | Contributes 0.20F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | constexpr int kTurnDurationMs = | Statement / continuation | Contributes constexpr int kTurnDurationMs = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | &lt;&lt; " BOOSTER T2 REAL TURNING MOTION PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REAL TURNING MOTION PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; "interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 152 | &lt;&lt; interface | JSX or markup | Contributes &lt;&lt; interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 155 | &lt;&lt; domain_id | JSX or markup | Contributes &lt;&lt; domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; "execute=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "execute=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 158 | &lt;&lt; execute | JSX or markup | Contributes &lt;&lt; execute to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; "test_yaw_rate_rad_s=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_yaw_rate_rad_s=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 161 | &lt;&lt; kTestYawRate | JSX or markup | Contributes &lt;&lt; kTestYawRate to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 163 | &lt;&lt; "test_duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "test_duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | &lt;&lt; kTurnDurationMs | JSX or markup | Contributes &lt;&lt; kTurnDurationMs to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;&lt; "development_mapping=+vyaw LEFT_CCW / -vyaw RIGHT_CW\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "development_mapping=+vyaw LEFT_CCW / -vyaw RIGHT_CW\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 167 | &lt;&lt; "physical_mapping_validation=pending\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "physical_mapping_validation=pending\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 168 | &lt;&lt; "low_level_publishers=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "low_level_publishers=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 169 | &lt;&lt; "joint_ctrl_used=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "joint_ctrl_used=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 170 | &lt;&lt; "custom_gait=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "custom_gait=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 175 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | interface); | Statement / continuation | Contributes interface); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | booster::robot::b1::B1LocoClient client; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | client.Init(); | Call, signature or argument list | Uses client.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Init |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | &lt;&lt; "Waiting for Loco service..." | JSX or markup | Contributes &lt;&lt; "Waiting for Loco service..." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | if (!client.WaitForService(3000)) | Branch, loop or handler | Controls the following block with if (!client.WaitForService(3000)). | Can change which calls and state updates execute. | Enclosing implementation |
| 187 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 | &lt;&lt; "B1LocoClient service unavailable" | JSX or markup | Contributes &lt;&lt; "B1LocoClient service unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 194 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | &lt;&lt; "[PASS] B1LocoClient service available" | JSX or markup | Contributes &lt;&lt; "[PASS] B1LocoClient service available" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 201 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | "before"); | Statement / continuation | Contributes "before"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | if (!execute) | Branch, loop or handler | Controls the following block with if (!execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 205 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | &lt;&lt; "[PASS] REAL DRY-RUN" | JSX or markup | Contributes &lt;&lt; "[PASS] REAL DRY-RUN" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 215 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 219 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | &lt;&lt; " PHYSICAL TURNING ENABLED" | JSX or markup | Contributes &lt;&lt; " PHYSICAL TURNING ENABLED" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 223 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 227 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | &lt;&lt; "Step 1: ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 231 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | const int32_t walking_rc = | Statement / continuation | Contributes const int32_t walking_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 235 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | &lt;&lt; "walking_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "walking_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 239 | &lt;&lt; walking_rc | JSX or markup | Contributes &lt;&lt; walking_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 240 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | if (!RpcOk(walking_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(walking_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 243 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | &lt;&lt; "[FAIL] ChangeMode(kWalking)" | Call, signature or argument list | Uses ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ChangeMode |
| 246 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 249 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 252 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 255 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | "walking"); | Statement / continuation | Contributes "walking"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 259 | * Development convention: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 260 | * +vyaw intended LEFT / CCW. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 261 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | &lt;&lt; "Step 2: intended LEFT / CCW (+vyaw)" | Call, signature or argument list | Uses CCW in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CCW |
| 264 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | const int32_t left_rc = | Statement / continuation | Contributes const int32_t left_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 268 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | +kTestYawRate); | Statement / continuation | Contributes +kTestYawRate); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | &lt;&lt; "left_turn_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "left_turn_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 274 | &lt;&lt; left_rc | JSX or markup | Contributes &lt;&lt; left_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 275 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | if (!RpcOk(left_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(left_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 278 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | StopRobot( | Call, signature or argument list | Uses StopRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StopRobot |
| 280 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | "left_failure"); | Statement / continuation | Contributes "left_failure"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | &lt;&lt; "[FAIL] intended-left turn" | JSX or markup | Contributes &lt;&lt; "[FAIL] intended-left turn" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 285 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 288 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 291 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 292 | kTurnDurationMs)); | Statement / continuation | Contributes kTurnDurationMs)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | if (!StopRobot( | Branch, loop or handler | Controls the following block with if (!StopRobot(. | Can change which calls and state updates execute. | Enclosing implementation |
| 295 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | "left")) | Statement / continuation | Contributes "left")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | &lt;&lt; "[FAIL] stop after left turn" | JSX or markup | Contributes &lt;&lt; "[FAIL] stop after left turn" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 300 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | return 5; | Control transfer | Executes return 5; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 303 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 306 | std::chrono::milliseconds(1500)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 309 | * Development convention: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 310 | * -vyaw intended RIGHT / CW. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 311 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 312 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | &lt;&lt; "Step 3: intended RIGHT / CW (-vyaw)" | Call, signature or argument list | Uses CW in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CW |
| 314 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | const int32_t right_rc = | Statement / continuation | Contributes const int32_t right_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | client.Move( | Call, signature or argument list | Uses client.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.Move |
| 318 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | -kTestYawRate); | Statement / continuation | Contributes -kTestYawRate); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | &lt;&lt; "right_turn_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "right_turn_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 324 | &lt;&lt; right_rc | JSX or markup | Contributes &lt;&lt; right_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 325 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | if (!RpcOk(right_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(right_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 328 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | StopRobot( | Call, signature or argument list | Uses StopRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StopRobot |
| 330 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | "right_failure"); | Statement / continuation | Contributes "right_failure"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | &lt;&lt; "[FAIL] intended-right turn" | JSX or markup | Contributes &lt;&lt; "[FAIL] intended-right turn" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 335 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | return 6; | Control transfer | Executes return 6; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 338 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 341 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 342 | kTurnDurationMs)); | Statement / continuation | Contributes kTurnDurationMs)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | if (!StopRobot( | Branch, loop or handler | Controls the following block with if (!StopRobot(. | Can change which calls and state updates execute. | Enclosing implementation |
| 345 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | "right")) | Statement / continuation | Contributes "right")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | &lt;&lt; "[FAIL] stop after right turn" | JSX or markup | Contributes &lt;&lt; "[FAIL] stop after right turn" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 350 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | return 7; | Control transfer | Executes return 7; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 353 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 356 | std::chrono::milliseconds(1000)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | PrintStatus( | Call, signature or argument list | Uses PrintStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PrintStatus |
| 359 | client, | Statement / continuation | Contributes client, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | "after"); | Statement / continuation | Contributes "after"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | &lt;&lt; "Step 4: Return to kPrepare" | JSX or markup | Contributes &lt;&lt; "Step 4: Return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 364 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | const int32_t prepare_rc = | Statement / continuation | Contributes const int32_t prepare_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | client.ChangeMode( | Call, signature or argument list | Uses client.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client.ChangeMode |
| 368 | booster::robot::RobotMode::kPrepare); | Statement / continuation | Contributes booster::robot::RobotMode::kPrepare); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | &lt;&lt; "prepare_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "prepare_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 372 | &lt;&lt; prepare_rc | JSX or markup | Contributes &lt;&lt; prepare_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 373 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | if (!RpcOk(prepare_rc)) | Branch, loop or handler | Controls the following block with if (!RpcOk(prepare_rc)). | Can change which calls and state updates execute. | Enclosing implementation |
| 376 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 377 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | &lt;&lt; "[WARN] Could not return to kPrepare" | JSX or markup | Contributes &lt;&lt; "[WARN] Could not return to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 379 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 381 | return 8; | Control transfer | Executes return 8; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 382 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 383 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 384 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | &lt;&lt; "[PASS] walking mode accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] walking mode accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 386 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 387 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 388 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 389 | &lt;&lt; "[PASS] +vyaw command accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] +vyaw command accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 390 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 391 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 392 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | &lt;&lt; "[PASS] stop after +vyaw accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] stop after +vyaw accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 394 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 397 | &lt;&lt; "[PASS] -vyaw command accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] -vyaw command accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 398 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | &lt;&lt; "[PASS] stop after -vyaw accepted" | JSX or markup | Contributes &lt;&lt; "[PASS] stop after -vyaw accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 402 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | &lt;&lt; "[PASS] returned to kPrepare" | JSX or markup | Contributes &lt;&lt; "[PASS] returned to kPrepare" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 406 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 | &lt;&lt; "[IMPORTANT] Physically confirm yaw direction signs." | JSX or markup | Contributes &lt;&lt; "[IMPORTANT] Physically confirm yaw direction signs." to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 410 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 413 | &lt;&lt; "[PASS] Section 15 real API path" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 15 real API path" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 414 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 417 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3da2a59d5ba3dc"></a>

#### 10.1216 Booster_T2/tools/booster_remote_controller.cpp

- Package and format — · cpp · mode depends on caller. 64 lines.
- Role booster remote controller — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/remote_controller_formatter.hpp](part_076.md#f-12cbd10ea6350f), [Booster_T2/include/booster_t2/remote_controller_monitor.hpp](part_076.md#f-1f43e5aba84256), [Booster_T2/include/booster_t2/remote_controller_service.hpp](part_076.md#f-9e09f21f89e48f), [Booster_T2/include/booster_t2/remote_controller_validator.hpp](part_076.md#f-07de86e391abf5).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/remote_controller_formatter.hpp"
    5  #include "booster_t2/remote_controller_monitor.hpp"
    6  #include "booster_t2/remote_controller_service.hpp"
    7  #include "booster_t2/remote_controller_validator.hpp"
    8  
    9  int main(int argc, char** argv)
   10  {
   11      bool json = false;
   12  
   13      if (
   14          argc >= 2 &&
   15          std::string(argv[1]) == "--json")
   16      {
   17          json = true;
   18      }
   19  
   20      booster_t2::RemoteControllerService service;
   21  
   22      auto sample =
   23          service.read(
   24              booster_t2::StartupProfile::MOCK);
   25  
   26      booster_t2::RemoteControllerMonitor monitor;
   27  
   28      auto status =
   29          monitor.evaluate(
   30              sample,
   31              1200000000ULL);
   32  
   33      booster_t2::RemoteControllerValidator validator;
   34  
   35      auto validation =
   36          validator.validate(sample);
   37  
   38      booster_t2::RemoteControllerFormatter formatter;
   39  
   40      if (json)
   41      {
   42          std::cout
   43              << formatter.toJson(
   44                     sample,
   45                     status,
   46                     validation)
   47              << std::endl;
   48      }
   49      else
   50      {
   51          std::cout
   52              << formatter.toText(
   53                     sample,
   54                     status,
   55                     validation);
   56      }
   57  
   58      return
   59          status.health ==
   60                      booster_t2::RemoteControllerHealth::OK &&
   61                  validation.overall_valid
   62              ? 0
   63              : 1;
   64  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/remote_controller_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/remote_controller_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/remote_controller_service.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/remote_controller_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | argc &gt;= 2 && | Statement / continuation | Contributes argc &gt;= 2 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | std::string(argv[1]) == "--json") | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | booster_t2::RemoteControllerService service; | Statement / continuation | Contributes booster_t2::RemoteControllerService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | auto sample = | Statement / continuation | Contributes auto sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | service.read( | Call, signature or argument list | Uses service.read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.read |
| 24 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | booster_t2::RemoteControllerMonitor monitor; | Statement / continuation | Contributes booster_t2::RemoteControllerMonitor monitor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | auto status = | Statement / continuation | Contributes auto status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 30 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | booster_t2::RemoteControllerValidator validator; | Statement / continuation | Contributes booster_t2::RemoteControllerValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | auto validation = | Statement / continuation | Contributes auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | validator.validate(sample); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | booster_t2::RemoteControllerFormatter formatter; | Statement / continuation | Contributes booster_t2::RemoteControllerFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | &lt;&lt; formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 44 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | status, | Statement / continuation | Contributes status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | validation) | Statement / continuation | Contributes validation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | &lt;&lt; formatter.toText( | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 53 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | status, | Statement / continuation | Contributes status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | validation); | Statement / continuation | Contributes validation); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | status.health == | Statement / continuation | Contributes status.health == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | booster_t2::RemoteControllerHealth::OK && | Statement / continuation | Contributes booster_t2::RemoteControllerHealth::OK && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | validation.overall_valid | Statement / continuation | Contributes validation.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-d64717f0d0ed85"></a>

#### 10.1217 Booster_T2/tools/booster_replay.cpp

- Package and format — · cpp · mode depends on caller. 130 lines.
- Role booster replay — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/replay_engine.hpp](part_076.md#f-c8b1ff1acc8aa5), [Booster_T2/include/booster_t2/replay_formatter.hpp](part_076.md#f-7ba2e92b1dd4f7), [Booster_T2/include/booster_t2/replay_loader.hpp](part_076.md#f-eef388a89a1254), [Booster_T2/include/booster_t2/replay_validator.hpp](part_076.md#f-0feb81e168fc16).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  
    4  #include "booster_t2/replay_loader.hpp"
    5  #include "booster_t2/replay_validator.hpp"
    6  #include "booster_t2/replay_engine.hpp"
    7  #include "booster_t2/replay_formatter.hpp"
    8  
    9  
   10  
   11  using namespace booster_t2;
   12  
   13  
   14  
   15  int main(
   16      int argc,
   17      char** argv
   18  )
   19  {
   20  
   21      std::cout
   22          << "============================================================\n"
   23          << " BOOSTER T2 REPLAY CLI\n"
   24          << " OFFLINE TELEMETRY ONLY\n"
   25          << "============================================================\n";
   26  
   27  
   28      if(argc < 2)
   29      {
   30          std::cout
   31              << "usage: booster_replay <file>\n";
   32  
   33          return 1;
   34      }
   35  
   36  
   37  
   38      ReplayLoader loader;
   39  
   40  
   41      if(!loader.Load(argv[1]))
   42      {
   43  
   44          std::cout
   45              << "[FAIL] cannot load replay file\n";
   46  
   47          return 2;
   48      }
   49  
   50  
   51  
   52      ReplayValidator validator;
   53  
   54  
   55      auto result =
   56          validator.Validate(
   57              loader.Artifact(),
   58              loader.Frames()
   59          );
   60  
   61  
   62  
   63      if(!result.valid)
   64      {
   65  
   66          std::cout
   67              << "[FAIL] validation: "
   68              << result.reason
   69              << "\n";
   70  
   71          return 3;
   72      }
   73  
   74  
   75  
   76      ReplayEngine engine;
   77  
   78  
   79      if(!engine.Load(
   80          loader.Frames()))
   81      {
   82          return 4;
   83      }
   84  
   85  
   86  
   87      engine.Start();
   88  
   89  
   90  
   91      std::cout
   92          << "file="
   93          << loader.Artifact().replay_file_path
   94          << "\n";
   95  
   96  
   97      std::cout
   98          << "frames="
   99          << loader.Artifact().frame_count
  100          << "\n";
  101  
  102  
  103  
  104      const auto* frame =
  105          engine.CurrentFrame();
  106  
  107  
  108  
  109      if(frame)
  110      {
  111  
  112          std::cout
  113              << ReplayFormatter::FormatFrame(
  114                  *frame)
  115              << "\n";
  116  
  117      }
  118  
  119  
  120  
  121      std::cout
  122          << "state="
  123          << ReplayFormatter::FormatState(
  124              engine.State())
  125          << "\n";
  126  
  127  
  128      return 0;
  129  
  130  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/replay_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/replay_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/replay_engine.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_engine.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/replay_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 16 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | char** argv | Statement / continuation | Contributes char** argv to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; " BOOSTER T2 REPLAY CLI\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REPLAY CLI\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; " OFFLINE TELEMETRY ONLY\\n" | JSX or markup | Contributes &lt;&lt; " OFFLINE TELEMETRY ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "============================================================\\n"; | JSX or markup | Contributes &lt;&lt; "============================================================\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | if(argc &lt; 2) | Branch, loop or handler | Controls the following block with if(argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | &lt;&lt; "usage: booster_replay &lt;file&gt;\\n"; | JSX or markup | Contributes &lt;&lt; "usage: booster_replay &lt;file&gt;\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | ReplayLoader loader; | Statement / continuation | Contributes ReplayLoader loader; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if(!loader.Load(argv[1])) | Branch, loop or handler | Controls the following block with if(!loader.Load(argv[1])). | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; "[FAIL] cannot load replay file\\n"; | JSX or markup | Contributes &lt;&lt; "[FAIL] cannot load replay file\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | ReplayValidator validator; | Statement / continuation | Contributes ReplayValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | validator.Validate( | Call, signature or argument list | Uses validator.Validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.Validate |
| 57 | loader.Artifact(), | Call, signature or argument list | Uses loader.Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Artifact |
| 58 | loader.Frames() | Call, signature or argument list | Uses loader.Frames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Frames |
| 59 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | if(!result.valid) | Branch, loop or handler | Controls the following block with if(!result.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | &lt;&lt; "[FAIL] validation: " | JSX or markup | Contributes &lt;&lt; "[FAIL] validation: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; result.reason | JSX or markup | Contributes &lt;&lt; result.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | ReplayEngine engine; | Statement / continuation | Contributes ReplayEngine engine; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | if(!engine.Load( | Branch, loop or handler | Controls the following block with if(!engine.Load(. | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | loader.Frames())) | Call, signature or argument list | Uses loader.Frames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Frames |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | engine.Start(); | Call, signature or argument list | Uses engine.Start in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | engine.Start |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | &lt;&lt; "file=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "file=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 | &lt;&lt; loader.Artifact().replay_file_path | Call, signature or argument list | Uses loader.Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Artifact |
| 94 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | &lt;&lt; "frames=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "frames=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | &lt;&lt; loader.Artifact().frame_count | Call, signature or argument list | Uses loader.Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Artifact |
| 100 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | const auto* frame = | Statement / continuation | Contributes const auto* frame = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | engine.CurrentFrame(); | Call, signature or argument list | Uses engine.CurrentFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | engine.CurrentFrame |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | if(frame) | Branch, loop or handler | Controls the following block with if(frame). | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | &lt;&lt; ReplayFormatter::FormatFrame( | Call, signature or argument list | Uses ReplayFormatter::FormatFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayFormatter::FormatFrame |
| 114 | *frame) | Statement / continuation | Contributes *frame) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | &lt;&lt; "state=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "state=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | &lt;&lt; ReplayFormatter::FormatState( | Call, signature or argument list | Uses ReplayFormatter::FormatState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayFormatter::FormatState |
| 124 | engine.State()) | Call, signature or argument list | Uses engine.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | engine.State |
| 125 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2df450308efe37"></a>

#### 10.1218 Booster_T2/tools/booster_state_machine.cpp

- Package and format — · cpp · mode depends on caller. 113 lines.
- Role booster state machine — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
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
   11  int main()
   12  {
   13      std::cout
   14          << "============================================================\n"
   15          << " BOOSTER T2 APPLICATION STATE MACHINE\n"
   16          << " OFFLINE / SUPERVISORY LOGIC ONLY\n"
   17          << "============================================================\n";
   18  
   19  
   20      ApplicationStateMachine machine;
   21  
   22  
   23      std::cout
   24          << ApplicationStateFormatter::FormatState(
   25                 machine)
   26          << std::endl;
   27  
   28  
   29      const struct
   30      {
   31          ApplicationState state;
   32  
   33          const char* reason;
   34      }
   35      demo[] =
   36      {
   37          {
   38              ApplicationState::IDLE,
   39              "startup complete"
   40          },
   41          {
   42              ApplicationState::READY,
   43              "application ready"
   44          },
   45          {
   46              ApplicationState::ACTIVE,
   47              "task started"
   48          },
   49          {
   50              ApplicationState::PAUSED,
   51              "operator pause"
   52          },
   53          {
   54              ApplicationState::ACTIVE,
   55              "operator resume"
   56          },
   57          {
   58              ApplicationState::READY,
   59              "task completed"
   60          },
   61          {
   62              ApplicationState::SHUTDOWN,
   63              "application shutdown"
   64          }
   65      };
   66  
   67  
   68      for(const auto& item : demo)
   69      {
   70          const bool accepted =
   71              machine.TransitionTo(
   72                  item.state,
   73                  item.reason);
   74  
   75  
   76          const auto& history =
   77              machine.History();
   78  
   79  
   80          if(!history.empty())
   81          {
   82              std::cout
   83                  << ApplicationStateFormatter::
   84                         FormatTransition(
   85                             history.back())
   86                  << std::endl;
   87          }
   88  
   89  
   90          if(!accepted)
   91          {
   92              std::cout
   93                  << "[FAIL] demo transition rejected"
   94                  << std::endl;
   95  
   96              return 1;
   97          }
   98      }
   99  
  100  
  101      std::cout
  102          << ApplicationStateFormatter::FormatState(
  103                 machine)
  104          << std::endl;
  105  
  106  
  107      std::cout
  108          << "[PASS] state machine CLI"
  109          << std::endl;
  110  
  111  
  112      return 0;
  113  }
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
| 11 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; " BOOSTER T2 APPLICATION STATE MACHINE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 APPLICATION STATE MACHINE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; " OFFLINE / SUPERVISORY LOGIC ONLY\\n" | JSX or markup | Contributes &lt;&lt; " OFFLINE / SUPERVISORY LOGIC ONLY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; "============================================================\\n"; | JSX or markup | Contributes &lt;&lt; "============================================================\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | ApplicationStateMachine machine; | Statement / continuation | Contributes ApplicationStateMachine machine; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | &lt;&lt; ApplicationStateFormatter::FormatState( | Call, signature or argument list | Uses ApplicationStateFormatter::FormatState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateFormatter::FormatState |
| 25 | machine) | Statement / continuation | Contributes machine) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | const struct | Statement / continuation | Contributes const struct to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | ApplicationState state; | Statement / continuation | Contributes ApplicationState state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | const char* reason; | Statement / continuation | Contributes const char* reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | demo[] = | Statement / continuation | Contributes demo[] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | ApplicationState::IDLE, | Statement / continuation | Contributes ApplicationState::IDLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "startup complete" | Statement / continuation | Contributes "startup complete" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | ApplicationState::READY, | Statement / continuation | Contributes ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "application ready" | Statement / continuation | Contributes "application ready" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | ApplicationState::ACTIVE, | Statement / continuation | Contributes ApplicationState::ACTIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "task started" | Statement / continuation | Contributes "task started" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | ApplicationState::PAUSED, | Statement / continuation | Contributes ApplicationState::PAUSED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "operator pause" | Statement / continuation | Contributes "operator pause" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | ApplicationState::ACTIVE, | Statement / continuation | Contributes ApplicationState::ACTIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "operator resume" | Statement / continuation | Contributes "operator resume" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | ApplicationState::READY, | Statement / continuation | Contributes ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | "task completed" | Statement / continuation | Contributes "task completed" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | ApplicationState::SHUTDOWN, | Statement / continuation | Contributes ApplicationState::SHUTDOWN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | "application shutdown" | Statement / continuation | Contributes "application shutdown" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | for(const auto& item : demo) | Branch, loop or handler | Controls the following block with for(const auto& item : demo). | Can change which calls and state updates execute. | Enclosing implementation |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | const bool accepted = | Statement / continuation | Contributes const bool accepted = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 72 | item.state, | Statement / continuation | Contributes item.state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | item.reason); | Statement / continuation | Contributes item.reason); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | const auto& history = | Statement / continuation | Contributes const auto& history = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | machine.History(); | Call, signature or argument list | Uses machine.History in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.History |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | if(!history.empty()) | Branch, loop or handler | Controls the following block with if(!history.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | &lt;&lt; ApplicationStateFormatter:: | JSX or markup | Contributes &lt;&lt; ApplicationStateFormatter:: to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | FormatTransition( | Call, signature or argument list | Uses FormatTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatTransition |
| 85 | history.back()) | Call, signature or argument list | Uses history.back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | history.back |
| 86 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | if(!accepted) | Branch, loop or handler | Controls the following block with if(!accepted). | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | &lt;&lt; "[FAIL] demo transition rejected" | JSX or markup | Contributes &lt;&lt; "[FAIL] demo transition rejected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | &lt;&lt; ApplicationStateFormatter::FormatState( | Call, signature or argument list | Uses ApplicationStateFormatter::FormatState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateFormatter::FormatState |
| 103 | machine) | Statement / continuation | Contributes machine) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | &lt;&lt; "[PASS] state machine CLI" | JSX or markup | Contributes &lt;&lt; "[PASS] state machine CLI" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 113 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-9fac7081f876fe"></a>

#### 10.1219 Booster_T2/tools/booster_telemetry_logger.cpp

- Package and format — · cpp · mode depends on caller. 86 lines.
- Role booster telemetry logger — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/telemetry_formatter.hpp](part_076.md#f-fe7c642f2cbcea), [Booster_T2/include/booster_t2/telemetry_logger.hpp](part_076.md#f-df5a156069d95c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cstdint>
    2  #include <iostream>
    3  #include <string>
    4  
    5  #include "booster_t2/telemetry_formatter.hpp"
    6  #include "booster_t2/telemetry_logger.hpp"
    7  
    8  int main(
    9      int argc,
   10      char** argv)
   11  {
   12      using namespace booster_t2;
   13  
   14      const std::string path =
   15          argc >= 2
   16              ? argv[1]
   17              : "logs/telemetry/telemetry.jsonl";
   18  
   19      TelemetryLoggerConfig config;
   20  
   21      config.path = path;
   22  
   23      TelemetryLogger logger(config);
   24      TelemetryFormatter formatter;
   25  
   26      const TelemetryRecordInput records[] =
   27      {
   28          {
   29              1000000001ULL,
   30              "imu",
   31              "{\"valid\":true,\"roll\":0.01,\"pitch\":-0.02}"
   32          },
   33          {
   34              1000000002ULL,
   35              "odometry",
   36              "{\"x\":1.0,\"y\":2.0,\"yaw\":0.1}"
   37          },
   38          {
   39              1000000003ULL,
   40              "gamepad_teleop",
   41              "{\"motion_authorized\":false,\"stop_required\":true}"
   42          },
   43          {
   44              1000000004ULL,
   45              "locomotion_supervisor",
   46              "{\"status\":\"BLOCKED_DEADMAN_RELEASED\",\"authorized\":false}"
   47          }
   48      };
   49  
   50      int failures = 0;
   51  
   52      for (const auto& record : records)
   53      {
   54          const auto result =
   55              logger.write(record);
   56  
   57          std::cout
   58              << formatter.resultToJson(
   59                     result)
   60              << std::endl;
   61  
   62          if (!result.written)
   63          {
   64              ++failures;
   65          }
   66      }
   67  
   68      if (failures != 0)
   69      {
   70          std::cout
   71              << "[FAIL] synthetic telemetry logging"
   72              << std::endl;
   73  
   74          return 1;
   75      }
   76  
   77      std::cout
   78          << "[PASS] synthetic telemetry logging"
   79          << std::endl;
   80  
   81      std::cout
   82          << "robot_commands_sent=0"
   83          << std::endl;
   84  
   85      return 0;
   86  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/telemetry_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/telemetry_logger.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_logger.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | char** argv) | Statement / continuation | Contributes char** argv) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | const std::string path = | Statement / continuation | Contributes const std::string path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | argc &gt;= 2 | Statement / continuation | Contributes argc &gt;= 2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ? argv[1] | Statement / continuation | Contributes ? argv[1] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | : "logs/telemetry/telemetry.jsonl"; | Statement / continuation | Contributes : "logs/telemetry/telemetry.jsonl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | TelemetryLoggerConfig config; | Statement / continuation | Contributes TelemetryLoggerConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | config.path = path; | Assignment / declaration | Sets or initializes state with config.path = path;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | TelemetryLogger logger(config); | Call, signature or argument list | Uses logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger |
| 24 | TelemetryFormatter formatter; | Statement / continuation | Contributes TelemetryFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | const TelemetryRecordInput records[] = | Statement / continuation | Contributes const TelemetryRecordInput records[] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | 1000000001ULL, | Statement / continuation | Contributes 1000000001ULL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | "imu", | Statement / continuation | Contributes "imu", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "{\\"valid\\":true,\\"roll\\":0.01,\\"pitch\\":-0.02}" | Statement / continuation | Contributes "{\\"valid\\":true,\\"roll\\":0.01,\\"pitch\\":-0.02}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | 1000000002ULL, | Statement / continuation | Contributes 1000000002ULL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | "odometry", | Statement / continuation | Contributes "odometry", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | "{\\"x\\":1.0,\\"y\\":2.0,\\"yaw\\":0.1}" | Statement / continuation | Contributes "{\\"x\\":1.0,\\"y\\":2.0,\\"yaw\\":0.1}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | 1000000003ULL, | Statement / continuation | Contributes 1000000003ULL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "gamepad_teleop", | Statement / continuation | Contributes "gamepad_teleop", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | "{\\"motion_authorized\\":false,\\"stop_required\\":true}" | Statement / continuation | Contributes "{\\"motion_authorized\\":false,\\"stop_required\\":true}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | 1000000004ULL, | Statement / continuation | Contributes 1000000004ULL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "locomotion_supervisor", | Statement / continuation | Contributes "locomotion_supervisor", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "{\\"status\\":\\"BLOCKED_DEADMAN_RELEASED\\",\\"authorized\\":false}" | Statement / continuation | Contributes "{\\"status\\":\\"BLOCKED_DEADMAN_RELEASED\\",\\"authorized\\":false}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | int failures = 0; | Assignment / declaration | Sets or initializes state with int failures = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | for (const auto& record : records) | Branch, loop or handler | Controls the following block with for (const auto& record : records). | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | logger.write(record); | Call, signature or argument list | Uses logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger.write |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; formatter.resultToJson( | Call, signature or argument list | Uses formatter.resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.resultToJson |
| 59 | result) | Statement / continuation | Contributes result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | if (!result.written) | Branch, loop or handler | Controls the following block with if (!result.written). | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | if (failures != 0) | Branch, loop or handler | Controls the following block with if (failures != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;&lt; "[FAIL] synthetic telemetry logging" | JSX or markup | Contributes &lt;&lt; "[FAIL] synthetic telemetry logging" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | &lt;&lt; "[PASS] synthetic telemetry logging" | JSX or markup | Contributes &lt;&lt; "[PASS] synthetic telemetry logging" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "robot_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-60992e28f9d529"></a>

#### 10.1220 Booster_T2/tools/booster_trained_trajectory.cpp

- Package and format — · cpp · mode depends on caller. 98 lines.
- Role booster trained trajectory — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_trained_trajectory_backend.hpp](part_076.md#f-73d7ed11f6fd4a), [Booster_T2/include/booster_t2/trained_trajectory_formatter.hpp](part_076.md#f-63948c141759c3), [Booster_T2/include/booster_t2/trained_trajectory_service.hpp](part_076.md#f-f32a8154722a2a).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  #include "booster_t2/mock_trained_trajectory_backend.hpp"
    4  #include "booster_t2/trained_trajectory_formatter.hpp"
    5  #include "booster_t2/trained_trajectory_service.hpp"
    6  
    7  int main()
    8  {
    9      using namespace booster_t2;
   10  
   11      TrainedTrajectoryArtifact artifact;
   12  
   13      artifact.trajectory_file_path =
   14          "/robot/service/demo.traj";
   15  
   16      artifact.model_file_path =
   17          "/robot/service/demo.model";
   18  
   19      artifact.joint_order =
   20          TrainedJointOrder::MUJOCO;
   21  
   22      artifact.params.push_back(
   23          {
   24              {0.2, 0.2, 0.2},
   25              {40.0, 40.0, 40.0},
   26              {1.0, 1.0, 1.0}
   27          });
   28  
   29      ActionValidationRequest request;
   30  
   31      request.hardware_enabled = true;
   32      request.commands_enabled = true;
   33      request.explicit_execute = true;
   34      request.service_available = true;
   35      request.mode_known = true;
   36      request.mode_acceptable = true;
   37      request.artifact_available = true;
   38      request.trajectory_id_available = true;
   39      request.configuration_verified = true;
   40  
   41      MockTrainedTrajectoryBackend backend;
   42  
   43      TrainedTrajectoryService service;
   44      TrainedTrajectoryFormatter formatter;
   45  
   46      auto load =
   47          service.load(
   48              artifact,
   49              request,
   50              backend);
   51  
   52      std::cout
   53          << formatter.resultToJson(load)
   54          << std::endl;
   55  
   56      if (!load.success)
   57      {
   58          return 1;
   59      }
   60  
   61      auto activate =
   62          service.activate(
   63              load.trajectory_id,
   64              request,
   65              backend);
   66  
   67      std::cout
   68          << formatter.resultToJson(activate)
   69          << std::endl;
   70  
   71      if (!activate.success)
   72      {
   73          return 1;
   74      }
   75  
   76      auto running =
   77          service.status(
   78              backend);
   79  
   80      std::cout
   81          << formatter.resultToJson(running)
   82          << std::endl;
   83  
   84      auto unload =
   85          service.unload(
   86              load.trajectory_id,
   87              request,
   88              backend);
   89  
   90      std::cout
   91          << formatter.resultToJson(unload)
   92          << std::endl;
   93  
   94      return
   95          unload.success
   96              ? 0
   97              : 1;
   98  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_trained_trajectory_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_trained_trajectory_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/trained_trajectory_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/trained_trajectory_service.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | TrainedTrajectoryArtifact artifact; | Statement / continuation | Contributes TrainedTrajectoryArtifact artifact; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | artifact.trajectory_file_path = | Statement / continuation | Contributes artifact.trajectory_file_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | "/robot/service/demo.traj"; | Statement / continuation | Contributes "/robot/service/demo.traj"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | artifact.model_file_path = | Statement / continuation | Contributes artifact.model_file_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | "/robot/service/demo.model"; | Statement / continuation | Contributes "/robot/service/demo.model"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | artifact.joint_order = | Statement / continuation | Contributes artifact.joint_order = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | TrainedJointOrder::MUJOCO; | Statement / continuation | Contributes TrainedJointOrder::MUJOCO; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | artifact.params.push_back( | Call, signature or argument list | Uses artifact.params.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | artifact.params.push_back |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | {0.2, 0.2, 0.2}, | Statement / continuation | Contributes {0.2, 0.2, 0.2}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | {40.0, 40.0, 40.0}, | Statement / continuation | Contributes {40.0, 40.0, 40.0}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | {1.0, 1.0, 1.0} | Statement / continuation | Contributes {1.0, 1.0, 1.0} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | ActionValidationRequest request; | Statement / continuation | Contributes ActionValidationRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | request.mode_known = true; | Assignment / declaration | Sets or initializes state with request.mode_known = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | request.mode_acceptable = true; | Assignment / declaration | Sets or initializes state with request.mode_acceptable = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | request.artifact_available = true; | Assignment / declaration | Sets or initializes state with request.artifact_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | request.trajectory_id_available = true; | Assignment / declaration | Sets or initializes state with request.trajectory_id_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | request.configuration_verified = true; | Assignment / declaration | Sets or initializes state with request.configuration_verified = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | MockTrainedTrajectoryBackend backend; | Statement / continuation | Contributes MockTrainedTrajectoryBackend backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | TrainedTrajectoryService service; | Statement / continuation | Contributes TrainedTrajectoryService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | TrainedTrajectoryFormatter formatter; | Statement / continuation | Contributes TrainedTrajectoryFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | auto load = | Statement / continuation | Contributes auto load = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | service.load( | Call, signature or argument list | Uses service.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.load |
| 48 | artifact, | Statement / continuation | Contributes artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | &lt;&lt; formatter.resultToJson(load) | Call, signature or argument list | Uses formatter.resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.resultToJson |
| 54 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | if (!load.success) | Branch, loop or handler | Controls the following block with if (!load.success). | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | auto activate = | Statement / continuation | Contributes auto activate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | service.activate( | Call, signature or argument list | Uses service.activate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.activate |
| 63 | load.trajectory_id, | Statement / continuation | Contributes load.trajectory_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; formatter.resultToJson(activate) | Call, signature or argument list | Uses formatter.resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.resultToJson |
| 69 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | if (!activate.success) | Branch, loop or handler | Controls the following block with if (!activate.success). | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | auto running = | Statement / continuation | Contributes auto running = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | service.status( | Call, signature or argument list | Uses service.status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.status |
| 78 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | &lt;&lt; formatter.resultToJson(running) | Call, signature or argument list | Uses formatter.resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.resultToJson |
| 82 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | auto unload = | Statement / continuation | Contributes auto unload = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | service.unload( | Call, signature or argument list | Uses service.unload in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.unload |
| 86 | load.trajectory_id, | Statement / continuation | Contributes load.trajectory_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | &lt;&lt; formatter.resultToJson(unload) | Call, signature or argument list | Uses formatter.resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.resultToJson |
| 92 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | unload.success | Statement / continuation | Contributes unload.success to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b5379cd1fb4b91"></a>

#### 10.1221 Booster_T2/tools/booster_turning_motion.cpp

- Package and format — · cpp · mode depends on caller. 74 lines.
- Role booster turning motion — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/turning_motion_formatter.hpp](part_076.md#f-32c94ebe3360d3), [Booster_T2/include/booster_t2/turning_motion_service.hpp](part_076.md#f-da2fdfcdf496f0).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/turning_motion_formatter.hpp"
    5  #include "booster_t2/turning_motion_service.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      booster_t2::TurningDirection direction =
   10          booster_t2::TurningDirection::LEFT;
   11  
   12      bool json = false;
   13  
   14      for (int i = 1; i < argc; ++i)
   15      {
   16          const std::string arg =
   17              argv[i];
   18  
   19          if (arg == "--right")
   20          {
   21              direction =
   22                  booster_t2::TurningDirection::RIGHT;
   23          }
   24          else if (arg == "--left")
   25          {
   26              direction =
   27                  booster_t2::TurningDirection::LEFT;
   28          }
   29          else if (arg == "--json")
   30          {
   31              json = true;
   32          }
   33      }
   34  
   35      booster_t2::TurningMotionRequest request;
   36  
   37      request.direction = direction;
   38  
   39      request.yaw_rate_rad_s = 0.20F;
   40  
   41      request.duration_ms = 1000;
   42  
   43      /*
   44       * Mock backend only.
   45       */
   46      request.enable_hardware = true;
   47      request.enable_commands = true;
   48      request.explicit_execute = true;
   49  
   50      booster_t2::TurningMotionService service;
   51  
   52      const auto result =
   53          service.executeMock(request);
   54  
   55      booster_t2::TurningMotionFormatter formatter;
   56  
   57      if (json)
   58      {
   59          std::cout
   60              << formatter.toJson(result)
   61              << std::endl;
   62      }
   63      else
   64      {
   65          std::cout
   66              << formatter.toText(result);
   67      }
   68  
   69      return
   70          result.status ==
   71                  booster_t2::TurningMotionStatus::SUCCESS
   72              ? 0
   73              : 1;
   74  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/turning_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/turning_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | booster_t2::TurningDirection direction = | Statement / continuation | Contributes booster_t2::TurningDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | booster_t2::TurningDirection::LEFT; | Statement / continuation | Contributes booster_t2::TurningDirection::LEFT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | if (arg == "--right") | Branch, loop or handler | Controls the following block with if (arg == "--right"). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | direction = | Statement / continuation | Contributes direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | booster_t2::TurningDirection::RIGHT; | Statement / continuation | Contributes booster_t2::TurningDirection::RIGHT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | else if (arg == "--left") | Branch, loop or handler | Controls the following block with else if (arg == "--left"). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | direction = | Statement / continuation | Contributes direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | booster_t2::TurningDirection::LEFT; | Statement / continuation | Contributes booster_t2::TurningDirection::LEFT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | else if (arg == "--json") | Branch, loop or handler | Controls the following block with else if (arg == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | booster_t2::TurningMotionRequest request; | Statement / continuation | Contributes booster_t2::TurningMotionRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | request.direction = direction; | Assignment / declaration | Sets or initializes state with request.direction = direction;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | request.yaw_rate_rad_s = 0.20F; | Assignment / declaration | Sets or initializes state with request.yaw_rate_rad_s = 0.20F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | request.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with request.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | * Mock backend only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | request.enable_hardware = true; | Assignment / declaration | Sets or initializes state with request.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | request.enable_commands = true; | Assignment / declaration | Sets or initializes state with request.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | booster_t2::TurningMotionService service; | Statement / continuation | Contributes booster_t2::TurningMotionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | service.executeMock(request); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | booster_t2::TurningMotionFormatter formatter; | Statement / continuation | Contributes booster_t2::TurningMotionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 61 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | booster_t2::TurningMotionStatus::SUCCESS | Statement / continuation | Contributes booster_t2::TurningMotionStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-c3854ae7f5a03e"></a>

#### 10.1222 Booster_T2/tools/booster_wrapper_status.cpp

- Package and format — · cpp · mode depends on caller. 137 lines.
- Role booster wrapper status — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_t2_wrapper.hpp](part_075.md#f-3993faa9c5616f), [Booster_T2/include/booster_t2/booster_t2_wrapper_formatter.hpp](part_075.md#f-f642e0f782461a).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/booster_t2_wrapper.hpp"
    5  #include "booster_t2/booster_t2_wrapper_formatter.hpp"
    6  
    7  
    8  using namespace booster_t2;
    9  
   10  
   11  int main()
   12  {
   13      std::cout
   14          << "============================================================\n"
   15          << " BOOSTER T2 REUSABLE WRAPPER\n"
   16          << " STATUS / DRY-RUN DEMONSTRATION\n"
   17          << "============================================================\n";
   18  
   19  
   20      BoosterT2Wrapper wrapper;
   21  
   22  
   23      if(
   24          !wrapper.Initialize(
   25              "unbound-official-backend"))
   26      {
   27          std::cout
   28              << "[FAIL] initialization"
   29              << std::endl;
   30  
   31          return 1;
   32      }
   33  
   34  
   35      WrapperCapabilities capabilities;
   36  
   37      capabilities.read_only_state = true;
   38  
   39      capabilities.posture = true;
   40  
   41      capabilities.locomotion = true;
   42  
   43      capabilities.builtin_action = true;
   44  
   45      capabilities.head = true;
   46  
   47  
   48      wrapper.SetCapabilities(
   49          capabilities);
   50  
   51  
   52      if(
   53          !wrapper.SetApplicationState(
   54              ApplicationState::READY,
   55              "CLI ready"))
   56      {
   57          std::cout
   58              << "[FAIL] READY transition"
   59              << std::endl;
   60  
   61          return 1;
   62      }
   63  
   64  
   65      if(
   66          !wrapper.SetApplicationState(
   67              ApplicationState::ACTIVE,
   68              "CLI active"))
   69      {
   70          std::cout
   71              << "[FAIL] ACTIVE transition"
   72              << std::endl;
   73  
   74          return 1;
   75      }
   76  
   77  
   78      WrapperOperationRequest request;
   79  
   80      request.operation =
   81          WrapperOperation::LOCOMOTION;
   82  
   83      request.value_a =
   84          0.08;
   85  
   86      request.duration_ms =
   87          1000;
   88  
   89      request.execute =
   90          false;
   91  
   92  
   93      const auto result =
   94          wrapper.Request(
   95              request);
   96  
   97  
   98      std::cout
   99          << BoosterT2WrapperFormatter::
  100                 FormatStatus(
  101                     wrapper.Status())
  102          << std::endl;
  103  
  104  
  105      std::cout
  106          << BoosterT2WrapperFormatter::
  107                 FormatCapabilities(
  108                     wrapper.Capabilities())
  109          << std::endl;
  110  
  111  
  112      std::cout
  113          << BoosterT2WrapperFormatter::
  114                 FormatResult(
  115                     result)
  116          << std::endl;
  117  
  118  
  119      if(
  120          !result.accepted ||
  121          result.executed)
  122      {
  123          std::cout
  124              << "[FAIL] dry-run wrapper behavior"
  125              << std::endl;
  126  
  127          return 1;
  128      }
  129  
  130  
  131      std::cout
  132          << "[PASS] wrapper CLI"
  133          << std::endl;
  134  
  135  
  136      return 0;
  137  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/booster_t2_wrapper.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/booster_t2_wrapper_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; " BOOSTER T2 REUSABLE WRAPPER\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 REUSABLE WRAPPER\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; " STATUS / DRY-RUN DEMONSTRATION\\n" | JSX or markup | Contributes &lt;&lt; " STATUS / DRY-RUN DEMONSTRATION\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; "============================================================\\n"; | JSX or markup | Contributes &lt;&lt; "============================================================\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | BoosterT2Wrapper wrapper; | Statement / continuation | Contributes BoosterT2Wrapper wrapper; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | !wrapper.Initialize( | Call, signature or argument list | Uses wrapper.Initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Initialize |
| 25 | "unbound-official-backend")) | Statement / continuation | Contributes "unbound-official-backend")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | &lt;&lt; "[FAIL] initialization" | JSX or markup | Contributes &lt;&lt; "[FAIL] initialization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | WrapperCapabilities capabilities; | Statement / continuation | Contributes WrapperCapabilities capabilities; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | capabilities.read_only_state = true; | Assignment / declaration | Sets or initializes state with capabilities.read_only_state = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | capabilities.posture = true; | Assignment / declaration | Sets or initializes state with capabilities.posture = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | capabilities.locomotion = true; | Assignment / declaration | Sets or initializes state with capabilities.locomotion = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | capabilities.builtin_action = true; | Assignment / declaration | Sets or initializes state with capabilities.builtin_action = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | capabilities.head = true; | Assignment / declaration | Sets or initializes state with capabilities.head = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | wrapper.SetCapabilities( | Call, signature or argument list | Uses wrapper.SetCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetCapabilities |
| 49 | capabilities); | Statement / continuation | Contributes capabilities); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | !wrapper.SetApplicationState( | Call, signature or argument list | Uses wrapper.SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetApplicationState |
| 54 | ApplicationState::READY, | Statement / continuation | Contributes ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "CLI ready")) | Statement / continuation | Contributes "CLI ready")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; "[FAIL] READY transition" | JSX or markup | Contributes &lt;&lt; "[FAIL] READY transition" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 66 | !wrapper.SetApplicationState( | Call, signature or argument list | Uses wrapper.SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetApplicationState |
| 67 | ApplicationState::ACTIVE, | Statement / continuation | Contributes ApplicationState::ACTIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "CLI active")) | Statement / continuation | Contributes "CLI active")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;&lt; "[FAIL] ACTIVE transition" | JSX or markup | Contributes &lt;&lt; "[FAIL] ACTIVE transition" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | WrapperOperationRequest request; | Statement / continuation | Contributes WrapperOperationRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | request.operation = | Statement / continuation | Contributes request.operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | WrapperOperation::LOCOMOTION; | Statement / continuation | Contributes WrapperOperation::LOCOMOTION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | request.value_a = | Statement / continuation | Contributes request.value_a = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | 0.08; | Statement / continuation | Contributes 0.08; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | request.duration_ms = | Statement / continuation | Contributes request.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | request.execute = | Statement / continuation | Contributes request.execute = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | wrapper.Request( | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 95 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; BoosterT2WrapperFormatter:: | JSX or markup | Contributes &lt;&lt; BoosterT2WrapperFormatter:: to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | FormatStatus( | Call, signature or argument list | Uses FormatStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatStatus |
| 101 | wrapper.Status()) | Call, signature or argument list | Uses wrapper.Status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Status |
| 102 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | &lt;&lt; BoosterT2WrapperFormatter:: | JSX or markup | Contributes &lt;&lt; BoosterT2WrapperFormatter:: to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | FormatCapabilities( | Call, signature or argument list | Uses FormatCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatCapabilities |
| 108 | wrapper.Capabilities()) | Call, signature or argument list | Uses wrapper.Capabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Capabilities |
| 109 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | &lt;&lt; BoosterT2WrapperFormatter:: | JSX or markup | Contributes &lt;&lt; BoosterT2WrapperFormatter:: to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | FormatResult( | Call, signature or argument list | Uses FormatResult in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatResult |
| 115 | result) | Statement / continuation | Contributes result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 120 | !result.accepted \|\| | Statement / continuation | Contributes !result.accepted \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | result.executed) | Statement / continuation | Contributes result.executed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | &lt;&lt; "[FAIL] dry-run wrapper behavior" | JSX or markup | Contributes &lt;&lt; "[FAIL] dry-run wrapper behavior" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | &lt;&lt; "[PASS] wrapper CLI" | JSX or markup | Contributes &lt;&lt; "[PASS] wrapper CLI" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 137 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-46d175fca9bd76"></a>

#### 10.1223 Booster_T2/tools/corridor_landmarks.py

- Package and format — · python · mode depends on caller. 186 lines.
- Role Store camera-detected corridor landmarks in RTAB-Map coordinates..
- Entry Python import / console entry point if registered.
- References [Booster_T2/tools/corridor_sports.py](#f-6759a4af5f8c75), [Booster_T2/tools/run_t2_gazebo_preview.py](part_089.md#f-7666ab75992e13).
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](part_089.md#f-b5896f9323314c).
- Definitions CorridorLandmarks L22, __init__ L23, receive L60, update L64, finish L85, detect L95, entry L161, remember L165, save L183.

**Original source with line numbers**

```python
    1  """Store camera-detected corridor landmarks in RTAB-Map coordinates."""
    2  
    3  from concurrent.futures import ThreadPoolExecutor
    4  import json
    5  from pathlib import Path
    6  
    7  import cv2
    8  from cv_bridge import CvBridge
    9  from message_filters import Subscriber, TimeSynchronizer
   10  import numpy as np
   11  from rclpy.qos import qos_profile_sensor_data
   12  from rclpy.time import Time
   13  from scipy.spatial.transform import Rotation
   14  from sensor_msgs.msg import CameraInfo, Image
   15  from tf2_ros import Buffer, TransformException, TransformListener
   16  from ultralytics import YOLO
   17  
   18  from corridor_sports import find_balls
   19  from run_t2_gazebo_preview import PROJECT, SLAM
   20  
   21  
   22  class CorridorLandmarks:
   23      def __init__(self, stack, node, database):
   24          cv2.setNumThreads(1)
   25          self.output = database.with_suffix(".landmarks.json")
   26          self.landmarks = []
   27          self.bridge = CvBridge()
   28          self.tf = Buffer(node=node)
   29          self.listener = TransformListener(self.tf, node)
   30          self.pool = stack.enter_context(ThreadPoolExecutor(max_workers=1))
   31          self.pending = None
   32          self.work = None
   33          self.last = -4
   34          self.active = True
   35          dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11)
   36          self.tags = cv2.aruco.ArucoDetector(dictionary)
   37          self.sift = cv2.SIFT_create(nfeatures=1100, contrastThreshold=0.015)
   38          self.contrast = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
   39          self.matcher = cv2.BFMatcher()
   40          self.portraits = []
   41          demo = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets/corridor_demo_portraits"
   42          for path in [*(SLAM / "models/corridor_textures").glob("portrait-*.png"), *demo.glob("person-*.png")]:
   43              image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
   44              if image is None:
   45                  continue
   46              keypoints, features = self.sift.detectAndCompute(self.contrast.apply(image), None)
   47              if features is not None:
   48                  self.portraits.append((path.stem, image.shape, keypoints, features))
   49          weights = PROJECT / "ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt"
   50          self.objects = YOLO(str(weights))
   51          subscribers = [
   52              Subscriber(node, kind, f"/boostercamera/head/{topic}", qos_profile=qos_profile_sensor_data)
   53              for kind, topic in ((Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info"))
   54          ]
   55          self.sync = TimeSynchronizer(subscribers, 6)
   56          self.sync.registerCallback(self.receive)
   57          node.create_timer(0.2, self.update)
   58          self.save()
   59  
   60      def receive(self, rgb, depth, info):
   61          if self.active:
   62              self.pending = rgb, depth, info
   63  
   64      def update(self):
   65          if self.work is not None:
   66              if not self.work.done():
   67                  return
   68              for item in self.work.result():
   69                  self.remember(item)
   70              self.work = None
   71          if not self.active or self.pending is None:
   72              return
   73          rgb, depth, info = self.pending
   74          stamp = Time.from_msg(rgb.header.stamp)
   75          seconds = stamp.nanoseconds / 1e9
   76          if seconds - self.last < 1.2:
   77              return
   78          try:
   79              pose = self.tf.lookup_transform("map", rgb.header.frame_id, stamp).transform
   80          except TransformException:
   81              return
   82          self.last = seconds
   83          self.work = self.pool.submit(self.detect, rgb, depth, info, pose, seconds)
   84  
   85      def finish(self):
   86          self.active = False
   87          self.pending = None
   88          if self.work is not None:
   89              for item in self.work.result():
   90                  self.remember(item)
   91              self.work = None
   92          self.save()
   93          print(f"Survey recognition complete. Saved {len(self.landmarks)} landmarks.", flush=True)
   94  
   95      def detect(self, rgb, depth, info, pose, seconds):
   96          image = self.bridge.imgmsg_to_cv2(rgb, "bgr8")
   97          gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
   98          corners, ids, _ = self.tags.detectMarkers(gray)
   99          detections = [] if ids is None else [
  100              (f"AprilTag {int(tag)}", quad.reshape(4, 2).mean(axis=0))
  101              for tag, quad in zip(ids.ravel(), corners)
  102          ]
  103          keys, descriptors = self.sift.detectAndCompute(self.contrast.apply(gray), None)
  104          if descriptors is not None:
  105              for name, (h, w), known, template in self.portraits:
  106                  matches = [pair[0] for pair in self.matcher.knnMatch(template, descriptors, k=2)
  107                             if len(pair) == 2 and pair[0].distance < 0.72 * pair[1].distance]
  108                  if len(matches) < 10:
  109                      continue
  110                  src = np.float32([known[m.queryIdx].pt for m in matches])
  111                  dst = np.float32([keys[m.trainIdx].pt for m in matches])
  112                  matrix, inliers = cv2.findHomography(src, dst, cv2.RANSAC, 3)
  113                  if matrix is None or inliers.sum() < max(12, 0.60 * len(matches)):
  114                      continue
  115                  support = np.ptp(src[inliers.ravel().astype(bool)], axis=0)
  116                  if support[0] < 0.35 * w or support[1] < 0.35 * h:
  117                      continue
  118                  outline = np.float32([[[0, 0], [w, 0], [w, h], [0, h]]])
  119                  quad = cv2.perspectiveTransform(outline, matrix)[0]
  120                  if (not np.isfinite(quad).all() or not cv2.isContourConvex(quad)
  121                          or cv2.contourArea(quad) < 1000):
  122                      continue
  123                  edges = np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=1)
  124                  if edges.min() < 15 or edges.max() > 5 * edges.min():
  125                      continue
  126                  center = cv2.perspectiveTransform(np.float32([[[w / 2, h / 2]]]), matrix)[0, 0]
  127                  detections.append((name, center))
  128          metric = self.bridge.imgmsg_to_cv2(depth).astype(np.float32)
  129          if depth.encoding == "16UC1":
  130              metric *= 0.001
  131          q, t = pose.rotation, pose.translation
  132          rotation = Rotation.from_quat([q.x, q.y, q.z, q.w])
  133          fx, fy, cx, cy = info.k[0], info.k[4], info.k[2], info.k[5]
  134          if fx <= 0 or fy <= 0:
  135              return []
  136          balls = find_balls(gray, image, metric, (fx, fy, cx, cy))
  137          results = [
  138              self.entry(label, center, rotation, t, seconds) for label, _, center in balls
  139          ]
  140          prediction = self.objects.predict(image, imgsz=480, conf=0.35, verbose=False)[0]
  141          for box, category in zip(prediction.boxes.xywh.cpu().numpy(),
  142                                   prediction.boxes.cls.cpu().numpy(), strict=True):
  143              u, v = box[:2]
  144              label = prediction.names[int(category)]
  145              if label == "sports ball" and any((u-x)**2 + (v-y)**2 < r*r for _, (x, y, r), _ in balls):
  146                  continue
  147              detections.append((label, (u, v)))
  148          for label, (u, v) in detections:
  149              if not (3 <= u < depth.width - 3 and 3 <= v < depth.height - 3):
  150                  continue
  151              x, y = round(float(u)), round(float(v))
  152              area = metric[y - 2:y + 3, x - 2:x + 3]
  153              valid = area[np.isfinite(area) & (area > 0)]
  154              if not valid.size:
  155                  continue
  156              z = float(np.median(valid))
  157              results.append(self.entry(label, [(u-cx)*z/fx, (v-cy)*z/fy, z], rotation, t, seconds))
  158          return results
  159  
  160      @staticmethod
  161      def entry(label, point, rotation, translation, seconds):
  162          xyz = rotation.apply(point) + [translation.x, translation.y, translation.z]
  163          return {"label": label, "xyz_m": xyz.round(3).tolist(), "sim_seconds": seconds}
  164  
  165      def remember(self, item):
  166          ball_labels = {"sports ball", "football", "volleyball", "basketball"}
  167          for index, other in enumerate(self.landmarks):
  168              if np.linalg.norm(np.subtract(other["xyz_m"], item["xyz_m"])) >= 0.45:
  169                  continue
  170              if other["label"] == item["label"]:
  171                  return
  172              if {other["label"], item["label"]} <= ball_labels:
  173                  if other["label"] == "sports ball":
  174                      self.landmarks[index] = item
  175                      break
  176                  if item["label"] == "sports ball":
  177                      return
  178          else:
  179              self.landmarks.append(item)
  180          self.save()
  181          print(f"Mapped {item['label']} at {item['xyz_m']}", flush=True)
  182  
  183      def save(self):
  184          temporary = self.output.with_suffix(".tmp")
  185          temporary.write_text(json.dumps({"frame": "map", "landmarks": self.landmarks}, indent=2) + "\n")
  186          temporary.replace(self.output)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Store camera-detected corridor landmarks in RTAB-Map coordinates.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from concurrent.futures import ThreadPoolExecutor | Python import | from concurrent.futures import ThreadPoolExecutor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from message_filters import Subscriber, TimeSynchronizer | Python import | from message_filters import Subscriber, TimeSynchronizer | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from scipy.spatial.transform import Rotation | Python import | from scipy.spatial.transform import Rotation | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from sensor_msgs.msg import CameraInfo, Image | Python import | from sensor_msgs.msg import CameraInfo, Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from ultralytics import YOLO | Python import | from ultralytics import YOLO | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from corridor_sports import find_balls | Python import | from corridor_sports import find_balls | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from run_t2_gazebo_preview import PROJECT, SLAM | Python import | from run_t2_gazebo_preview import PROJECT, SLAM | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | class CorridorLandmarks: | Class definition | Binds CorridorLandmarks with bases object. | Class body is evaluated when the definition is reached. | CorridorLandmarks |
| 23 | def __init__(self, stack, node, database): | Function definition | Binds __init__ with arguments self, stack, node, database . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 24 | cv2.setNumThreads(1) | Function or method call | Applies cv2.setNumThreads to 1. | Runs when CorridorLandmarks.__init__ reaches the expression. | cv2.setNumThreads |
| 25 | self.output = database.with_suffix(".landmarks.json") | Assignment / annotation | Updates self.output from database.with_suffix('.landmarks.json'). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.output |
| 26 | self.landmarks = [] | Assignment / annotation | Updates self.landmarks from []. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.landmarks |
| 27 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.bridge |
| 28 | self.tf = Buffer(node=node) | Assignment / annotation | Updates self.tf from Buffer(node=node). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.tf |
| 29 | self.listener = TransformListener(self.tf, node) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | self.tf, node. Runs in CorridorLandmarks.__init__. | TransformListener |
| 30 | self.pool = stack.enter_context(ThreadPoolExecutor(max_workers=1)) | Assignment / annotation | Updates self.pool from stack.enter_context(ThreadPoolExecutor(max_workers=1)). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.pool |
| 31 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.pending |
| 32 | self.work = None | Assignment / annotation | Updates self.work from None. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.work |
| 33 | self.last = -4 | Assignment / annotation | Updates self.last from -4. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.last |
| 34 | self.active = True | Assignment / annotation | Updates self.active from True. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.active |
| 35 | dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11) | Assignment / annotation | Updates dictionary from cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | dictionary |
| 36 | self.tags = cv2.aruco.ArucoDetector(dictionary) | Assignment / annotation | Updates self.tags from cv2.aruco.ArucoDetector(dictionary). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.tags |
| 37 | self.sift = cv2.SIFT_create(nfeatures=1100, contrastThreshold=0.015) | Assignment / annotation | Updates self.sift from cv2.SIFT_create(nfeatures=1100, contrastThreshold=0.015). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.sift |
| 38 | self.contrast = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)) | Assignment / annotation | Updates self.contrast from cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.contrast |
| 39 | self.matcher = cv2.BFMatcher() | Assignment / annotation | Updates self.matcher from cv2.BFMatcher(). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.matcher |
| 40 | self.portraits = [] | Assignment / annotation | Updates self.portraits from []. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.portraits |
| 41 | demo = Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets/corridor_demo_portraits" | Assignment / annotation | Updates demo from Path.home() / '.local/share/booster_t2/face_video_demo/corridor_assets/corridor_demo_portraits'. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | demo |
| 42 | for path in [*(SLAM / "models/corridor_textures").glob("portrait-*.png"), *demo.glob("person-*.png")]: | Iteration | Binds path for members of [*(SLAM / 'models/corridor_textures').glob('portrait-*.png'), *demo.glob('person-*.png')]. | Repeats the enclosed operations in CorridorLandmarks.__init__. | Loop body |
| 43 | image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE) | Assignment / annotation | Updates image from cv2.imread(str(path), cv2.IMREAD_GRAYSCALE). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | image |
| 44 | if image is None: | Conditional | Checks image is None. | Only the matching branch executes in CorridorLandmarks.__init__. | Branch body |
| 45 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.__init__; effects depend on adjacent lines. | Enclosing construct |
| 46 | keypoints, features = self.sift.detectAndCompute(self.contrast.apply(image), None) | Assignment / annotation | Updates (keypoints, features) from self.sift.detectAndCompute(self.contrast.apply(image), None). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | (keypoints, features) |
| 47 | if features is not None: | Conditional | Checks features is not None. | Only the matching branch executes in CorridorLandmarks.__init__. | Branch body |
| 48 | self.portraits.append((path.stem, image.shape, keypoints, features)) | Function or method call | Applies self.portraits.append to (path.stem, image.shape, keypoints, features). | Runs when CorridorLandmarks.__init__ reaches the expression. | self.portraits.append |
| 49 | weights = PROJECT / "ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt" | Assignment / annotation | Updates weights from PROJECT / 'ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt'. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | weights |
| 50 | self.objects = YOLO(str(weights)) | Assignment / annotation | Updates self.objects from YOLO(str(weights)). | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | self.objects |
| 51 | subscribers = [ | Assignment / annotation | Updates subscribers from [Subscriber(node, kind, f'/boostercamera/head/{topic}', qos_profile=qos_profile_sensor_data) for kind, topic in ((Image, 'rgb'), (Image, 'depth'), (CameraInfo,…. | Evaluated in CorridorLandmarks.__init__; state changes may affect later calls. | subscribers |
| 52 | Subscriber(node, kind, f"/boostercamera/head/{topic}", qos_profile=qos_profile_sensor_data) | API call | Invokes Subscriber with the resolved arguments. | node, kind, f'/boostercamera/head/{topic}', qos_profile=qos_profile_sensor_data. Runs in CorridorLandmarks.__init__. | Subscriber |
| 53 | for kind, topic in ((Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info")) | Statement / continuation | Contributes for kind, topic in ((Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info")) to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | self.sync = TimeSynchronizer(subscribers, 6) | API call | Invokes TimeSynchronizer with the resolved arguments. | subscribers, 6. Runs in CorridorLandmarks.__init__. | TimeSynchronizer |
| 56 | self.sync.registerCallback(self.receive) | API call | Invokes self.sync.registerCallback with the resolved arguments. | self.receive. Runs in CorridorLandmarks.__init__. | self.sync.registerCallback |
| 57 | node.create_timer(0.2, self.update) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.2, self.update. Runs in CorridorLandmarks.__init__. | node.create_timer |
| 58 | self.save() | Function or method call | Applies self.save to the configured arguments. | Runs when CorridorLandmarks.__init__ reaches the expression. | self.save |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def receive(self, rgb, depth, info): | Function definition | Binds receive with arguments self, rgb, depth, info . | Defines the callable during module or class initialization; body runs on invocation. | receive |
| 61 | if self.active: | Conditional | Checks self.active. | Only the matching branch executes in CorridorLandmarks.receive. | Branch body |
| 62 | self.pending = rgb, depth, info | Assignment / annotation | Updates self.pending from (rgb, depth, info). | Evaluated in CorridorLandmarks.receive; state changes may affect later calls. | self.pending |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def update(self): | Function definition | Binds update with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | update |
| 65 | if self.work is not None: | Conditional | Checks self.work is not None. | Only the matching branch executes in CorridorLandmarks.update. | Branch body |
| 66 | if not self.work.done(): | Conditional | Checks not self.work.done(). | Only the matching branch executes in CorridorLandmarks.update. | Branch body |
| 67 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 68 | for item in self.work.result(): | Iteration | Binds item for members of self.work.result(). | Repeats the enclosed operations in CorridorLandmarks.update. | Loop body |
| 69 | self.remember(item) | Function or method call | Applies self.remember to item. | Runs when CorridorLandmarks.update reaches the expression. | self.remember |
| 70 | self.work = None | Assignment / annotation | Updates self.work from None. | Evaluated in CorridorLandmarks.update; state changes may affect later calls. | self.work |
| 71 | if not self.active or self.pending is None: | Conditional | Checks not self.active or self.pending is None. | Only the matching branch executes in CorridorLandmarks.update. | Branch body |
| 72 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 73 | rgb, depth, info = self.pending | Assignment / annotation | Updates (rgb, depth, info) from self.pending. | Evaluated in CorridorLandmarks.update; state changes may affect later calls. | (rgb, depth, info) |
| 74 | stamp = Time.from_msg(rgb.header.stamp) | Assignment / annotation | Updates stamp from Time.from_msg(rgb.header.stamp). | Evaluated in CorridorLandmarks.update; state changes may affect later calls. | stamp |
| 75 | seconds = stamp.nanoseconds / 1e9 | Assignment / annotation | Updates seconds from stamp.nanoseconds / 1000000000.0. | Evaluated in CorridorLandmarks.update; state changes may affect later calls. | seconds |
| 76 | if seconds - self.last &lt; 1.2: | Conditional | Checks seconds - self.last &lt; 1.2. | Only the matching branch executes in CorridorLandmarks.update. | Branch body |
| 77 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 78 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.update; effects depend on adjacent lines. | Enclosing construct |
| 79 | pose = self.tf.lookup_transform("map", rgb.header.frame_id, stamp).transform | Assignment / annotation | Updates pose from self.tf.lookup_transform('map', rgb.header.frame_id, stamp).transform. | Evaluated in CorridorLandmarks.update; state changes may affect later calls. | pose |
| 80 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.update; effects depend on adjacent lines. | Enclosing construct |
| 81 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 82 | self.last = seconds | Assignment / annotation | Updates self.last from seconds. | Evaluated in CorridorLandmarks.update; state changes may affect later calls. | self.last |
| 83 | self.work = self.pool.submit(self.detect, rgb, depth, info, pose, seconds) | Assignment / annotation | Updates self.work from self.pool.submit(self.detect, rgb, depth, info, pose, seconds). | Evaluated in CorridorLandmarks.update; state changes may affect later calls. | self.work |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def finish(self): | Function definition | Binds finish with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | finish |
| 86 | self.active = False | Assignment / annotation | Updates self.active from False. | Evaluated in CorridorLandmarks.finish; state changes may affect later calls. | self.active |
| 87 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in CorridorLandmarks.finish; state changes may affect later calls. | self.pending |
| 88 | if self.work is not None: | Conditional | Checks self.work is not None. | Only the matching branch executes in CorridorLandmarks.finish. | Branch body |
| 89 | for item in self.work.result(): | Iteration | Binds item for members of self.work.result(). | Repeats the enclosed operations in CorridorLandmarks.finish. | Loop body |
| 90 | self.remember(item) | Function or method call | Applies self.remember to item. | Runs when CorridorLandmarks.finish reaches the expression. | self.remember |
| 91 | self.work = None | Assignment / annotation | Updates self.work from None. | Evaluated in CorridorLandmarks.finish; state changes may affect later calls. | self.work |
| 92 | self.save() | Function or method call | Applies self.save to the configured arguments. | Runs when CorridorLandmarks.finish reaches the expression. | self.save |
| 93 | print(f"Survey recognition complete. Saved {len(self.landmarks)} landmarks.", flush=True) | Function or method call | Applies print to f'Survey recognition complete. Saved {len(self.landmarks)} landmarks.'. | Runs when CorridorLandmarks.finish reaches the expression. | print |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def detect(self, rgb, depth, info, pose, seconds): | Function definition | Binds detect with arguments self, rgb, depth, info, pose, seconds . | Defines the callable during module or class initialization; body runs on invocation. | detect |
| 96 | image = self.bridge.imgmsg_to_cv2(rgb, "bgr8") | Assignment / annotation | Updates image from self.bridge.imgmsg_to_cv2(rgb, 'bgr8'). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | image |
| 97 | gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) | Assignment / annotation | Updates gray from cv2.cvtColor(image, cv2.COLOR_BGR2GRAY). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | gray |
| 98 | corners, ids, _ = self.tags.detectMarkers(gray) | Assignment / annotation | Updates (corners, ids, _) from self.tags.detectMarkers(gray). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | (corners, ids, _) |
| 99 | detections = [] if ids is None else [ | Assignment / annotation | Updates detections from [] if ids is None else [(f'AprilTag {int(tag)}', quad.reshape(4, 2).mean(axis=0)) for tag, quad in zip(ids.ravel(), corners)]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | detections |
| 100 | (f"AprilTag {int(tag)}", quad.reshape(4, 2).mean(axis=0)) | Function or method call | Applies quad.reshape(4, 2).mean to the configured arguments. | Runs when CorridorLandmarks.detect reaches the expression. | quad.reshape(4, 2).mean |
| 101 | for tag, quad in zip(ids.ravel(), corners) | Function or method call | Applies zip to ids.ravel(), corners. | Runs when CorridorLandmarks.detect reaches the expression. | zip |
| 102 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | keys, descriptors = self.sift.detectAndCompute(self.contrast.apply(gray), None) | Assignment / annotation | Updates (keys, descriptors) from self.sift.detectAndCompute(self.contrast.apply(gray), None). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | (keys, descriptors) |
| 104 | if descriptors is not None: | Conditional | Checks descriptors is not None. | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 105 | for name, (h, w), known, template in self.portraits: | Iteration | Binds (name, (h, w), known, template) for members of self.portraits. | Repeats the enclosed operations in CorridorLandmarks.detect. | Loop body |
| 106 | matches = [pair[0] for pair in self.matcher.knnMatch(template, descriptors, k=2) | Assignment / annotation | Updates matches from [pair[0] for pair in self.matcher.knnMatch(template, descriptors, k=2) if len(pair) == 2 and pair[0].distance &lt; 0.72 * pair[1].distance]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | matches |
| 107 | if len(pair) == 2 and pair[0].distance &lt; 0.72 * pair[1].distance] | Function or method call | Applies len to pair. | Runs when CorridorLandmarks.detect reaches the expression. | len |
| 108 | if len(matches) &lt; 10: | Conditional | Checks len(matches) &lt; 10. | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 109 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.detect; effects depend on adjacent lines. | Enclosing construct |
| 110 | src = np.float32([known[m.queryIdx].pt for m in matches]) | Assignment / annotation | Updates src from np.float32([known[m.queryIdx].pt for m in matches]). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | src |
| 111 | dst = np.float32([keys[m.trainIdx].pt for m in matches]) | Assignment / annotation | Updates dst from np.float32([keys[m.trainIdx].pt for m in matches]). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | dst |
| 112 | matrix, inliers = cv2.findHomography(src, dst, cv2.RANSAC, 3) | Assignment / annotation | Updates (matrix, inliers) from cv2.findHomography(src, dst, cv2.RANSAC, 3). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | (matrix, inliers) |
| 113 | if matrix is None or inliers.sum() &lt; max(12, 0.60 * len(matches)): | Conditional | Checks matrix is None or inliers.sum() &lt; max(12, 0.6 * len(matches)). | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 114 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.detect; effects depend on adjacent lines. | Enclosing construct |
| 115 | support = np.ptp(src[inliers.ravel().astype(bool)], axis=0) | Assignment / annotation | Updates support from np.ptp(src[inliers.ravel().astype(bool)], axis=0). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | support |
| 116 | if support[0] &lt; 0.35 * w or support[1] &lt; 0.35 * h: | Conditional | Checks support[0] &lt; 0.35 * w or support[1] &lt; 0.35 * h. | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 117 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.detect; effects depend on adjacent lines. | Enclosing construct |
| 118 | outline = np.float32([[[0, 0], [w, 0], [w, h], [0, h]]]) | Assignment / annotation | Updates outline from np.float32([[[0, 0], [w, 0], [w, h], [0, h]]]). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | outline |
| 119 | quad = cv2.perspectiveTransform(outline, matrix)[0] | Assignment / annotation | Updates quad from cv2.perspectiveTransform(outline, matrix)[0]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | quad |
| 120 | if (not np.isfinite(quad).all() or not cv2.isContourConvex(quad) | Conditional | Checks not np.isfinite(quad).all() or not cv2.isContourConvex(quad) or cv2.contourArea(quad) &lt; 1000. | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 121 | or cv2.contourArea(quad) &lt; 1000): | Function or method call | Applies cv2.contourArea to quad. | Runs when CorridorLandmarks.detect reaches the expression. | cv2.contourArea |
| 122 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.detect; effects depend on adjacent lines. | Enclosing construct |
| 123 | edges = np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=1) | Assignment / annotation | Updates edges from np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=1). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | edges |
| 124 | if edges.min() &lt; 15 or edges.max() &gt; 5 * edges.min(): | Conditional | Checks edges.min() &lt; 15 or edges.max() &gt; 5 * edges.min(). | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 125 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.detect; effects depend on adjacent lines. | Enclosing construct |
| 126 | center = cv2.perspectiveTransform(np.float32([[[w / 2, h / 2]]]), matrix)[0, 0] | Assignment / annotation | Updates center from cv2.perspectiveTransform(np.float32([[[w / 2, h / 2]]]), matrix)[0, 0]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | center |
| 127 | detections.append((name, center)) | Function or method call | Applies detections.append to (name, center). | Runs when CorridorLandmarks.detect reaches the expression. | detections.append |
| 128 | metric = self.bridge.imgmsg_to_cv2(depth).astype(np.float32) | Assignment / annotation | Updates metric from self.bridge.imgmsg_to_cv2(depth).astype(np.float32). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | metric |
| 129 | if depth.encoding == "16UC1": | Conditional | Checks depth.encoding == '16UC1'. | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 130 | metric *= 0.001 | Assignment / annotation | Updates metric from 0.001. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | metric |
| 131 | q, t = pose.rotation, pose.translation | Assignment / annotation | Updates (q, t) from (pose.rotation, pose.translation). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | (q, t) |
| 132 | rotation = Rotation.from_quat([q.x, q.y, q.z, q.w]) | Assignment / annotation | Updates rotation from Rotation.from_quat([q.x, q.y, q.z, q.w]). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | rotation |
| 133 | fx, fy, cx, cy = info.k[0], info.k[4], info.k[2], info.k[5] | Assignment / annotation | Updates (fx, fy, cx, cy) from (info.k[0], info.k[4], info.k[2], info.k[5]). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | (fx, fy, cx, cy) |
| 134 | if fx &lt;= 0 or fy &lt;= 0: | Conditional | Checks fx &lt;= 0 or fy &lt;= 0. | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 135 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 136 | balls = find_balls(gray, image, metric, (fx, fy, cx, cy)) | Assignment / annotation | Updates balls from find_balls(gray, image, metric, (fx, fy, cx, cy)). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | balls |
| 137 | results = [ | Assignment / annotation | Updates results from [self.entry(label, center, rotation, t, seconds) for label, _, center in balls]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | results |
| 138 | self.entry(label, center, rotation, t, seconds) for label, _, center in balls | Function or method call | Applies self.entry to label, center, rotation, t, seconds. | Runs when CorridorLandmarks.detect reaches the expression. | self.entry |
| 139 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | prediction = self.objects.predict(image, imgsz=480, conf=0.35, verbose=False)[0] | Assignment / annotation | Updates prediction from self.objects.predict(image, imgsz=480, conf=0.35, verbose=False)[0]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | prediction |
| 141 | for box, category in zip(prediction.boxes.xywh.cpu().numpy(), | Iteration | Binds (box, category) for members of zip(prediction.boxes.xywh.cpu().numpy(), prediction.boxes.cls.cpu().numpy(), strict=True). | Repeats the enclosed operations in CorridorLandmarks.detect. | Loop body |
| 142 | prediction.boxes.cls.cpu().numpy(), strict=True): | Function or method call | Applies prediction.boxes.cls.cpu().numpy to the configured arguments. | Runs when CorridorLandmarks.detect reaches the expression. | prediction.boxes.cls.cpu().numpy |
| 143 | u, v = box[:2] | Assignment / annotation | Updates (u, v) from box[:2]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | (u, v) |
| 144 | label = prediction.names[int(category)] | Assignment / annotation | Updates label from prediction.names[int(category)]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | label |
| 145 | if label == "sports ball" and any((u-x)**2 + (v-y)**2 &lt; r*r for _, (x, y, r), _ in balls): | Conditional | Checks label == 'sports ball' and any(((u - x) ** 2 + (v - y) ** 2 &lt; r * r for _, (x, y, r), _ in balls)). | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 146 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.detect; effects depend on adjacent lines. | Enclosing construct |
| 147 | detections.append((label, (u, v))) | Function or method call | Applies detections.append to (label, (u, v)). | Runs when CorridorLandmarks.detect reaches the expression. | detections.append |
| 148 | for label, (u, v) in detections: | Iteration | Binds (label, (u, v)) for members of detections. | Repeats the enclosed operations in CorridorLandmarks.detect. | Loop body |
| 149 | if not (3 &lt;= u &lt; depth.width - 3 and 3 &lt;= v &lt; depth.height - 3): | Conditional | Checks not (3 &lt;= u &lt; depth.width - 3 and 3 &lt;= v &lt; depth.height - 3). | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 150 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.detect; effects depend on adjacent lines. | Enclosing construct |
| 151 | x, y = round(float(u)), round(float(v)) | Assignment / annotation | Updates (x, y) from (round(float(u)), round(float(v))). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | (x, y) |
| 152 | area = metric[y - 2:y + 3, x - 2:x + 3] | Assignment / annotation | Updates area from metric[y - 2:y + 3, x - 2:x + 3]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | area |
| 153 | valid = area[np.isfinite(area) & (area &gt; 0)] | Assignment / annotation | Updates valid from area[np.isfinite(area) & (area &gt; 0)]. | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | valid |
| 154 | if not valid.size: | Conditional | Checks not valid.size. | Only the matching branch executes in CorridorLandmarks.detect. | Branch body |
| 155 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.detect; effects depend on adjacent lines. | Enclosing construct |
| 156 | z = float(np.median(valid)) | Assignment / annotation | Updates z from float(np.median(valid)). | Evaluated in CorridorLandmarks.detect; state changes may affect later calls. | z |
| 157 | results.append(self.entry(label, [(u-cx)*z/fx, (v-cy)*z/fy, z], rotation, t, seconds)) | Function or method call | Applies results.append to self.entry(label, [(u - cx) * z / fx, (v - cy) * z / fy, z], rotation, t, seconds). | Runs when CorridorLandmarks.detect reaches the expression. | results.append |
| 158 | return results | Return | Exits with results. | Control and any result return to the caller. | Caller |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks; effects depend on adjacent lines. | Enclosing construct |
| 161 | def entry(label, point, rotation, translation, seconds): | Function definition | Binds entry with arguments label, point, rotation, translation, seconds . | Defines the callable during module or class initialization; body runs on invocation. | entry |
| 162 | xyz = rotation.apply(point) + [translation.x, translation.y, translation.z] | Assignment / annotation | Updates xyz from rotation.apply(point) + [translation.x, translation.y, translation.z]. | Evaluated in CorridorLandmarks.entry; state changes may affect later calls. | xyz |
| 163 | return {"label": label, "xyz_m": xyz.round(3).tolist(), "sim_seconds": seconds} | Return | Exits with {'label': label, 'xyz_m': xyz.round(3).tolist(), 'sim_seconds': seconds}. | Control and any result return to the caller. | Caller |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | def remember(self, item): | Function definition | Binds remember with arguments self, item . | Defines the callable during module or class initialization; body runs on invocation. | remember |
| 166 | ball_labels = {"sports ball", "football", "volleyball", "basketball"} | Assignment / annotation | Updates ball_labels from {'sports ball', 'football', 'volleyball', 'basketball'}. | Evaluated in CorridorLandmarks.remember; state changes may affect later calls. | ball_labels |
| 167 | for index, other in enumerate(self.landmarks): | Iteration | Binds (index, other) for members of enumerate(self.landmarks). | Repeats the enclosed operations in CorridorLandmarks.remember. | Loop body |
| 168 | if np.linalg.norm(np.subtract(other["xyz_m"], item["xyz_m"])) &gt;= 0.45: | Conditional | Checks np.linalg.norm(np.subtract(other['xyz_m'], item['xyz_m'])) &gt;= 0.45. | Only the matching branch executes in CorridorLandmarks.remember. | Branch body |
| 169 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.remember; effects depend on adjacent lines. | Enclosing construct |
| 170 | if other["label"] == item["label"]: | Conditional | Checks other['label'] == item['label']. | Only the matching branch executes in CorridorLandmarks.remember. | Branch body |
| 171 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 172 | if {other["label"], item["label"]} &lt;= ball_labels: | Conditional | Checks {other['label'], item['label']} &lt;= ball_labels. | Only the matching branch executes in CorridorLandmarks.remember. | Branch body |
| 173 | if other["label"] == "sports ball": | Conditional | Checks other['label'] == 'sports ball'. | Only the matching branch executes in CorridorLandmarks.remember. | Branch body |
| 174 | self.landmarks[index] = item | Assignment / annotation | Updates self.landmarks[index] from item. | Evaluated in CorridorLandmarks.remember; state changes may affect later calls. | self.landmarks[index] |
| 175 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.remember; effects depend on adjacent lines. | Enclosing construct |
| 176 | if item["label"] == "sports ball": | Conditional | Checks item['label'] == 'sports ball'. | Only the matching branch executes in CorridorLandmarks.remember. | Branch body |
| 177 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 178 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in CorridorLandmarks.remember; effects depend on adjacent lines. | Enclosing construct |
| 179 | self.landmarks.append(item) | Function or method call | Applies self.landmarks.append to item. | Runs when CorridorLandmarks.remember reaches the expression. | self.landmarks.append |
| 180 | self.save() | Function or method call | Applies self.save to the configured arguments. | Runs when CorridorLandmarks.remember reaches the expression. | self.save |
| 181 | print(f"Mapped {item['label']} at {item['xyz_m']}", flush=True) | Function or method call | Applies print to f'Mapped {item['label']} at {item['xyz_m']}'. | Runs when CorridorLandmarks.remember reaches the expression. | print |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | def save(self): | Function definition | Binds save with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | save |
| 184 | temporary = self.output.with_suffix(".tmp") | Assignment / annotation | Updates temporary from self.output.with_suffix('.tmp'). | Evaluated in CorridorLandmarks.save; state changes may affect later calls. | temporary |
| 185 | temporary.write_text(json.dumps({"frame": "map", "landmarks": self.landmarks}, indent=2) + "\\n") | Function or method call | Applies temporary.write_text to json.dumps({'frame': 'map', 'landmarks': self.landmarks}, indent=2) + '\\n'. | Runs when CorridorLandmarks.save reaches the expression. | temporary.write_text |
| 186 | temporary.replace(self.output) | Function or method call | Applies temporary.replace to self.output. | Runs when CorridorLandmarks.save reaches the expression. | temporary.replace |

<a id="f-6759a4af5f8c75"></a>

#### 10.1224 Booster_T2/tools/corridor_sports.py

- Package and format — · python · mode depends on caller. 58 lines.
- Role Recognize the three simulated ball designs using RGB and metric depth..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/tools/corridor_landmarks.py](#f-46d175fca9bd76).
- Definitions classify L7, find_balls L20.

**Original source with line numbers**

```python
    1  """Recognize the three simulated ball designs using RGB and metric depth."""
    2  
    3  import cv2
    4  import numpy as np
    5  
    6  
    7  def classify(colors):
    8      hue, saturation, value = colors.T
    9      saturated = saturation > 100
   10      if np.mean(saturated & (hue >= 4) & (hue <= 19)) > 0.55:
   11          return "basketball"
   12      if (np.mean(saturated & (hue >= 85) & (hue <= 125)) > 0.12
   13              and np.mean(saturated & (hue >= 19) & (hue <= 40)) > 0.12):
   14          return "volleyball"
   15      if np.median(saturation) < 45 and np.percentile(value, 90) - np.percentile(value, 10) > 42:
   16          return "football"
   17      return "sports ball"
   18  
   19  
   20  def find_balls(gray, image, depth, intrinsics):
   21      """Return pixel circles and camera-frame centers of balls confirmed by depth."""
   22      circles = cv2.HoughCircles(
   23          cv2.medianBlur(gray, 5), cv2.HOUGH_GRADIENT, 1.2, 32,
   24          param1=80, param2=24, minRadius=10, maxRadius=75,
   25      )
   26      if circles is None:
   27          return []
   28      hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
   29      height, width = depth.shape
   30      fx, fy, cx, cy = intrinsics
   31      matches = []
   32      for u, v, r in circles[0]:
   33          if not (r <= u < width - r and r <= v < height - r):
   34              continue
   35          ys, xs = np.mgrid[int(v-r):int(v+r):3, int(u-r):int(u+r):3]
   36          inside = (xs-u)**2 + (ys-v)**2 < (0.7*r)**2
   37          ys, xs = ys[inside], xs[inside]
   38          z = depth[ys, xs]
   39          valid = np.isfinite(z) & (0.12 < z) & (z < 7.0)
   40          if valid.sum() < max(18, 0.8 * len(z)):
   41              continue
   42          ys, xs, z = ys[valid], xs[valid], z[valid]
   43          points = np.column_stack(((xs-cx)*z/fx, (ys-cy)*z/fy, z))
   44          mean = points.mean(axis=0)
   45          local = points - mean
   46          coefficients = np.linalg.lstsq(
   47              np.column_stack((2*local, np.ones(len(local)))),
   48              np.sum(local**2, axis=1), rcond=None,
   49          )[0]
   50          center = coefficients[:3] + mean
   51          distances = np.linalg.norm(points - center, axis=1)
   52          radius = np.median(distances)
   53          if (not 0.08 <= radius <= 0.15
   54                  or np.percentile(np.abs(distances-radius), 90) > 0.006
   55                  or not 0.7 < r * center[2] / (fx * radius) < 1.45):
   56              continue
   57          matches.append((classify(hsv[ys, xs]), (u, v, r), center))
   58      return matches
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Recognize the three simulated ball designs using RGB and metric depth.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | def classify(colors): | Function definition | Binds classify with arguments colors . | Defines the callable during module or class initialization; body runs on invocation. | classify |
| 8 | hue, saturation, value = colors.T | Assignment / annotation | Updates (hue, saturation, value) from colors.T. | Evaluated in classify; state changes may affect later calls. | (hue, saturation, value) |
| 9 | saturated = saturation &gt; 100 | Assignment / annotation | Updates saturated from saturation &gt; 100. | Evaluated in classify; state changes may affect later calls. | saturated |
| 10 | if np.mean(saturated & (hue &gt;= 4) & (hue &lt;= 19)) &gt; 0.55: | Conditional | Checks np.mean(saturated & (hue &gt;= 4) & (hue &lt;= 19)) &gt; 0.55. | Only the matching branch executes in classify. | Branch body |
| 11 | return "basketball" | Return | Exits with 'basketball'. | Control and any result return to the caller. | Caller |
| 12 | if (np.mean(saturated & (hue &gt;= 85) & (hue &lt;= 125)) &gt; 0.12 | Conditional | Checks np.mean(saturated & (hue &gt;= 85) & (hue &lt;= 125)) &gt; 0.12 and np.mean(saturated & (hue &gt;= 19) & (hue &lt;= 40)) &gt; 0.12. | Only the matching branch executes in classify. | Branch body |
| 13 | and np.mean(saturated & (hue &gt;= 19) & (hue &lt;= 40)) &gt; 0.12): | Function or method call | Applies np.mean to saturated & (hue &gt;= 19) & (hue &lt;= 40). | Runs when classify reaches the expression. | np.mean |
| 14 | return "volleyball" | Return | Exits with 'volleyball'. | Control and any result return to the caller. | Caller |
| 15 | if np.median(saturation) &lt; 45 and np.percentile(value, 90) - np.percentile(value, 10) &gt; 42: | Conditional | Checks np.median(saturation) &lt; 45 and np.percentile(value, 90) - np.percentile(value, 10) &gt; 42. | Only the matching branch executes in classify. | Branch body |
| 16 | return "football" | Return | Exits with 'football'. | Control and any result return to the caller. | Caller |
| 17 | return "sports ball" | Return | Exits with 'sports ball'. | Control and any result return to the caller. | Caller |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | def find_balls(gray, image, depth, intrinsics): | Function definition | Binds find_balls with arguments gray, image, depth, intrinsics . | Defines the callable during module or class initialization; body runs on invocation. | find_balls |
| 21 | """Return pixel circles and camera-frame centers of balls confirmed by depth.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 22 | circles = cv2.HoughCircles( | Assignment / annotation | Updates circles from cv2.HoughCircles(cv2.medianBlur(gray, 5), cv2.HOUGH_GRADIENT, 1.2, 32, param1=80, param2=24, minRadius=10, maxRadius=75). | Evaluated in find_balls; state changes may affect later calls. | circles |
| 23 | cv2.medianBlur(gray, 5), cv2.HOUGH_GRADIENT, 1.2, 32, | Function or method call | Applies cv2.medianBlur to gray, 5. | Runs when find_balls reaches the expression. | cv2.medianBlur |
| 24 | param1=80, param2=24, minRadius=10, maxRadius=75, | Statement / continuation | Contributes param1=80, param2=24, minRadius=10, maxRadius=75, to the surrounding expression, declaration or configuration. | Interpreted in find_balls; effects depend on adjacent lines. | Enclosing construct |
| 25 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | if circles is None: | Conditional | Checks circles is None. | Only the matching branch executes in find_balls. | Branch body |
| 27 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 28 | hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV) | Assignment / annotation | Updates hsv from cv2.cvtColor(image, cv2.COLOR_BGR2HSV). | Evaluated in find_balls; state changes may affect later calls. | hsv |
| 29 | height, width = depth.shape | Assignment / annotation | Updates (height, width) from depth.shape. | Evaluated in find_balls; state changes may affect later calls. | (height, width) |
| 30 | fx, fy, cx, cy = intrinsics | Assignment / annotation | Updates (fx, fy, cx, cy) from intrinsics. | Evaluated in find_balls; state changes may affect later calls. | (fx, fy, cx, cy) |
| 31 | matches = [] | Assignment / annotation | Updates matches from []. | Evaluated in find_balls; state changes may affect later calls. | matches |
| 32 | for u, v, r in circles[0]: | Iteration | Binds (u, v, r) for members of circles[0]. | Repeats the enclosed operations in find_balls. | Loop body |
| 33 | if not (r &lt;= u &lt; width - r and r &lt;= v &lt; height - r): | Conditional | Checks not (r &lt;= u &lt; width - r and r &lt;= v &lt; height - r). | Only the matching branch executes in find_balls. | Branch body |
| 34 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in find_balls; effects depend on adjacent lines. | Enclosing construct |
| 35 | ys, xs = np.mgrid[int(v-r):int(v+r):3, int(u-r):int(u+r):3] | Assignment / annotation | Updates (ys, xs) from np.mgrid[int(v - r):int(v + r):3, int(u - r):int(u + r):3]. | Evaluated in find_balls; state changes may affect later calls. | (ys, xs) |
| 36 | inside = (xs-u)**2 + (ys-v)**2 &lt; (0.7*r)**2 | Assignment / annotation | Updates inside from (xs - u) ** 2 + (ys - v) ** 2 &lt; (0.7 * r) ** 2. | Evaluated in find_balls; state changes may affect later calls. | inside |
| 37 | ys, xs = ys[inside], xs[inside] | Assignment / annotation | Updates (ys, xs) from (ys[inside], xs[inside]). | Evaluated in find_balls; state changes may affect later calls. | (ys, xs) |
| 38 | z = depth[ys, xs] | Assignment / annotation | Updates z from depth[ys, xs]. | Evaluated in find_balls; state changes may affect later calls. | z |
| 39 | valid = np.isfinite(z) & (0.12 &lt; z) & (z &lt; 7.0) | Assignment / annotation | Updates valid from np.isfinite(z) & (0.12 &lt; z) & (z &lt; 7.0). | Evaluated in find_balls; state changes may affect later calls. | valid |
| 40 | if valid.sum() &lt; max(18, 0.8 * len(z)): | Conditional | Checks valid.sum() &lt; max(18, 0.8 * len(z)). | Only the matching branch executes in find_balls. | Branch body |
| 41 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in find_balls; effects depend on adjacent lines. | Enclosing construct |
| 42 | ys, xs, z = ys[valid], xs[valid], z[valid] | Assignment / annotation | Updates (ys, xs, z) from (ys[valid], xs[valid], z[valid]). | Evaluated in find_balls; state changes may affect later calls. | (ys, xs, z) |
| 43 | points = np.column_stack(((xs-cx)*z/fx, (ys-cy)*z/fy, z)) | Assignment / annotation | Updates points from np.column_stack(((xs - cx) * z / fx, (ys - cy) * z / fy, z)). | Evaluated in find_balls; state changes may affect later calls. | points |
| 44 | mean = points.mean(axis=0) | Assignment / annotation | Updates mean from points.mean(axis=0). | Evaluated in find_balls; state changes may affect later calls. | mean |
| 45 | local = points - mean | Assignment / annotation | Updates local from points - mean. | Evaluated in find_balls; state changes may affect later calls. | local |
| 46 | coefficients = np.linalg.lstsq( | Assignment / annotation | Updates coefficients from np.linalg.lstsq(np.column_stack((2 * local, np.ones(len(local)))), np.sum(local ** 2, axis=1), rcond=None)[0]. | Evaluated in find_balls; state changes may affect later calls. | coefficients |
| 47 | np.column_stack((2*local, np.ones(len(local)))), | Function or method call | Applies np.column_stack to (2 * local, np.ones(len(local))). | Runs when find_balls reaches the expression. | np.column_stack |
| 48 | np.sum(local**2, axis=1), rcond=None, | Function or method call | Applies np.sum to local ** 2. | Runs when find_balls reaches the expression. | np.sum |
| 49 | )[0] | Statement / continuation | Contributes )[0] to the surrounding expression, declaration or configuration. | Interpreted in find_balls; effects depend on adjacent lines. | Enclosing construct |
| 50 | center = coefficients[:3] + mean | Assignment / annotation | Updates center from coefficients[:3] + mean. | Evaluated in find_balls; state changes may affect later calls. | center |
| 51 | distances = np.linalg.norm(points - center, axis=1) | Assignment / annotation | Updates distances from np.linalg.norm(points - center, axis=1). | Evaluated in find_balls; state changes may affect later calls. | distances |
| 52 | radius = np.median(distances) | Assignment / annotation | Updates radius from np.median(distances). | Evaluated in find_balls; state changes may affect later calls. | radius |
| 53 | if (not 0.08 &lt;= radius &lt;= 0.15 | Conditional | Checks not 0.08 &lt;= radius &lt;= 0.15 or np.percentile(np.abs(distances - radius), 90) &gt; 0.006 or (not 0.7 &lt; r * center[2] / (fx * radius) &lt; 1.45). | Only the matching branch executes in find_balls. | Branch body |
| 54 | or np.percentile(np.abs(distances-radius), 90) &gt; 0.006 | Function or method call | Applies np.percentile to np.abs(distances - radius), 90. | Runs when find_balls reaches the expression. | np.percentile |
| 55 | or not 0.7 &lt; r * center[2] / (fx * radius) &lt; 1.45): | Statement / continuation | Contributes or not 0.7 &lt; r * center[2] / (fx * radius) &lt; 1.45): to the surrounding expression, declaration or configuration. | Interpreted in find_balls; effects depend on adjacent lines. | Enclosing construct |
| 56 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in find_balls; effects depend on adjacent lines. | Enclosing construct |
| 57 | matches.append((classify(hsv[ys, xs]), (u, v, r), center)) | Function or method call | Applies matches.append to (classify(hsv[ys, xs]), (u, v, r), center). | Runs when find_balls reaches the expression. | matches.append |
| 58 | return matches | Return | Exits with matches. | Control and any result return to the caller. | Caller |

<a id="f-5407b279f28ee5"></a>

#### 10.1225 Booster_T2/tools/dashboard_simulation_capture.py

- Package and format — · python · simulation. 164 lines.
- Role Publish JPEG previews of the Gazebo and RViz windows owned by this walk..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions XImage L16, X11Capture L26, windows L77, publish_frames L106, main L143, __init__ L27, close L48, frame L51.

**Original source with line numbers**

```python
    1  """Publish JPEG previews of the Gazebo and RViz windows owned by this walk."""
    2  
    3  import argparse
    4  import ctypes as c
    5  import fcntl
    6  import os
    7  from pathlib import Path
    8  import re
    9  import signal
   10  import subprocess
   11  import time
   12  
   13  from PIL import Image
   14  
   15  
   16  class XImage(c.Structure):
   17      _fields_ = [
   18          ("width", c.c_int), ("height", c.c_int), ("xoffset", c.c_int),
   19          ("format", c.c_int), ("data", c.c_void_p), ("byte_order", c.c_int),
   20          ("bitmap_unit", c.c_int), ("bitmap_bit_order", c.c_int), ("bitmap_pad", c.c_int),
   21          ("depth", c.c_int), ("bytes_per_line", c.c_int), ("bits_per_pixel", c.c_int),
   22          ("red_mask", c.c_ulong), ("green_mask", c.c_ulong), ("blue_mask", c.c_ulong),
   23      ]
   24  
   25  
   26  class X11Capture:
   27      def __init__(self):
   28          self.x11 = x11 = c.CDLL("libX11.so.6")
   29          d, window, uint = c.c_void_p, c.c_ulong, c.c_uint
   30          x11.XOpenDisplay.argtypes, x11.XOpenDisplay.restype = [c.c_char_p], d
   31          x11.XCloseDisplay.argtypes = [d]
   32          x11.XGetGeometry.argtypes = [
   33              d, window, c.POINTER(window), c.POINTER(c.c_int), c.POINTER(c.c_int),
   34              c.POINTER(uint), c.POINTER(uint), c.POINTER(uint), c.POINTER(uint),
   35          ]
   36          x11.XGetImage.argtypes = [d, window, c.c_int, c.c_int, uint, uint, window, c.c_int]
   37          x11.XGetImage.restype = c.POINTER(XImage)
   38          x11.XDestroyImage.argtypes = [c.POINTER(XImage)]
   39          # A window can be resized or destroyed between X11 requests.
   40          handler = c.CFUNCTYPE(c.c_int, d, d)
   41          self.error_handler = handler(lambda _display, _error: 0)
   42          x11.XSetErrorHandler.argtypes = [handler]
   43          x11.XSetErrorHandler(self.error_handler)
   44          self.display = x11.XOpenDisplay(None)
   45          if not self.display:
   46              raise RuntimeError("Cannot open the X11 display for the dashboard views.")
   47  
   48      def close(self):
   49          self.x11.XCloseDisplay(self.display)
   50  
   51      def frame(self, window):
   52          root, x, y = c.c_ulong(), c.c_int(), c.c_int()
   53          width, height, border, depth = (c.c_uint() for _ in range(4))
   54          if not self.x11.XGetGeometry(
   55              self.display, window, c.byref(root), c.byref(x), c.byref(y),
   56              c.byref(width), c.byref(height), c.byref(border), c.byref(depth),
   57          ):
   58              return None
   59          image = self.x11.XGetImage(
   60              self.display, window, 0, 0, width.value, height.value, c.c_ulong(-1), 2,
   61          )
   62          if not image:
   63              return None
   64          try:
   65              pixels = image.contents
   66              if (pixels.bits_per_pixel, pixels.byte_order, pixels.red_mask,
   67                  pixels.green_mask, pixels.blue_mask) != (32, 0, 0xff0000, 0x00ff00, 0x0000ff):
   68                  return None
   69              data = c.string_at(pixels.data, pixels.bytes_per_line * pixels.height)
   70              return Image.frombytes(
   71                  "RGB", (pixels.width, pixels.height), data, "raw", "BGRX", pixels.bytes_per_line, 1,
   72              )
   73          finally:
   74              self.x11.XDestroyImage(image)
   75  
   76  
   77  def windows(groups):
   78      tree = subprocess.run(
   79          ["xwininfo", "-root", "-tree"], capture_output=True, text=True, check=True, timeout=2,
   80      ).stdout
   81      found = {}
   82      for window, title in re.findall(r'^\s*(0x[0-9a-f]+) "([^"]+)"', tree, flags=re.MULTILINE):
   83          if title == "Gazebo Sim":
   84              view = "gazebo"
   85          elif "physical_navigation.rviz" in title and title.endswith("RViz"):
   86              view = "physical-rviz"
   87          elif "gazebo_t2_walk.rviz" in title and title.endswith("RViz"):
   88              view = "rviz"
   89          else:
   90              continue
   91          if view not in groups:
   92              continue
   93          prop = subprocess.run(
   94              ["xprop", "-id", window, "_NET_WM_PID"], capture_output=True, text=True, timeout=2,
   95          ).stdout
   96          match = re.search(r"= (\d+)\s*$", prop)
   97          if match:
   98              try:
   99                  if os.getpgid(int(match[1])) == groups[view]:
  100                      found[view] = int(window, 16)
  101              except ProcessLookupError:
  102                  continue
  103      return found
  104  
  105  
  106  def publish_frames(directory, groups):
  107      directory.mkdir(mode=0o700, exist_ok=True, parents=True)
  108      with (directory / (".physical-capture.lock" if "physical-rviz" in groups else ".capture.lock")).open("a") as lock:
  109          try:
  110              fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
  111          except BlockingIOError:
  112              raise RuntimeError("Another capture is already publishing these dashboard views.") from None
  113          capture = X11Capture()
  114          files = {view: directory / f"{view}.jpg" for view in groups}
  115          try:
  116              next_scan = 0.0
  117              known = {}
  118              while True:
  119                  now = time.monotonic()
  120                  if now >= next_scan:
  121                      try:
  122                          known = windows(groups)
  123                      except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
  124                          pass
  125                      next_scan = now + 1.0
  126                  for view, window in known.items():
  127                      frame = capture.frame(window)
  128                      if frame is None:
  129                          continue
  130                      frame.thumbnail((1280, 900), Image.Resampling.LANCZOS)
  131                      target = files[view]
  132                      temporary = target.with_suffix(".tmp")
  133                      frame.save(temporary, format="JPEG", quality=82)
  134                      temporary.replace(target)
  135                  time.sleep(max(0.0, 0.20 - (time.monotonic() - now)))
  136          finally:
  137              capture.close()
  138              for path in files.values():
  139                  path.unlink(missing_ok=True)
  140                  path.with_suffix(".tmp").unlink(missing_ok=True)
  141  
  142  
  143  def main():
  144      parser = argparse.ArgumentParser(description=__doc__)
  145      parser.add_argument("directory", type=Path)
  146      parser.add_argument("gazebo_group", type=int, nargs="?")
  147      parser.add_argument("rviz_group", type=int, nargs="?")
  148      parser.add_argument("--physical-rviz", type=int, metavar="PROCESS_GROUP")
  149      args = parser.parse_args()
  150      if args.physical_rviz is not None and args.gazebo_group is None:
  151          groups = {"physical-rviz": args.physical_rviz}
  152      elif args.physical_rviz is None and args.gazebo_group is not None and args.rviz_group is not None:
  153          groups = {"gazebo": args.gazebo_group, "rviz": args.rviz_group}
  154      else:
  155          parser.error("specify both simulation process groups or --physical-rviz")
  156      signal.signal(signal.SIGTERM, signal.default_int_handler)
  157      try:
  158          publish_frames(args.directory, groups)
  159      except KeyboardInterrupt:
  160          pass
  161  
  162  
  163  if __name__ == "__main__":
  164      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Publish JPEG previews of the Gazebo and RViz windows owned by this walk.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import ctypes as c | Python import | import ctypes as c | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import fcntl | Python import | import fcntl | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import signal | Python import | import signal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from PIL import Image | Python import | from PIL import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class XImage(c.Structure): | Class definition | Binds XImage with bases c.Structure. | Class body is evaluated when the definition is reached. | XImage |
| 17 | _fields_ = [ | Assignment / annotation | Updates _fields_ from [('width', c.c_int), ('height', c.c_int), ('xoffset', c.c_int), ('format', c.c_int), ('data', c.c_void_p), ('byte_order', c.c_int), ('bitmap_unit', c.c_int), (…. | Evaluated in XImage; state changes may affect later calls. | _fields_ |
| 18 | ("width", c.c_int), ("height", c.c_int), ("xoffset", c.c_int), | Statement / continuation | Contributes ("width", c.c_int), ("height", c.c_int), ("xoffset", c.c_int), to the surrounding expression, declaration or configuration. | Interpreted in XImage; effects depend on adjacent lines. | Enclosing construct |
| 19 | ("format", c.c_int), ("data", c.c_void_p), ("byte_order", c.c_int), | Statement / continuation | Contributes ("format", c.c_int), ("data", c.c_void_p), ("byte_order", c.c_int), to the surrounding expression, declaration or configuration. | Interpreted in XImage; effects depend on adjacent lines. | Enclosing construct |
| 20 | ("bitmap_unit", c.c_int), ("bitmap_bit_order", c.c_int), ("bitmap_pad", c.c_int), | Statement / continuation | Contributes ("bitmap_unit", c.c_int), ("bitmap_bit_order", c.c_int), ("bitmap_pad", c.c_int), to the surrounding expression, declaration or configuration. | Interpreted in XImage; effects depend on adjacent lines. | Enclosing construct |
| 21 | ("depth", c.c_int), ("bytes_per_line", c.c_int), ("bits_per_pixel", c.c_int), | Statement / continuation | Contributes ("depth", c.c_int), ("bytes_per_line", c.c_int), ("bits_per_pixel", c.c_int), to the surrounding expression, declaration or configuration. | Interpreted in XImage; effects depend on adjacent lines. | Enclosing construct |
| 22 | ("red_mask", c.c_ulong), ("green_mask", c.c_ulong), ("blue_mask", c.c_ulong), | Statement / continuation | Contributes ("red_mask", c.c_ulong), ("green_mask", c.c_ulong), ("blue_mask", c.c_ulong), to the surrounding expression, declaration or configuration. | Interpreted in XImage; effects depend on adjacent lines. | Enclosing construct |
| 23 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | class X11Capture: | Class definition | Binds X11Capture with bases object. | Class body is evaluated when the definition is reached. | X11Capture |
| 27 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 28 | self.x11 = x11 = c.CDLL("libX11.so.6") | Assignment / annotation | Updates self.x11, x11 from c.CDLL('libX11.so.6'). | Evaluated in X11Capture.__init__; state changes may affect later calls. | self.x11, x11 |
| 29 | d, window, uint = c.c_void_p, c.c_ulong, c.c_uint | Assignment / annotation | Updates (d, window, uint) from (c.c_void_p, c.c_ulong, c.c_uint). | Evaluated in X11Capture.__init__; state changes may affect later calls. | (d, window, uint) |
| 30 | x11.XOpenDisplay.argtypes, x11.XOpenDisplay.restype = [c.c_char_p], d | Assignment / annotation | Updates (x11.XOpenDisplay.argtypes, x11.XOpenDisplay.restype) from ([c.c_char_p], d). | Evaluated in X11Capture.__init__; state changes may affect later calls. | (x11.XOpenDisplay.argtypes, x11.XOpenDisplay.restype) |
| 31 | x11.XCloseDisplay.argtypes = [d] | Assignment / annotation | Updates x11.XCloseDisplay.argtypes from [d]. | Evaluated in X11Capture.__init__; state changes may affect later calls. | x11.XCloseDisplay.argtypes |
| 32 | x11.XGetGeometry.argtypes = [ | Assignment / annotation | Updates x11.XGetGeometry.argtypes from [d, window, c.POINTER(window), c.POINTER(c.c_int), c.POINTER(c.c_int), c.POINTER(uint), c.POINTER(uint), c.POINTER(uint), c.POINTER(uint)]. | Evaluated in X11Capture.__init__; state changes may affect later calls. | x11.XGetGeometry.argtypes |
| 33 | d, window, c.POINTER(window), c.POINTER(c.c_int), c.POINTER(c.c_int), | Function or method call | Applies c.POINTER to window. | Runs when X11Capture.__init__ reaches the expression. | c.POINTER |
| 34 | c.POINTER(uint), c.POINTER(uint), c.POINTER(uint), c.POINTER(uint), | Function or method call | Applies c.POINTER to uint. | Runs when X11Capture.__init__ reaches the expression. | c.POINTER |
| 35 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | x11.XGetImage.argtypes = [d, window, c.c_int, c.c_int, uint, uint, window, c.c_int] | Assignment / annotation | Updates x11.XGetImage.argtypes from [d, window, c.c_int, c.c_int, uint, uint, window, c.c_int]. | Evaluated in X11Capture.__init__; state changes may affect later calls. | x11.XGetImage.argtypes |
| 37 | x11.XGetImage.restype = c.POINTER(XImage) | Assignment / annotation | Updates x11.XGetImage.restype from c.POINTER(XImage). | Evaluated in X11Capture.__init__; state changes may affect later calls. | x11.XGetImage.restype |
| 38 | x11.XDestroyImage.argtypes = [c.POINTER(XImage)] | Assignment / annotation | Updates x11.XDestroyImage.argtypes from [c.POINTER(XImage)]. | Evaluated in X11Capture.__init__; state changes may affect later calls. | x11.XDestroyImage.argtypes |
| 39 | # A window can be resized or destroyed between X11 requests. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | handler = c.CFUNCTYPE(c.c_int, d, d) | Assignment / annotation | Updates handler from c.CFUNCTYPE(c.c_int, d, d). | Evaluated in X11Capture.__init__; state changes may affect later calls. | handler |
| 41 | self.error_handler = handler(lambda _display, _error: 0) | Assignment / annotation | Updates self.error_handler from handler(lambda _display, _error: 0). | Evaluated in X11Capture.__init__; state changes may affect later calls. | self.error_handler |
| 42 | x11.XSetErrorHandler.argtypes = [handler] | Assignment / annotation | Updates x11.XSetErrorHandler.argtypes from [handler]. | Evaluated in X11Capture.__init__; state changes may affect later calls. | x11.XSetErrorHandler.argtypes |
| 43 | x11.XSetErrorHandler(self.error_handler) | Function or method call | Applies x11.XSetErrorHandler to self.error_handler. | Runs when X11Capture.__init__ reaches the expression. | x11.XSetErrorHandler |
| 44 | self.display = x11.XOpenDisplay(None) | Assignment / annotation | Updates self.display from x11.XOpenDisplay(None). | Evaluated in X11Capture.__init__; state changes may affect later calls. | self.display |
| 45 | if not self.display: | Conditional | Checks not self.display. | Only the matching branch executes in X11Capture.__init__. | Branch body |
| 46 | raise RuntimeError("Cannot open the X11 display for the dashboard views.") | Exception | Raises RuntimeError('Cannot open the X11 display for the dashboard views.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def close(self): | Function definition | Binds close with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | close |
| 49 | self.x11.XCloseDisplay(self.display) | Function or method call | Applies self.x11.XCloseDisplay to self.display. | Runs when X11Capture.close reaches the expression. | self.x11.XCloseDisplay |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def frame(self, window): | Function definition | Binds frame with arguments self, window . | Defines the callable during module or class initialization; body runs on invocation. | frame |
| 52 | root, x, y = c.c_ulong(), c.c_int(), c.c_int() | Assignment / annotation | Updates (root, x, y) from (c.c_ulong(), c.c_int(), c.c_int()). | Evaluated in X11Capture.frame; state changes may affect later calls. | (root, x, y) |
| 53 | width, height, border, depth = (c.c_uint() for _ in range(4)) | Assignment / annotation | Updates (width, height, border, depth) from (c.c_uint() for _ in range(4)). | Evaluated in X11Capture.frame; state changes may affect later calls. | (width, height, border, depth) |
| 54 | if not self.x11.XGetGeometry( | Conditional | Checks not self.x11.XGetGeometry(self.display, window, c.byref(root), c.byref(x), c.byref(y), c.byref(width), c.byref(height), c.byref(border), c.byref(depth)). | Only the matching branch executes in X11Capture.frame. | Branch body |
| 55 | self.display, window, c.byref(root), c.byref(x), c.byref(y), | Function or method call | Applies c.byref to root. | Runs when X11Capture.frame reaches the expression. | c.byref |
| 56 | c.byref(width), c.byref(height), c.byref(border), c.byref(depth), | Function or method call | Applies c.byref to width. | Runs when X11Capture.frame reaches the expression. | c.byref |
| 57 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in X11Capture.frame; effects depend on adjacent lines. | Enclosing construct |
| 58 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 59 | image = self.x11.XGetImage( | Assignment / annotation | Updates image from self.x11.XGetImage(self.display, window, 0, 0, width.value, height.value, c.c_ulong(-1), 2). | Evaluated in X11Capture.frame; state changes may affect later calls. | image |
| 60 | self.display, window, 0, 0, width.value, height.value, c.c_ulong(-1), 2, | Function or method call | Applies c.c_ulong to -1. | Runs when X11Capture.frame reaches the expression. | c.c_ulong |
| 61 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | if not image: | Conditional | Checks not image. | Only the matching branch executes in X11Capture.frame. | Branch body |
| 63 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 64 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in X11Capture.frame; effects depend on adjacent lines. | Enclosing construct |
| 65 | pixels = image.contents | Assignment / annotation | Updates pixels from image.contents. | Evaluated in X11Capture.frame; state changes may affect later calls. | pixels |
| 66 | if (pixels.bits_per_pixel, pixels.byte_order, pixels.red_mask, | Conditional | Checks (pixels.bits_per_pixel, pixels.byte_order, pixels.red_mask, pixels.green_mask, pixels.blue_mask) != (32, 0, 16711680, 65280, 255). | Only the matching branch executes in X11Capture.frame. | Branch body |
| 67 | pixels.green_mask, pixels.blue_mask) != (32, 0, 0xff0000, 0x00ff00, 0x0000ff): | Statement / continuation | Contributes pixels.green_mask, pixels.blue_mask) != (32, 0, 0xff0000, 0x00ff00, 0x0000ff): to the surrounding expression, declaration or configuration. | Interpreted in X11Capture.frame; effects depend on adjacent lines. | Enclosing construct |
| 68 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 69 | data = c.string_at(pixels.data, pixels.bytes_per_line * pixels.height) | Assignment / annotation | Updates data from c.string_at(pixels.data, pixels.bytes_per_line * pixels.height). | Evaluated in X11Capture.frame; state changes may affect later calls. | data |
| 70 | return Image.frombytes( | Return | Exits with Image.frombytes('RGB', (pixels.width, pixels.height), data, 'raw', 'BGRX', pixels.bytes_per_line, 1). | Control and any result return to the caller. | Caller |
| 71 | "RGB", (pixels.width, pixels.height), data, "raw", "BGRX", pixels.bytes_per_line, 1, | Statement / continuation | Contributes "RGB", (pixels.width, pixels.height), data, "raw", "BGRX", pixels.bytes_per_line, 1, to the surrounding expression, declaration or configuration. | Interpreted in X11Capture.frame; effects depend on adjacent lines. | Enclosing construct |
| 72 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in X11Capture.frame; effects depend on adjacent lines. | Enclosing construct |
| 74 | self.x11.XDestroyImage(image) | Function or method call | Applies self.x11.XDestroyImage to image. | Runs when X11Capture.frame reaches the expression. | self.x11.XDestroyImage |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def windows(groups): | Function definition | Binds windows with arguments groups . | Defines the callable during module or class initialization; body runs on invocation. | windows |
| 78 | tree = subprocess.run( | API call | Invokes subprocess.run with the resolved arguments. | ['xwininfo', '-root', '-tree'], capture_output=True, text=True, check=True, timeout=2. Runs in windows. | subprocess.run |
| 79 | ["xwininfo", "-root", "-tree"], capture_output=True, text=True, check=True, timeout=2, | Statement / continuation | Contributes ["xwininfo", "-root", "-tree"], capture_output=True, text=True, check=True, timeout=2, to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 80 | ).stdout | Statement / continuation | Contributes ).stdout to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 81 | found = {} | Assignment / annotation | Updates found from {}. | Evaluated in windows; state changes may affect later calls. | found |
| 82 | for window, title in re.findall(r'^\\s*(0x[0-9a-f]+) "([^"]+)"', tree, flags=re.MULTILINE): | Iteration | Binds (window, title) for members of re.findall('^\\\\s*(0x[0-9a-f]+) "([^"]+)"', tree, flags=re.MULTILINE). | Repeats the enclosed operations in windows. | Loop body |
| 83 | if title == "Gazebo Sim": | Conditional | Checks title == 'Gazebo Sim'. | Only the matching branch executes in windows. | Branch body |
| 84 | view = "gazebo" | Assignment / annotation | Updates view from 'gazebo'. | Evaluated in windows; state changes may affect later calls. | view |
| 85 | elif "physical_navigation.rviz" in title and title.endswith("RViz"): | Conditional | Checks 'physical_navigation.rviz' in title and title.endswith('RViz'). | Only the matching branch executes in windows. | Branch body |
| 86 | view = "physical-rviz" | Assignment / annotation | Updates view from 'physical-rviz'. | Evaluated in windows; state changes may affect later calls. | view |
| 87 | elif "gazebo_t2_walk.rviz" in title and title.endswith("RViz"): | Conditional | Checks 'gazebo_t2_walk.rviz' in title and title.endswith('RViz'). | Only the matching branch executes in windows. | Branch body |
| 88 | view = "rviz" | Assignment / annotation | Updates view from 'rviz'. | Evaluated in windows; state changes may affect later calls. | view |
| 89 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 90 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 91 | if view not in groups: | Conditional | Checks view not in groups. | Only the matching branch executes in windows. | Branch body |
| 92 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 93 | prop = subprocess.run( | API call | Invokes subprocess.run with the resolved arguments. | ['xprop', '-id', window, '_NET_WM_PID'], capture_output=True, text=True, timeout=2. Runs in windows. | subprocess.run |
| 94 | ["xprop", "-id", window, "_NET_WM_PID"], capture_output=True, text=True, timeout=2, | Statement / continuation | Contributes ["xprop", "-id", window, "_NET_WM_PID"], capture_output=True, text=True, timeout=2, to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 95 | ).stdout | Statement / continuation | Contributes ).stdout to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 96 | match = re.search(r"= (\\d+)\\s*$", prop) | Assignment / annotation | Updates match from re.search('= (\\\\d+)\\\\s*$', prop). | Evaluated in windows; state changes may affect later calls. | match |
| 97 | if match: | Conditional | Checks match. | Only the matching branch executes in windows. | Branch body |
| 98 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 99 | if os.getpgid(int(match[1])) == groups[view]: | Conditional | Checks os.getpgid(int(match[1])) == groups[view]. | Only the matching branch executes in windows. | Branch body |
| 100 | found[view] = int(window, 16) | Assignment / annotation | Updates found[view] from int(window, 16). | Evaluated in windows; state changes may affect later calls. | found[view] |
| 101 | except ProcessLookupError: | Statement / continuation | Contributes except ProcessLookupError: to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 102 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in windows; effects depend on adjacent lines. | Enclosing construct |
| 103 | return found | Return | Exits with found. | Control and any result return to the caller. | Caller |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | def publish_frames(directory, groups): | Function definition | Binds publish_frames with arguments directory, groups . | Defines the callable during module or class initialization; body runs on invocation. | publish_frames |
| 107 | directory.mkdir(mode=0o700, exist_ok=True, parents=True) | Function or method call | Applies directory.mkdir to the configured arguments. | Runs when publish_frames reaches the expression. | directory.mkdir |
| 108 | with (directory / (".physical-capture.lock" if "physical-rviz" in groups else ".capture.lock")).open("a") as lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 109 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in publish_frames; effects depend on adjacent lines. | Enclosing construct |
| 110 | fcntl.flock(lock, fcntl.LOCK_EX \| fcntl.LOCK_NB) | Function or method call | Applies fcntl.flock to lock, fcntl.LOCK_EX \| fcntl.LOCK_NB. | Runs when publish_frames reaches the expression. | fcntl.flock |
| 111 | except BlockingIOError: | Statement / continuation | Contributes except BlockingIOError: to the surrounding expression, declaration or configuration. | Interpreted in publish_frames; effects depend on adjacent lines. | Enclosing construct |
| 112 | raise RuntimeError("Another capture is already publishing these dashboard views.") from None | Exception | Raises RuntimeError('Another capture is already publishing these dashboard views.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 113 | capture = X11Capture() | Assignment / annotation | Updates capture from X11Capture(). | Evaluated in publish_frames; state changes may affect later calls. | capture |
| 114 | files = {view: directory / f"{view}.jpg" for view in groups} | Assignment / annotation | Updates files from {view: directory / f'{view}.jpg' for view in groups}. | Evaluated in publish_frames; state changes may affect later calls. | files |
| 115 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in publish_frames; effects depend on adjacent lines. | Enclosing construct |
| 116 | next_scan = 0.0 | Assignment / annotation | Updates next_scan from 0.0. | Evaluated in publish_frames; state changes may affect later calls. | next_scan |
| 117 | known = {} | Assignment / annotation | Updates known from {}. | Evaluated in publish_frames; state changes may affect later calls. | known |
| 118 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 119 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in publish_frames; state changes may affect later calls. | now |
| 120 | if now &gt;= next_scan: | Conditional | Checks now &gt;= next_scan. | Only the matching branch executes in publish_frames. | Branch body |
| 121 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in publish_frames; effects depend on adjacent lines. | Enclosing construct |
| 122 | known = windows(groups) | Assignment / annotation | Updates known from windows(groups). | Evaluated in publish_frames; state changes may affect later calls. | known |
| 123 | except (subprocess.CalledProcessError, subprocess.TimeoutExpired): | Statement / continuation | Contributes except (subprocess.CalledProcessError, subprocess.TimeoutExpired): to the surrounding expression, declaration or configuration. | Interpreted in publish_frames; effects depend on adjacent lines. | Enclosing construct |
| 124 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | next_scan = now + 1.0 | Assignment / annotation | Updates next_scan from now + 1.0. | Evaluated in publish_frames; state changes may affect later calls. | next_scan |
| 126 | for view, window in known.items(): | Iteration | Binds (view, window) for members of known.items(). | Repeats the enclosed operations in publish_frames. | Loop body |
| 127 | frame = capture.frame(window) | Assignment / annotation | Updates frame from capture.frame(window). | Evaluated in publish_frames; state changes may affect later calls. | frame |
| 128 | if frame is None: | Conditional | Checks frame is None. | Only the matching branch executes in publish_frames. | Branch body |
| 129 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in publish_frames; effects depend on adjacent lines. | Enclosing construct |
| 130 | frame.thumbnail((1280, 900), Image.Resampling.LANCZOS) | Function or method call | Applies frame.thumbnail to (1280, 900), Image.Resampling.LANCZOS. | Runs when publish_frames reaches the expression. | frame.thumbnail |
| 131 | target = files[view] | Assignment / annotation | Updates target from files[view]. | Evaluated in publish_frames; state changes may affect later calls. | target |
| 132 | temporary = target.with_suffix(".tmp") | Assignment / annotation | Updates temporary from target.with_suffix('.tmp'). | Evaluated in publish_frames; state changes may affect later calls. | temporary |
| 133 | frame.save(temporary, format="JPEG", quality=82) | Function or method call | Applies frame.save to temporary. | Runs when publish_frames reaches the expression. | frame.save |
| 134 | temporary.replace(target) | Function or method call | Applies temporary.replace to target. | Runs when publish_frames reaches the expression. | temporary.replace |
| 135 | time.sleep(max(0.0, 0.20 - (time.monotonic() - now))) | Function or method call | Applies time.sleep to max(0.0, 0.2 - (time.monotonic() - now)). | Runs when publish_frames reaches the expression. | time.sleep |
| 136 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in publish_frames; effects depend on adjacent lines. | Enclosing construct |
| 137 | capture.close() | Function or method call | Applies capture.close to the configured arguments. | Runs when publish_frames reaches the expression. | capture.close |
| 138 | for path in files.values(): | Iteration | Binds path for members of files.values(). | Repeats the enclosed operations in publish_frames. | Loop body |
| 139 | path.unlink(missing_ok=True) | Function or method call | Applies path.unlink to the configured arguments. | Runs when publish_frames reaches the expression. | path.unlink |
| 140 | path.with_suffix(".tmp").unlink(missing_ok=True) | Function or method call | Applies path.with_suffix('.tmp').unlink to the configured arguments. | Runs when publish_frames reaches the expression. | path.with_suffix('.tmp').unlink |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 144 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 145 | parser.add_argument("directory", type=Path) | Function or method call | Applies parser.add_argument to 'directory'. | Runs when main reaches the expression. | parser.add_argument |
| 146 | parser.add_argument("gazebo_group", type=int, nargs="?") | Function or method call | Applies parser.add_argument to 'gazebo_group'. | Runs when main reaches the expression. | parser.add_argument |
| 147 | parser.add_argument("rviz_group", type=int, nargs="?") | Function or method call | Applies parser.add_argument to 'rviz_group'. | Runs when main reaches the expression. | parser.add_argument |
| 148 | parser.add_argument("--physical-rviz", type=int, metavar="PROCESS_GROUP") | Function or method call | Applies parser.add_argument to '--physical-rviz'. | Runs when main reaches the expression. | parser.add_argument |
| 149 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 150 | if args.physical_rviz is not None and args.gazebo_group is None: | Conditional | Checks args.physical_rviz is not None and args.gazebo_group is None. | Only the matching branch executes in main. | Branch body |
| 151 | groups = {"physical-rviz": args.physical_rviz} | Assignment / annotation | Updates groups from {'physical-rviz': args.physical_rviz}. | Evaluated in main; state changes may affect later calls. | groups |
| 152 | elif args.physical_rviz is None and args.gazebo_group is not None and args.rviz_group is not None: | Conditional | Checks args.physical_rviz is None and args.gazebo_group is not None and (args.rviz_group is not None). | Only the matching branch executes in main. | Branch body |
| 153 | groups = {"gazebo": args.gazebo_group, "rviz": args.rviz_group} | Assignment / annotation | Updates groups from {'gazebo': args.gazebo_group, 'rviz': args.rviz_group}. | Evaluated in main; state changes may affect later calls. | groups |
| 154 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 155 | parser.error("specify both simulation process groups or --physical-rviz") | Function or method call | Applies parser.error to 'specify both simulation process groups or --physical-rviz'. | Runs when main reaches the expression. | parser.error |
| 156 | signal.signal(signal.SIGTERM, signal.default_int_handler) | Function or method call | Applies signal.signal to signal.SIGTERM, signal.default_int_handler. | Runs when main reaches the expression. | signal.signal |
| 157 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 158 | publish_frames(args.directory, groups) | Function or method call | Applies publish_frames to args.directory, groups. | Runs when main reaches the expression. | publish_frames |
| 159 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 160 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 164 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-8f6643e63b0b0c"></a>

#### 10.1226 Booster_T2/tools/dashboard_simulation_tasks.py

- Package and format — · python · simulation. 289 lines.
- Role Accept dashboard tasks for the virtual T2 and log observed map coverage..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_survey.yaml](part_015.md#f-3686d74b8cdfa3), [Booster_T2/tools/run_t2_gazebo_preview.py](part_089.md#f-7666ab75992e13), [Booster_T2/tools/run_t2_walk.py](part_089.md#f-18a2351b1eaaa4), [Booster_T2/tools/t2_frontier_explorer.py](part_089.md#f-5cef4fb98a4a62).
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](part_089.md#f-b5896f9323314c).
- Definitions dashboard_tasks L22, SimulationTasks L35, __init__ L36, cancel_object L67, manual_goal L76, survey_status L82, apply L92, resolve_object L137, pickup_command L195, command L244, manual_status L258, update_status L265.

**Original source with line numbers**

```python
    1  """Accept dashboard tasks for the virtual T2 and log observed map coverage."""
    2  
    3  from contextlib import contextmanager
    4  import json
    5  import math
    6  import re
    7  import socket
    8  import time
    9  
   10  import numpy as np
   11  import yaml
   12  
   13  from run_t2_gazebo_preview import SLAM
   14  from run_t2_walk import STOP_COMMAND
   15  from t2_frontier_explorer import CARRY_CLEARANCE, WalkingGrid
   16  from scipy.spatial.transform import Rotation
   17  from rclpy.time import Time
   18  from tf2_ros import TransformException
   19  
   20  
   21  @contextmanager
   22  def dashboard_tasks(directory, explorer, database, *, pickup=None):
   23      directory.mkdir(parents=True, exist_ok=True, mode=0o700)
   24      path = directory / "tasks.sock"
   25      with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver:
   26          receiver.bind(str(path))
   27          receiver.setblocking(False)
   28          try:
   29              yield SimulationTasks(receiver, explorer, database, directory, pickup=pickup)
   30          finally:
   31              path.unlink(missing_ok=True)
   32              (directory / "tasks.json").unlink(missing_ok=True)
   33  
   34  
   35  class SimulationTasks:
   36      def __init__(self, receiver, explorer, database, directory, *, pickup=None):
   37          self.receiver = receiver
   38          self.pickup = pickup
   39          self.returning_with_ball = False
   40          self.pickup_align_until = None
   41          self.retreat_origin = None
   42          self.retreat_until = None
   43          self.explorer = explorer
   44          self.database = database
   45          self.directory = directory
   46          params = yaml.safe_load((SLAM / "config/gazebo_corridor_survey.yaml").read_text())
   47          params = params["gazebo_corridor_mission"]["ros__parameters"]
   48          points = np.asarray(params["survey_waypoints"]).reshape(-1, 2)
   49          self.locations = {"start": (0., 0.), **{
   50              name.replace("_", " "): points[index]
   51              for name, index in zip(params["inspection_names"], params["inspection_indices"], strict=True)
   52          }}
   53          self.locations["hardware desk"] = self.locations["hardware"]
   54          self.paused = False
   55          self.task = "Explore"
   56          self.message = None
   57          self.next_update = 0.
   58          self.last_map = None
   59          self.observations = database.with_suffix(".observations.jsonl")
   60          self.landmarks = database.with_suffix(".landmarks.json")
   61          self.object_request = None
   62          self.fetch_requested = False
   63          self.object_goal = None
   64          self.next_lookup = 0.
   65          self.explorer.on_manual_goal = self.manual_goal
   66  
   67      def cancel_object(self):
   68          if self.pickup is not None:
   69              self.pickup.cancel()
   70          self.returning_with_ball = False
   71          self.pickup_align_until = None
   72          self.retreat_origin = None
   73          self.retreat_until = None
   74          self.object_request = None
   75  
   76      def manual_goal(self):
   77          self.cancel_object()
   78          self.paused = False
   79          self.task = "Floor click"
   80          self.message = None
   81  
   82      def survey_status(self, completed, total):
   83          # Commands submitted during survey never become pending work.
   84          try:
   85              self.receiver.recv(512)
   86          except BlockingIOError:
   87              pass
   88          self.task = "Survey and recognition"
   89          self.message = f"Waypoint {completed}/{total}. Commands open after the T2 returns."
   90          self.update_status(False)
   91  
   92      def apply(self, text):
   93          task = " ".join(text.lower().strip().rstrip(".").split())
   94          location = task.removeprefix("go to ")
   95          match = re.fullmatch(
   96              r"(?:find|go to) (?:the )?(football|soccer ball|basketball|volleyball)(?: and (?:then )?(fetch it))?",
   97              task,
   98          )
   99          portrait = bool(re.fullmatch(r"find (?:the )?first person in (?:the )?demo(?: video)?", task))
  100          if match or portrait:
  101              if match and match[2] and (match[1] not in ("football", "soccer ball") or self.pickup is None):
  102                  self.message = "Football pickup is available in the survey-first dashboard simulation."
  103                  return
  104              if match and match[2] and self.pickup.held:
  105                  self.message = "The T2 is already holding the football."
  106                  return
  107              self.cancel_object()
  108              self.object_request = ("person-1" if portrait else
  109                                     "football" if match[1] == "soccer ball" else match[1])
  110              self.fetch_requested = bool(match and match[2])
  111              self.object_goal = None
  112              self.next_lookup = 0.
  113              self.explorer.requested = None
  114              self.explorer.clear_path()
  115              self.paused = True
  116          elif task in ("stop", "explore", "resume exploration"):
  117              self.cancel_object()
  118              self.explorer.clear_path()
  119              self.explorer.requested = None
  120              self.explorer.goal_stalled = False
  121              self.explorer.scan_remaining = np.pi * 2
  122              self.explorer.scan_yaw = None
  123              self.paused = task == "stop"
  124          elif task == "return to start" or task.startswith("go to ") and location in self.locations:
  125              self.cancel_object()
  126              x, y = self.locations["start" if task == "return to start" else location]
  127              self.explorer.request_goal("map", x, y, manual=False)
  128              self.paused = False
  129          else:
  130              self.message = "Try Find the first person in the demo, Find the football and then fetch it, or Stop."
  131              return
  132          self.task = text
  133          self.message = None
  134          self.explorer.last_state = None
  135          self.explorer.plan_at = 0.
  136  
  137      def resolve_object(self, now):
  138          if self.object_request is None:
  139              return
  140          if self.object_goal is not None:
  141              if self.explorer.last_state == "Walking goal reached. Standing.":
  142                  self.paused = True
  143                  if self.returning_with_ball:
  144                      self.message = "Returned to the start holding the football."
  145                      self.cancel_object()
  146                  elif self.fetch_requested:
  147                      self.message = "At the football. Reaching with the Revo2 hands."
  148                      if self.pickup_align_until is None:
  149                          self.pickup_align_until = now + 15.
  150                  else:
  151                      self.message = ("Reached the portrait of the first demo person." if self.object_request == "person-1"
  152                                      else f"Reached the {self.object_request} approach point.")
  153                      self.cancel_object()
  154              return
  155          if now < self.next_lookup:
  156              return
  157          self.next_lookup = now + 1.
  158          if not self.landmarks.is_file():
  159              self.message = "Start the simulator with --landmarks to locate objects."
  160              return
  161          items = json.loads(self.landmarks.read_text())["landmarks"]
  162          locations = [np.asarray(item["xyz_m"][:2]) for item in items
  163                       if item["label"] == self.object_request]
  164          if not locations:
  165              self.message = f"The {self.object_request} has not been mapped. Explore or survey the corridor first."
  166              return
  167          observation = self.explorer.observe()
  168          if observation is None or self.explorer.map is None:
  169              self.message = "Waiting for a fresh map and robot pose."
  170              return
  171          position = observation[0]
  172          grid = WalkingGrid(self.explorer.map, ())
  173          if self.fetch_requested:
  174              try:
  175                  pose = self.explorer.tf.lookup_transform("map", "t2_gazebo_odom", Time()).transform
  176              except TransformException:
  177                  return
  178              q, t = pose.rotation, pose.translation
  179              ball = Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(self.pickup.ball) + (t.x, t.y, t.z)
  180              locations = [point for point in locations if np.linalg.norm(point - ball[:2]) < 0.55]
  181          for landmark in sorted(locations, key=lambda point: np.linalg.norm(point - position)):
  182              goal = (grid.approach_goal(position, landmark, min_range=0.57, max_range=0.73)
  183                      if self.fetch_requested else grid.approach_goal(position, landmark))
  184              if goal is not None:
  185                  if self.fetch_requested:
  186                      self.explorer.request_goal("map", *goal, manual=False, tolerance=0.055)
  187                  else:
  188                      self.explorer.request_goal("map", *goal, manual=False)
  189                  self.object_goal = goal
  190                  self.paused = False
  191                  self.message = None
  192                  return
  193          self.message = f"No observed walkable approach to the {self.object_request}."
  194  
  195      def pickup_command(self, data, now):
  196          if self.pickup.lifted:
  197              position = np.asarray(data.qpos[:2])
  198              if self.retreat_origin is None:
  199                  self.retreat_origin = position.copy()
  200                  self.retreat_until = data.time + 6.0
  201                  self.explorer.blockers.clear()
  202              if data.time < self.retreat_until and np.linalg.norm(position - self.retreat_origin) < 0.32:
  203                  observation = self.explorer.observe()
  204                  if observation is None:
  205                      return STOP_COMMAND
  206                  map_position, yaw, _ = observation
  207                  back = map_position - 0.07 * np.array((math.cos(yaw), math.sin(yaw)))
  208                  if WalkingGrid(self.explorer.map, (), clearance=CARRY_CLEARANCE).visible(map_position, back):
  209                      return -0.13, 0., 0.
  210              self.pickup_align_until = None
  211              self.returning_with_ball = True
  212              self.message = "Football lifted. Returning to the start."
  213              self.paused = False
  214              self.explorer.request_goal("map", *self.locations["start"], manual=False)
  215              self.explorer.last_state = None
  216              return STOP_COMMAND
  217          if self.pickup.started is None:
  218              x, y, _, w, qx, qy, qz = data.qpos[:7]
  219              yaw = math.atan2(2 * (w*qz + qx*qy), 1 - 2 * (qy*qy + qz*qz))
  220              dx, dy = self.pickup.ball[:2] - (x, y)
  221              heading = math.remainder(math.atan2(dy, dx) - yaw, math.tau)
  222              if now > self.pickup_align_until:
  223                  self.message = "Pickup stopped before grasping the football."
  224                  self.cancel_object()
  225              elif abs(heading) > 0.10:
  226                  return 0., 0., float(np.clip(1.6 * heading, -0.45, 0.45))
  227              elif self.pickup.begin():
  228                  return STOP_COMMAND
  229              elif math.hypot(dx, dy) > 0.58:
  230                  observation = self.explorer.observe()
  231                  if observation is not None and self.explorer.map is not None:
  232                      position, map_yaw, _ = observation
  233                      floor = WalkingGrid(self.explorer.map, ())
  234                      ahead = position + 0.045 * np.array((math.cos(map_yaw), math.sin(map_yaw)))
  235                      if floor.visible(position, ahead):
  236                          return 0.085, 0., 0.
  237                  self.message = "No mapped clearance to move into Revo2 reach."
  238                  self.cancel_object()
  239              else:
  240                  self.message = "The football is outside the simulated Revo2 reach from this pose."
  241                  self.cancel_object()
  242          return STOP_COMMAND
  243  
  244      def command(self, data, contact):
  245          try:
  246              self.apply(self.receiver.recv(512).decode())
  247          except BlockingIOError:
  248              pass
  249          now = time.monotonic()
  250          if not contact:
  251              self.resolve_object(now)
  252          command = STOP_COMMAND if self.paused or contact else self.explorer.command(data)
  253          if not contact and self.pickup_align_until is not None:
  254              command = self.pickup_command(data, now)
  255          self.update_status(contact)
  256          return command
  257  
  258      def manual_status(self):
  259          try:
  260              self.receiver.recv(512)
  261          except BlockingIOError:
  262              pass
  263          self.update_status(False, manual=True)
  264  
  265      def update_status(self, contact, *, manual=False):
  266          now = time.monotonic()
  267          if now >= self.next_update:
  268              self.next_update = now + 1.
  269              grid = self.explorer.map
  270              if grid is not None and grid is not self.last_map:
  271                  self.last_map = grid
  272                  cells = np.asarray(grid.data)
  273                  with self.observations.open("a", encoding="utf-8") as log:
  274                      log.write(json.dumps({
  275                          "sim_seconds": grid.header.stamp.sec + grid.header.stamp.nanosec / 1e9,
  276                          "observed_m2": round(float(np.count_nonzero(cells >= 0) * grid.info.resolution ** 2), 2),
  277                          "occupied_cells": int(np.count_nonzero(cells >= 50)),
  278                          "task": self.task,
  279                      }) + "\n")
  280              temp = self.directory / "tasks.tmp"
  281              temp.write_text(json.dumps({
  282                  "task": self.task,
  283                  "message": "Manual drive enabled." if manual else self.message or ("Standing after contact." if contact else
  284                                             "Standing." if self.paused else self.explorer.last_state or "Waiting for map."),
  285                  "database": str(self.database), "observations": str(self.observations),
  286                  "landmarks": str(self.landmarks),
  287                  "accepting_tasks": self.explorer.goals_enabled and not manual,
  288              }))
  289              temp.replace(self.directory / "tasks.json")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Accept dashboard tasks for the virtual T2 and log observed map coverage.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from contextlib import contextmanager | Python import | from contextlib import contextmanager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import socket | Python import | import socket | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import yaml | Python import | import yaml | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from run_t2_gazebo_preview import SLAM | Python import | from run_t2_gazebo_preview import SLAM | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from run_t2_walk import STOP_COMMAND | Python import | from run_t2_walk import STOP_COMMAND | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from t2_frontier_explorer import CARRY_CLEARANCE, WalkingGrid | Python import | from t2_frontier_explorer import CARRY_CLEARANCE, WalkingGrid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from scipy.spatial.transform import Rotation | Python import | from scipy.spatial.transform import Rotation | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from tf2_ros import TransformException | Python import | from tf2_ros import TransformException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | @contextmanager | Statement / continuation | Contributes @contextmanager to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | def dashboard_tasks(directory, explorer, database, *, pickup=None): | Function definition | Binds dashboard_tasks with arguments directory, explorer, database, *, pickup=None . | Defines the callable during module or class initialization; body runs on invocation. | dashboard_tasks |
| 23 | directory.mkdir(parents=True, exist_ok=True, mode=0o700) | Function or method call | Applies directory.mkdir to the configured arguments. | Runs when dashboard_tasks reaches the expression. | directory.mkdir |
| 24 | path = directory / "tasks.sock" | Assignment / annotation | Updates path from directory / 'tasks.sock'. | Evaluated in dashboard_tasks; state changes may affect later calls. | path |
| 25 | with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 26 | receiver.bind(str(path)) | Function or method call | Applies receiver.bind to str(path). | Runs when dashboard_tasks reaches the expression. | receiver.bind |
| 27 | receiver.setblocking(False) | Function or method call | Applies receiver.setblocking to False. | Runs when dashboard_tasks reaches the expression. | receiver.setblocking |
| 28 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in dashboard_tasks; effects depend on adjacent lines. | Enclosing construct |
| 29 | yield SimulationTasks(receiver, explorer, database, directory, pickup=pickup) | Function or method call | Applies SimulationTasks to receiver, explorer, database, directory. | Runs when dashboard_tasks reaches the expression. | SimulationTasks |
| 30 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in dashboard_tasks; effects depend on adjacent lines. | Enclosing construct |
| 31 | path.unlink(missing_ok=True) | Function or method call | Applies path.unlink to the configured arguments. | Runs when dashboard_tasks reaches the expression. | path.unlink |
| 32 | (directory / "tasks.json").unlink(missing_ok=True) | Function or method call | Applies (directory / 'tasks.json').unlink to the configured arguments. | Runs when dashboard_tasks reaches the expression. | (directory / 'tasks.json').unlink |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | class SimulationTasks: | Class definition | Binds SimulationTasks with bases object. | Class body is evaluated when the definition is reached. | SimulationTasks |
| 36 | def __init__(self, receiver, explorer, database, directory, *, pickup=None): | Function definition | Binds __init__ with arguments self, receiver, explorer, database, directory, *, pickup=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 37 | self.receiver = receiver | Assignment / annotation | Updates self.receiver from receiver. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.receiver |
| 38 | self.pickup = pickup | Assignment / annotation | Updates self.pickup from pickup. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.pickup |
| 39 | self.returning_with_ball = False | Assignment / annotation | Updates self.returning_with_ball from False. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.returning_with_ball |
| 40 | self.pickup_align_until = None | Assignment / annotation | Updates self.pickup_align_until from None. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.pickup_align_until |
| 41 | self.retreat_origin = None | Assignment / annotation | Updates self.retreat_origin from None. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.retreat_origin |
| 42 | self.retreat_until = None | Assignment / annotation | Updates self.retreat_until from None. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.retreat_until |
| 43 | self.explorer = explorer | Assignment / annotation | Updates self.explorer from explorer. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.explorer |
| 44 | self.database = database | Assignment / annotation | Updates self.database from database. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.database |
| 45 | self.directory = directory | Assignment / annotation | Updates self.directory from directory. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.directory |
| 46 | params = yaml.safe_load((SLAM / "config/gazebo_corridor_survey.yaml").read_text()) | API call | Invokes yaml.safe_load with the resolved arguments. | (SLAM / 'config/gazebo_corridor_survey.yaml').read_text(). Runs in SimulationTasks.__init__. | yaml.safe_load |
| 47 | params = params["gazebo_corridor_mission"]["ros__parameters"] | Assignment / annotation | Updates params from params['gazebo_corridor_mission']['ros__parameters']. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | params |
| 48 | points = np.asarray(params["survey_waypoints"]).reshape(-1, 2) | Assignment / annotation | Updates points from np.asarray(params['survey_waypoints']).reshape(-1, 2). | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | points |
| 49 | self.locations = {"start": (0., 0.), **{ | Assignment / annotation | Updates self.locations from {'start': (0.0, 0.0), **{name.replace('_', ' '): points[index] for name, index in zip(params['inspection_names'], params['inspection_indices'], strict=True)}}. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.locations |
| 50 | name.replace("_", " "): points[index] | Function or method call | Applies name.replace to '_', ' '. | Runs when SimulationTasks.__init__ reaches the expression. | name.replace |
| 51 | for name, index in zip(params["inspection_names"], params["inspection_indices"], strict=True) | Function or method call | Applies zip to params['inspection_names'], params['inspection_indices']. | Runs when SimulationTasks.__init__ reaches the expression. | zip |
| 52 | }} | Statement / continuation | Contributes }} to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.__init__; effects depend on adjacent lines. | Enclosing construct |
| 53 | self.locations["hardware desk"] = self.locations["hardware"] | Assignment / annotation | Updates self.locations['hardware desk'] from self.locations['hardware']. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.locations['hardware desk'] |
| 54 | self.paused = False | Assignment / annotation | Updates self.paused from False. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.paused |
| 55 | self.task = "Explore" | Assignment / annotation | Updates self.task from 'Explore'. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.task |
| 56 | self.message = None | Assignment / annotation | Updates self.message from None. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.message |
| 57 | self.next_update = 0. | Assignment / annotation | Updates self.next_update from 0.0. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.next_update |
| 58 | self.last_map = None | Assignment / annotation | Updates self.last_map from None. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.last_map |
| 59 | self.observations = database.with_suffix(".observations.jsonl") | Assignment / annotation | Updates self.observations from database.with_suffix('.observations.jsonl'). | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.observations |
| 60 | self.landmarks = database.with_suffix(".landmarks.json") | Assignment / annotation | Updates self.landmarks from database.with_suffix('.landmarks.json'). | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.landmarks |
| 61 | self.object_request = None | Assignment / annotation | Updates self.object_request from None. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.object_request |
| 62 | self.fetch_requested = False | Assignment / annotation | Updates self.fetch_requested from False. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.fetch_requested |
| 63 | self.object_goal = None | Assignment / annotation | Updates self.object_goal from None. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.object_goal |
| 64 | self.next_lookup = 0. | Assignment / annotation | Updates self.next_lookup from 0.0. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.next_lookup |
| 65 | self.explorer.on_manual_goal = self.manual_goal | Assignment / annotation | Updates self.explorer.on_manual_goal from self.manual_goal. | Evaluated in SimulationTasks.__init__; state changes may affect later calls. | self.explorer.on_manual_goal |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def cancel_object(self): | Function definition | Binds cancel_object with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | cancel_object |
| 68 | if self.pickup is not None: | Conditional | Checks self.pickup is not None. | Only the matching branch executes in SimulationTasks.cancel_object. | Branch body |
| 69 | self.pickup.cancel() | Function or method call | Applies self.pickup.cancel to the configured arguments. | Runs when SimulationTasks.cancel_object reaches the expression. | self.pickup.cancel |
| 70 | self.returning_with_ball = False | Assignment / annotation | Updates self.returning_with_ball from False. | Evaluated in SimulationTasks.cancel_object; state changes may affect later calls. | self.returning_with_ball |
| 71 | self.pickup_align_until = None | Assignment / annotation | Updates self.pickup_align_until from None. | Evaluated in SimulationTasks.cancel_object; state changes may affect later calls. | self.pickup_align_until |
| 72 | self.retreat_origin = None | Assignment / annotation | Updates self.retreat_origin from None. | Evaluated in SimulationTasks.cancel_object; state changes may affect later calls. | self.retreat_origin |
| 73 | self.retreat_until = None | Assignment / annotation | Updates self.retreat_until from None. | Evaluated in SimulationTasks.cancel_object; state changes may affect later calls. | self.retreat_until |
| 74 | self.object_request = None | Assignment / annotation | Updates self.object_request from None. | Evaluated in SimulationTasks.cancel_object; state changes may affect later calls. | self.object_request |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | def manual_goal(self): | Function definition | Binds manual_goal with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | manual_goal |
| 77 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.manual_goal reaches the expression. | self.cancel_object |
| 78 | self.paused = False | Assignment / annotation | Updates self.paused from False. | Evaluated in SimulationTasks.manual_goal; state changes may affect later calls. | self.paused |
| 79 | self.task = "Floor click" | Assignment / annotation | Updates self.task from 'Floor click'. | Evaluated in SimulationTasks.manual_goal; state changes may affect later calls. | self.task |
| 80 | self.message = None | Assignment / annotation | Updates self.message from None. | Evaluated in SimulationTasks.manual_goal; state changes may affect later calls. | self.message |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | def survey_status(self, completed, total): | Function definition | Binds survey_status with arguments self, completed, total . | Defines the callable during module or class initialization; body runs on invocation. | survey_status |
| 83 | # Commands submitted during survey never become pending work. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.survey_status; effects depend on adjacent lines. | Enclosing construct |
| 85 | self.receiver.recv(512) | Function or method call | Applies self.receiver.recv to 512. | Runs when SimulationTasks.survey_status reaches the expression. | self.receiver.recv |
| 86 | except BlockingIOError: | Statement / continuation | Contributes except BlockingIOError: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.survey_status; effects depend on adjacent lines. | Enclosing construct |
| 87 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | self.task = "Survey and recognition" | Assignment / annotation | Updates self.task from 'Survey and recognition'. | Evaluated in SimulationTasks.survey_status; state changes may affect later calls. | self.task |
| 89 | self.message = f"Waypoint {completed}/{total}. Commands open after the T2 returns." | Assignment / annotation | Updates self.message from f'Waypoint {completed}/{total}. Commands open after the T2 returns.'. | Evaluated in SimulationTasks.survey_status; state changes may affect later calls. | self.message |
| 90 | self.update_status(False) | Function or method call | Applies self.update_status to False. | Runs when SimulationTasks.survey_status reaches the expression. | self.update_status |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def apply(self, text): | Function definition | Binds apply with arguments self, text . | Defines the callable during module or class initialization; body runs on invocation. | apply |
| 93 | task = " ".join(text.lower().strip().rstrip(".").split()) | Assignment / annotation | Updates task from ' '.join(text.lower().strip().rstrip('.').split()). | Evaluated in SimulationTasks.apply; state changes may affect later calls. | task |
| 94 | location = task.removeprefix("go to ") | Assignment / annotation | Updates location from task.removeprefix('go to '). | Evaluated in SimulationTasks.apply; state changes may affect later calls. | location |
| 95 | match = re.fullmatch( | Assignment / annotation | Updates match from re.fullmatch('(?:find\|go to) (?:the )?(football\|soccer ball\|basketball\|volleyball)(?: and (?:then )?(fetch it))?', task). | Evaluated in SimulationTasks.apply; state changes may affect later calls. | match |
| 96 | r"(?:find\|go to) (?:the )?(football\|soccer ball\|basketball\|volleyball)(?: and (?:then )?(fetch it))?", | Statement / continuation | Contributes r"(?:find\|go to) (?:the )?(football\|soccer ball\|basketball\|volleyball)(?: and (?:then )?(fetch it))?", to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.apply; effects depend on adjacent lines. | Enclosing construct |
| 97 | task, | Statement / continuation | Contributes task, to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.apply; effects depend on adjacent lines. | Enclosing construct |
| 98 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | portrait = bool(re.fullmatch(r"find (?:the )?first person in (?:the )?demo(?: video)?", task)) | Assignment / annotation | Updates portrait from bool(re.fullmatch('find (?:the )?first person in (?:the )?demo(?: video)?', task)). | Evaluated in SimulationTasks.apply; state changes may affect later calls. | portrait |
| 100 | if match or portrait: | Conditional | Checks match or portrait. | Only the matching branch executes in SimulationTasks.apply. | Branch body |
| 101 | if match and match[2] and (match[1] not in ("football", "soccer ball") or self.pickup is None): | Conditional | Checks match and match[2] and (match[1] not in ('football', 'soccer ball') or self.pickup is None). | Only the matching branch executes in SimulationTasks.apply. | Branch body |
| 102 | self.message = "Football pickup is available in the survey-first dashboard simulation." | Assignment / annotation | Updates self.message from 'Football pickup is available in the survey-first dashboard simulation.'. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.message |
| 103 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 104 | if match and match[2] and self.pickup.held: | Conditional | Checks match and match[2] and self.pickup.held. | Only the matching branch executes in SimulationTasks.apply. | Branch body |
| 105 | self.message = "The T2 is already holding the football." | Assignment / annotation | Updates self.message from 'The T2 is already holding the football.'. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.message |
| 106 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 107 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.apply reaches the expression. | self.cancel_object |
| 108 | self.object_request = ("person-1" if portrait else | Assignment / annotation | Updates self.object_request from 'person-1' if portrait else 'football' if match[1] == 'soccer ball' else match[1]. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.object_request |
| 109 | "football" if match[1] == "soccer ball" else match[1]) | Statement / continuation | Contributes "football" if match[1] == "soccer ball" else match[1]) to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.apply; effects depend on adjacent lines. | Enclosing construct |
| 110 | self.fetch_requested = bool(match and match[2]) | Assignment / annotation | Updates self.fetch_requested from bool(match and match[2]). | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.fetch_requested |
| 111 | self.object_goal = None | Assignment / annotation | Updates self.object_goal from None. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.object_goal |
| 112 | self.next_lookup = 0. | Assignment / annotation | Updates self.next_lookup from 0.0. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.next_lookup |
| 113 | self.explorer.requested = None | Assignment / annotation | Updates self.explorer.requested from None. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.explorer.requested |
| 114 | self.explorer.clear_path() | Function or method call | Applies self.explorer.clear_path to the configured arguments. | Runs when SimulationTasks.apply reaches the expression. | self.explorer.clear_path |
| 115 | self.paused = True | Assignment / annotation | Updates self.paused from True. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.paused |
| 116 | elif task in ("stop", "explore", "resume exploration"): | Conditional | Checks task in ('stop', 'explore', 'resume exploration'). | Only the matching branch executes in SimulationTasks.apply. | Branch body |
| 117 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.apply reaches the expression. | self.cancel_object |
| 118 | self.explorer.clear_path() | Function or method call | Applies self.explorer.clear_path to the configured arguments. | Runs when SimulationTasks.apply reaches the expression. | self.explorer.clear_path |
| 119 | self.explorer.requested = None | Assignment / annotation | Updates self.explorer.requested from None. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.explorer.requested |
| 120 | self.explorer.goal_stalled = False | Assignment / annotation | Updates self.explorer.goal_stalled from False. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.explorer.goal_stalled |
| 121 | self.explorer.scan_remaining = np.pi * 2 | Assignment / annotation | Updates self.explorer.scan_remaining from np.pi * 2. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.explorer.scan_remaining |
| 122 | self.explorer.scan_yaw = None | Assignment / annotation | Updates self.explorer.scan_yaw from None. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.explorer.scan_yaw |
| 123 | self.paused = task == "stop" | Assignment / annotation | Updates self.paused from task == 'stop'. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.paused |
| 124 | elif task == "return to start" or task.startswith("go to ") and location in self.locations: | Conditional | Checks task == 'return to start' or (task.startswith('go to ') and location in self.locations). | Only the matching branch executes in SimulationTasks.apply. | Branch body |
| 125 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.apply reaches the expression. | self.cancel_object |
| 126 | x, y = self.locations["start" if task == "return to start" else location] | Assignment / annotation | Updates (x, y) from self.locations['start' if task == 'return to start' else location]. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | (x, y) |
| 127 | self.explorer.request_goal("map", x, y, manual=False) | Function or method call | Applies self.explorer.request_goal to 'map', x, y. | Runs when SimulationTasks.apply reaches the expression. | self.explorer.request_goal |
| 128 | self.paused = False | Assignment / annotation | Updates self.paused from False. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.paused |
| 129 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.apply; effects depend on adjacent lines. | Enclosing construct |
| 130 | self.message = "Try Find the first person in the demo, Find the football and then fetch it, or Stop." | Assignment / annotation | Updates self.message from 'Try Find the first person in the demo, Find the football and then fetch it, or Stop.'. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.message |
| 131 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 132 | self.task = text | Assignment / annotation | Updates self.task from text. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.task |
| 133 | self.message = None | Assignment / annotation | Updates self.message from None. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.message |
| 134 | self.explorer.last_state = None | Assignment / annotation | Updates self.explorer.last_state from None. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.explorer.last_state |
| 135 | self.explorer.plan_at = 0. | Assignment / annotation | Updates self.explorer.plan_at from 0.0. | Evaluated in SimulationTasks.apply; state changes may affect later calls. | self.explorer.plan_at |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def resolve_object(self, now): | Function definition | Binds resolve_object with arguments self, now . | Defines the callable during module or class initialization; body runs on invocation. | resolve_object |
| 138 | if self.object_request is None: | Conditional | Checks self.object_request is None. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 139 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 140 | if self.object_goal is not None: | Conditional | Checks self.object_goal is not None. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 141 | if self.explorer.last_state == "Walking goal reached. Standing.": | Conditional | Checks self.explorer.last_state == 'Walking goal reached. Standing.'. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 142 | self.paused = True | Assignment / annotation | Updates self.paused from True. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.paused |
| 143 | if self.returning_with_ball: | Conditional | Checks self.returning_with_ball. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 144 | self.message = "Returned to the start holding the football." | Assignment / annotation | Updates self.message from 'Returned to the start holding the football.'. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.message |
| 145 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.resolve_object reaches the expression. | self.cancel_object |
| 146 | elif self.fetch_requested: | Conditional | Checks self.fetch_requested. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 147 | self.message = "At the football. Reaching with the Revo2 hands." | Assignment / annotation | Updates self.message from 'At the football. Reaching with the Revo2 hands.'. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.message |
| 148 | if self.pickup_align_until is None: | Conditional | Checks self.pickup_align_until is None. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 149 | self.pickup_align_until = now + 15. | Assignment / annotation | Updates self.pickup_align_until from now + 15.0. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.pickup_align_until |
| 150 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.resolve_object; effects depend on adjacent lines. | Enclosing construct |
| 151 | self.message = ("Reached the portrait of the first demo person." if self.object_request == "person-1" | Assignment / annotation | Updates self.message from 'Reached the portrait of the first demo person.' if self.object_request == 'person-1' else f'Reached the {self.object_request} approach point.'. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.message |
| 152 | else f"Reached the {self.object_request} approach point.") | Statement / continuation | Contributes else f"Reached the {self.object_request} approach point.") to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.resolve_object; effects depend on adjacent lines. | Enclosing construct |
| 153 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.resolve_object reaches the expression. | self.cancel_object |
| 154 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 155 | if now &lt; self.next_lookup: | Conditional | Checks now &lt; self.next_lookup. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 156 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 157 | self.next_lookup = now + 1. | Assignment / annotation | Updates self.next_lookup from now + 1.0. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.next_lookup |
| 158 | if not self.landmarks.is_file(): | Conditional | Checks not self.landmarks.is_file(). | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 159 | self.message = "Start the simulator with --landmarks to locate objects." | Assignment / annotation | Updates self.message from 'Start the simulator with --landmarks to locate objects.'. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.message |
| 160 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 161 | items = json.loads(self.landmarks.read_text())["landmarks"] | API call | Invokes self.landmarks.read_text with the resolved arguments. | self.landmarks.read_text. Runs in SimulationTasks.resolve_object. | self.landmarks.read_text |
| 162 | locations = [np.asarray(item["xyz_m"][:2]) for item in items | Assignment / annotation | Updates locations from [np.asarray(item['xyz_m'][:2]) for item in items if item['label'] == self.object_request]. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | locations |
| 163 | if item["label"] == self.object_request] | Statement / continuation | Contributes if item["label"] == self.object_request] to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.resolve_object; effects depend on adjacent lines. | Enclosing construct |
| 164 | if not locations: | Conditional | Checks not locations. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 165 | self.message = f"The {self.object_request} has not been mapped. Explore or survey the corridor first." | Assignment / annotation | Updates self.message from f'The {self.object_request} has not been mapped. Explore or survey the corridor first.'. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.message |
| 166 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 167 | observation = self.explorer.observe() | Assignment / annotation | Updates observation from self.explorer.observe(). | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | observation |
| 168 | if observation is None or self.explorer.map is None: | Conditional | Checks observation is None or self.explorer.map is None. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 169 | self.message = "Waiting for a fresh map and robot pose." | Assignment / annotation | Updates self.message from 'Waiting for a fresh map and robot pose.'. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.message |
| 170 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 171 | position = observation[0] | Assignment / annotation | Updates position from observation[0]. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | position |
| 172 | grid = WalkingGrid(self.explorer.map, ()) | Assignment / annotation | Updates grid from WalkingGrid(self.explorer.map, ()). | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | grid |
| 173 | if self.fetch_requested: | Conditional | Checks self.fetch_requested. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 174 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.resolve_object; effects depend on adjacent lines. | Enclosing construct |
| 175 | pose = self.explorer.tf.lookup_transform("map", "t2_gazebo_odom", Time()).transform | Assignment / annotation | Updates pose from self.explorer.tf.lookup_transform('map', 't2_gazebo_odom', Time()).transform. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | pose |
| 176 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.resolve_object; effects depend on adjacent lines. | Enclosing construct |
| 177 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 178 | q, t = pose.rotation, pose.translation | Assignment / annotation | Updates (q, t) from (pose.rotation, pose.translation). | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | (q, t) |
| 179 | ball = Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(self.pickup.ball) + (t.x, t.y, t.z) | Assignment / annotation | Updates ball from Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(self.pickup.ball) + (t.x, t.y, t.z). | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | ball |
| 180 | locations = [point for point in locations if np.linalg.norm(point - ball[:2]) &lt; 0.55] | Assignment / annotation | Updates locations from [point for point in locations if np.linalg.norm(point - ball[:2]) &lt; 0.55]. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | locations |
| 181 | for landmark in sorted(locations, key=lambda point: np.linalg.norm(point - position)): | Iteration | Binds landmark for members of sorted(locations, key=lambda point: np.linalg.norm(point - position)). | Repeats the enclosed operations in SimulationTasks.resolve_object. | Loop body |
| 182 | goal = (grid.approach_goal(position, landmark, min_range=0.57, max_range=0.73) | Assignment / annotation | Updates goal from grid.approach_goal(position, landmark, min_range=0.57, max_range=0.73) if self.fetch_requested else grid.approach_goal(position, landmark). | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | goal |
| 183 | if self.fetch_requested else grid.approach_goal(position, landmark)) | Function or method call | Applies grid.approach_goal to position, landmark. | Runs when SimulationTasks.resolve_object reaches the expression. | grid.approach_goal |
| 184 | if goal is not None: | Conditional | Checks goal is not None. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 185 | if self.fetch_requested: | Conditional | Checks self.fetch_requested. | Only the matching branch executes in SimulationTasks.resolve_object. | Branch body |
| 186 | self.explorer.request_goal("map", *goal, manual=False, tolerance=0.055) | Function or method call | Applies self.explorer.request_goal to 'map', *goal. | Runs when SimulationTasks.resolve_object reaches the expression. | self.explorer.request_goal |
| 187 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.resolve_object; effects depend on adjacent lines. | Enclosing construct |
| 188 | self.explorer.request_goal("map", *goal, manual=False) | Function or method call | Applies self.explorer.request_goal to 'map', *goal. | Runs when SimulationTasks.resolve_object reaches the expression. | self.explorer.request_goal |
| 189 | self.object_goal = goal | Assignment / annotation | Updates self.object_goal from goal. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.object_goal |
| 190 | self.paused = False | Assignment / annotation | Updates self.paused from False. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.paused |
| 191 | self.message = None | Assignment / annotation | Updates self.message from None. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.message |
| 192 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 193 | self.message = f"No observed walkable approach to the {self.object_request}." | Assignment / annotation | Updates self.message from f'No observed walkable approach to the {self.object_request}.'. | Evaluated in SimulationTasks.resolve_object; state changes may affect later calls. | self.message |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | def pickup_command(self, data, now): | Function definition | Binds pickup_command with arguments self, data, now . | Defines the callable during module or class initialization; body runs on invocation. | pickup_command |
| 196 | if self.pickup.lifted: | Conditional | Checks self.pickup.lifted. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 197 | position = np.asarray(data.qpos[:2]) | Assignment / annotation | Updates position from np.asarray(data.qpos[:2]). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | position |
| 198 | if self.retreat_origin is None: | Conditional | Checks self.retreat_origin is None. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 199 | self.retreat_origin = position.copy() | Assignment / annotation | Updates self.retreat_origin from position.copy(). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.retreat_origin |
| 200 | self.retreat_until = data.time + 6.0 | Assignment / annotation | Updates self.retreat_until from data.time + 6.0. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.retreat_until |
| 201 | self.explorer.blockers.clear() | Function or method call | Applies self.explorer.blockers.clear to the configured arguments. | Runs when SimulationTasks.pickup_command reaches the expression. | self.explorer.blockers.clear |
| 202 | if data.time &lt; self.retreat_until and np.linalg.norm(position - self.retreat_origin) &lt; 0.32: | Conditional | Checks data.time &lt; self.retreat_until and np.linalg.norm(position - self.retreat_origin) &lt; 0.32. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 203 | observation = self.explorer.observe() | Assignment / annotation | Updates observation from self.explorer.observe(). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | observation |
| 204 | if observation is None: | Conditional | Checks observation is None. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 205 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 206 | map_position, yaw, _ = observation | Assignment / annotation | Updates (map_position, yaw, _) from observation. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | (map_position, yaw, _) |
| 207 | back = map_position - 0.07 * np.array((math.cos(yaw), math.sin(yaw))) | Assignment / annotation | Updates back from map_position - 0.07 * np.array((math.cos(yaw), math.sin(yaw))). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | back |
| 208 | if WalkingGrid(self.explorer.map, (), clearance=CARRY_CLEARANCE).visible(map_position, back): | Conditional | Checks WalkingGrid(self.explorer.map, (), clearance=CARRY_CLEARANCE).visible(map_position, back). | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 209 | return -0.13, 0., 0. | Return | Exits with (-0.13, 0.0, 0.0). | Control and any result return to the caller. | Caller |
| 210 | self.pickup_align_until = None | Assignment / annotation | Updates self.pickup_align_until from None. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.pickup_align_until |
| 211 | self.returning_with_ball = True | Assignment / annotation | Updates self.returning_with_ball from True. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.returning_with_ball |
| 212 | self.message = "Football lifted. Returning to the start." | Assignment / annotation | Updates self.message from 'Football lifted. Returning to the start.'. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.message |
| 213 | self.paused = False | Assignment / annotation | Updates self.paused from False. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.paused |
| 214 | self.explorer.request_goal("map", *self.locations["start"], manual=False) | Function or method call | Applies self.explorer.request_goal to 'map', *self.locations['start']. | Runs when SimulationTasks.pickup_command reaches the expression. | self.explorer.request_goal |
| 215 | self.explorer.last_state = None | Assignment / annotation | Updates self.explorer.last_state from None. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.explorer.last_state |
| 216 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 217 | if self.pickup.started is None: | Conditional | Checks self.pickup.started is None. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 218 | x, y, _, w, qx, qy, qz = data.qpos[:7] | Assignment / annotation | Updates (x, y, _, w, qx, qy, qz) from data.qpos[:7]. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | (x, y, _, w, qx, qy, qz) |
| 219 | yaw = math.atan2(2 * (w*qz + qx*qy), 1 - 2 * (qy*qy + qz*qz)) | Assignment / annotation | Updates yaw from math.atan2(2 * (w * qz + qx * qy), 1 - 2 * (qy * qy + qz * qz)). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | yaw |
| 220 | dx, dy = self.pickup.ball[:2] - (x, y) | Assignment / annotation | Updates (dx, dy) from self.pickup.ball[:2] - (x, y). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | (dx, dy) |
| 221 | heading = math.remainder(math.atan2(dy, dx) - yaw, math.tau) | Assignment / annotation | Updates heading from math.remainder(math.atan2(dy, dx) - yaw, math.tau). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | heading |
| 222 | if now &gt; self.pickup_align_until: | Conditional | Checks now &gt; self.pickup_align_until. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 223 | self.message = "Pickup stopped before grasping the football." | Assignment / annotation | Updates self.message from 'Pickup stopped before grasping the football.'. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.message |
| 224 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.pickup_command reaches the expression. | self.cancel_object |
| 225 | elif abs(heading) &gt; 0.10: | Conditional | Checks abs(heading) &gt; 0.1. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 226 | return 0., 0., float(np.clip(1.6 * heading, -0.45, 0.45)) | Return | Exits with (0.0, 0.0, float(np.clip(1.6 * heading, -0.45, 0.45))). | Control and any result return to the caller. | Caller |
| 227 | elif self.pickup.begin(): | Conditional | Checks self.pickup.begin(). | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 228 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 229 | elif math.hypot(dx, dy) &gt; 0.58: | Conditional | Checks math.hypot(dx, dy) &gt; 0.58. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 230 | observation = self.explorer.observe() | Assignment / annotation | Updates observation from self.explorer.observe(). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | observation |
| 231 | if observation is not None and self.explorer.map is not None: | Conditional | Checks observation is not None and self.explorer.map is not None. | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 232 | position, map_yaw, _ = observation | Assignment / annotation | Updates (position, map_yaw, _) from observation. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | (position, map_yaw, _) |
| 233 | floor = WalkingGrid(self.explorer.map, ()) | Assignment / annotation | Updates floor from WalkingGrid(self.explorer.map, ()). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | floor |
| 234 | ahead = position + 0.045 * np.array((math.cos(map_yaw), math.sin(map_yaw))) | Assignment / annotation | Updates ahead from position + 0.045 * np.array((math.cos(map_yaw), math.sin(map_yaw))). | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | ahead |
| 235 | if floor.visible(position, ahead): | Conditional | Checks floor.visible(position, ahead). | Only the matching branch executes in SimulationTasks.pickup_command. | Branch body |
| 236 | return 0.085, 0., 0. | Return | Exits with (0.085, 0.0, 0.0). | Control and any result return to the caller. | Caller |
| 237 | self.message = "No mapped clearance to move into Revo2 reach." | Assignment / annotation | Updates self.message from 'No mapped clearance to move into Revo2 reach.'. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.message |
| 238 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.pickup_command reaches the expression. | self.cancel_object |
| 239 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.pickup_command; effects depend on adjacent lines. | Enclosing construct |
| 240 | self.message = "The football is outside the simulated Revo2 reach from this pose." | Assignment / annotation | Updates self.message from 'The football is outside the simulated Revo2 reach from this pose.'. | Evaluated in SimulationTasks.pickup_command; state changes may affect later calls. | self.message |
| 241 | self.cancel_object() | Function or method call | Applies self.cancel_object to the configured arguments. | Runs when SimulationTasks.pickup_command reaches the expression. | self.cancel_object |
| 242 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | def command(self, data, contact): | Function definition | Binds command with arguments self, data, contact . | Defines the callable during module or class initialization; body runs on invocation. | command |
| 245 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.command; effects depend on adjacent lines. | Enclosing construct |
| 246 | self.apply(self.receiver.recv(512).decode()) | Function or method call | Applies self.apply to self.receiver.recv(512).decode(). | Runs when SimulationTasks.command reaches the expression. | self.apply |
| 247 | except BlockingIOError: | Statement / continuation | Contributes except BlockingIOError: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.command; effects depend on adjacent lines. | Enclosing construct |
| 248 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in SimulationTasks.command; state changes may affect later calls. | now |
| 250 | if not contact: | Conditional | Checks not contact. | Only the matching branch executes in SimulationTasks.command. | Branch body |
| 251 | self.resolve_object(now) | Function or method call | Applies self.resolve_object to now. | Runs when SimulationTasks.command reaches the expression. | self.resolve_object |
| 252 | command = STOP_COMMAND if self.paused or contact else self.explorer.command(data) | Assignment / annotation | Updates command from STOP_COMMAND if self.paused or contact else self.explorer.command(data). | Evaluated in SimulationTasks.command; state changes may affect later calls. | command |
| 253 | if not contact and self.pickup_align_until is not None: | Conditional | Checks not contact and self.pickup_align_until is not None. | Only the matching branch executes in SimulationTasks.command. | Branch body |
| 254 | command = self.pickup_command(data, now) | Assignment / annotation | Updates command from self.pickup_command(data, now). | Evaluated in SimulationTasks.command; state changes may affect later calls. | command |
| 255 | self.update_status(contact) | Function or method call | Applies self.update_status to contact. | Runs when SimulationTasks.command reaches the expression. | self.update_status |
| 256 | return command | Return | Exits with command. | Control and any result return to the caller. | Caller |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | def manual_status(self): | Function definition | Binds manual_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | manual_status |
| 259 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.manual_status; effects depend on adjacent lines. | Enclosing construct |
| 260 | self.receiver.recv(512) | Function or method call | Applies self.receiver.recv to 512. | Runs when SimulationTasks.manual_status reaches the expression. | self.receiver.recv |
| 261 | except BlockingIOError: | Statement / continuation | Contributes except BlockingIOError: to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.manual_status; effects depend on adjacent lines. | Enclosing construct |
| 262 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | self.update_status(False, manual=True) | Function or method call | Applies self.update_status to False. | Runs when SimulationTasks.manual_status reaches the expression. | self.update_status |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | def update_status(self, contact, *, manual=False): | Function definition | Binds update_status with arguments self, contact, *, manual=False . | Defines the callable during module or class initialization; body runs on invocation. | update_status |
| 266 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in SimulationTasks.update_status; state changes may affect later calls. | now |
| 267 | if now &gt;= self.next_update: | Conditional | Checks now &gt;= self.next_update. | Only the matching branch executes in SimulationTasks.update_status. | Branch body |
| 268 | self.next_update = now + 1. | Assignment / annotation | Updates self.next_update from now + 1.0. | Evaluated in SimulationTasks.update_status; state changes may affect later calls. | self.next_update |
| 269 | grid = self.explorer.map | Assignment / annotation | Updates grid from self.explorer.map. | Evaluated in SimulationTasks.update_status; state changes may affect later calls. | grid |
| 270 | if grid is not None and grid is not self.last_map: | Conditional | Checks grid is not None and grid is not self.last_map. | Only the matching branch executes in SimulationTasks.update_status. | Branch body |
| 271 | self.last_map = grid | Assignment / annotation | Updates self.last_map from grid. | Evaluated in SimulationTasks.update_status; state changes may affect later calls. | self.last_map |
| 272 | cells = np.asarray(grid.data) | Assignment / annotation | Updates cells from np.asarray(grid.data). | Evaluated in SimulationTasks.update_status; state changes may affect later calls. | cells |
| 273 | with self.observations.open("a", encoding="utf-8") as log: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 274 | log.write(json.dumps({ | Function or method call | Applies log.write to json.dumps({'sim_seconds': grid.header.stamp.sec + grid.header.stamp.nanosec / 1000000000.0, 'observed_m2': round(float(np.count_nonzero(cells &gt;…. | Runs when SimulationTasks.update_status reaches the expression. | log.write |
| 275 | "sim_seconds": grid.header.stamp.sec + grid.header.stamp.nanosec / 1e9, | Statement / continuation | Contributes "sim_seconds": grid.header.stamp.sec + grid.header.stamp.nanosec / 1e9, to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.update_status; effects depend on adjacent lines. | Enclosing construct |
| 276 | "observed_m2": round(float(np.count_nonzero(cells &gt;= 0) * grid.info.resolution ** 2), 2), | Function or method call | Applies round to float(np.count_nonzero(cells &gt;= 0) * grid.info.resolution ** 2), 2. | Runs when SimulationTasks.update_status reaches the expression. | round |
| 277 | "occupied_cells": int(np.count_nonzero(cells &gt;= 50)), | Function or method call | Applies int to np.count_nonzero(cells &gt;= 50). | Runs when SimulationTasks.update_status reaches the expression. | int |
| 278 | "task": self.task, | Statement / continuation | Contributes "task": self.task, to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.update_status; effects depend on adjacent lines. | Enclosing construct |
| 279 | }) + "\\n") | Statement / continuation | Contributes }) + "\\n") to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.update_status; effects depend on adjacent lines. | Enclosing construct |
| 280 | temp = self.directory / "tasks.tmp" | Assignment / annotation | Updates temp from self.directory / 'tasks.tmp'. | Evaluated in SimulationTasks.update_status; state changes may affect later calls. | temp |
| 281 | temp.write_text(json.dumps({ | Function or method call | Applies temp.write_text to json.dumps({'task': self.task, 'message': 'Manual drive enabled.' if manual else self.message or ('Standing after contact.' if contact else 'Sta…. | Runs when SimulationTasks.update_status reaches the expression. | temp.write_text |
| 282 | "task": self.task, | Statement / continuation | Contributes "task": self.task, to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.update_status; effects depend on adjacent lines. | Enclosing construct |
| 283 | "message": "Manual drive enabled." if manual else self.message or ("Standing after contact." if contact else | Statement / continuation | Contributes "message": "Manual drive enabled." if manual else self.message or ("Standing after contact." if contact else to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.update_status; effects depend on adjacent lines. | Enclosing construct |
| 284 | "Standing." if self.paused else self.explorer.last_state or "Waiting for map."), | Statement / continuation | Contributes "Standing." if self.paused else self.explorer.last_state or "Waiting for map."), to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.update_status; effects depend on adjacent lines. | Enclosing construct |
| 285 | "database": str(self.database), "observations": str(self.observations), | Function or method call | Applies str to self.database. | Runs when SimulationTasks.update_status reaches the expression. | str |
| 286 | "landmarks": str(self.landmarks), | Function or method call | Applies str to self.landmarks. | Runs when SimulationTasks.update_status reaches the expression. | str |
| 287 | "accepting_tasks": self.explorer.goals_enabled and not manual, | Statement / continuation | Contributes "accepting_tasks": self.explorer.goals_enabled and not manual, to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.update_status; effects depend on adjacent lines. | Enclosing construct |
| 288 | })) | Statement / continuation | Contributes })) to the surrounding expression, declaration or configuration. | Interpreted in SimulationTasks.update_status; effects depend on adjacent lines. | Enclosing construct |
| 289 | temp.replace(self.directory / "tasks.json") | Function or method call | Applies temp.replace to self.directory / 'tasks.json'. | Runs when SimulationTasks.update_status reaches the expression. | temp.replace |

<a id="f-989f134a1b9467"></a>

#### 10.1227 Booster_T2/tools/dashboard_walk_control.py

- Package and format — · python · mode depends on caller. 61 lines.
- Role Receive short-lived manual commands for the virtual walking controller..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](part_089.md#f-b5896f9323314c).
- Definitions WalkControl L18, dashboard_walk_control L49, __init__ L19, poll L25, command L42.

**Original source with line numbers**

```python
    1  """Receive short-lived manual commands for the virtual walking controller."""
    2  
    3  from contextlib import contextmanager
    4  import fcntl
    5  import socket
    6  import time
    7  
    8  
    9  COMMANDS = {
   10      "forward": (0.30, 0.0, 0.0),
   11      "backward": (-0.20, 0.0, 0.0),
   12      "left": (0.0, 0.0, 0.40),
   13      "right": (0.0, 0.0, -0.40),
   14      "stop": (0.0, 0.0, 0.0),
   15  }
   16  
   17  
   18  class WalkControl:
   19      def __init__(self, receiver):
   20          self.receiver = receiver
   21          self.automatic = True
   22          self.direction = "stop"
   23          self.expires = 0.0
   24  
   25      def poll(self):
   26          previous = self.automatic
   27          for _ in range(32):
   28              try:
   29                  message = self.receiver.recv(64)
   30              except BlockingIOError:
   31                  break
   32              if message in (b"automatic", b"manual"):
   33                  self.automatic = message == b"automatic"
   34                  self.direction = "stop"
   35              elif not self.automatic:
   36                  direction = message.decode("ascii", errors="ignore")
   37                  if direction in COMMANDS:
   38                      self.direction = direction
   39                      self.expires = time.monotonic() + 0.45
   40          return self.automatic != previous
   41  
   42      def command(self):
   43          if time.monotonic() >= self.expires:
   44              self.direction = "stop"
   45          return COMMANDS[self.direction]
   46  
   47  
   48  @contextmanager
   49  def dashboard_walk_control(directory):
   50      directory.mkdir(mode=0o700, parents=True, exist_ok=True)
   51      path = directory / "control.sock"
   52      with (directory / ".control.lock").open("a") as lock:
   53          fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
   54          path.unlink(missing_ok=True)
   55          with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver:
   56              receiver.bind(str(path))
   57              receiver.setblocking(False)
   58              try:
   59                  yield WalkControl(receiver)
   60              finally:
   61                  path.unlink(missing_ok=True)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Receive short-lived manual commands for the virtual walking controller.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from contextlib import contextmanager | Python import | from contextlib import contextmanager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import fcntl | Python import | import fcntl | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import socket | Python import | import socket | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | COMMANDS = { | Assignment / annotation | Updates COMMANDS from {'forward': (0.3, 0.0, 0.0), 'backward': (-0.2, 0.0, 0.0), 'left': (0.0, 0.0, 0.4), 'right': (0.0, 0.0, -0.4), 'stop': (0.0, 0.0, 0.0)}. | Evaluated in module / file scope; state changes may affect later calls. | COMMANDS |
| 10 | "forward": (0.30, 0.0, 0.0), | Statement / continuation | Contributes "forward": (0.30, 0.0, 0.0), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | "backward": (-0.20, 0.0, 0.0), | Statement / continuation | Contributes "backward": (-0.20, 0.0, 0.0), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | "left": (0.0, 0.0, 0.40), | Statement / continuation | Contributes "left": (0.0, 0.0, 0.40), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | "right": (0.0, 0.0, -0.40), | Statement / continuation | Contributes "right": (0.0, 0.0, -0.40), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | "stop": (0.0, 0.0, 0.0), | Statement / continuation | Contributes "stop": (0.0, 0.0, 0.0), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | class WalkControl: | Class definition | Binds WalkControl with bases object. | Class body is evaluated when the definition is reached. | WalkControl |
| 19 | def __init__(self, receiver): | Function definition | Binds __init__ with arguments self, receiver . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 20 | self.receiver = receiver | Assignment / annotation | Updates self.receiver from receiver. | Evaluated in WalkControl.__init__; state changes may affect later calls. | self.receiver |
| 21 | self.automatic = True | Assignment / annotation | Updates self.automatic from True. | Evaluated in WalkControl.__init__; state changes may affect later calls. | self.automatic |
| 22 | self.direction = "stop" | Assignment / annotation | Updates self.direction from 'stop'. | Evaluated in WalkControl.__init__; state changes may affect later calls. | self.direction |
| 23 | self.expires = 0.0 | Assignment / annotation | Updates self.expires from 0.0. | Evaluated in WalkControl.__init__; state changes may affect later calls. | self.expires |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def poll(self): | Function definition | Binds poll with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | poll |
| 26 | previous = self.automatic | Assignment / annotation | Updates previous from self.automatic. | Evaluated in WalkControl.poll; state changes may affect later calls. | previous |
| 27 | for _ in range(32): | Iteration | Binds _ for members of range(32). | Repeats the enclosed operations in WalkControl.poll. | Loop body |
| 28 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in WalkControl.poll; effects depend on adjacent lines. | Enclosing construct |
| 29 | message = self.receiver.recv(64) | Assignment / annotation | Updates message from self.receiver.recv(64). | Evaluated in WalkControl.poll; state changes may affect later calls. | message |
| 30 | except BlockingIOError: | Statement / continuation | Contributes except BlockingIOError: to the surrounding expression, declaration or configuration. | Interpreted in WalkControl.poll; effects depend on adjacent lines. | Enclosing construct |
| 31 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in WalkControl.poll; effects depend on adjacent lines. | Enclosing construct |
| 32 | if message in (b"automatic", b"manual"): | Conditional | Checks message in (b'automatic', b'manual'). | Only the matching branch executes in WalkControl.poll. | Branch body |
| 33 | self.automatic = message == b"automatic" | Assignment / annotation | Updates self.automatic from message == b'automatic'. | Evaluated in WalkControl.poll; state changes may affect later calls. | self.automatic |
| 34 | self.direction = "stop" | Assignment / annotation | Updates self.direction from 'stop'. | Evaluated in WalkControl.poll; state changes may affect later calls. | self.direction |
| 35 | elif not self.automatic: | Conditional | Checks not self.automatic. | Only the matching branch executes in WalkControl.poll. | Branch body |
| 36 | direction = message.decode("ascii", errors="ignore") | Assignment / annotation | Updates direction from message.decode('ascii', errors='ignore'). | Evaluated in WalkControl.poll; state changes may affect later calls. | direction |
| 37 | if direction in COMMANDS: | Conditional | Checks direction in COMMANDS. | Only the matching branch executes in WalkControl.poll. | Branch body |
| 38 | self.direction = direction | Assignment / annotation | Updates self.direction from direction. | Evaluated in WalkControl.poll; state changes may affect later calls. | self.direction |
| 39 | self.expires = time.monotonic() + 0.45 | Assignment / annotation | Updates self.expires from time.monotonic() + 0.45. | Evaluated in WalkControl.poll; state changes may affect later calls. | self.expires |
| 40 | return self.automatic != previous | Return | Exits with self.automatic != previous. | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def command(self): | Function definition | Binds command with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | command |
| 43 | if time.monotonic() &gt;= self.expires: | Conditional | Checks time.monotonic() &gt;= self.expires. | Only the matching branch executes in WalkControl.command. | Branch body |
| 44 | self.direction = "stop" | Assignment / annotation | Updates self.direction from 'stop'. | Evaluated in WalkControl.command; state changes may affect later calls. | self.direction |
| 45 | return COMMANDS[self.direction] | Return | Exits with COMMANDS[self.direction]. | Control and any result return to the caller. | Caller |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | @contextmanager | Statement / continuation | Contributes @contextmanager to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | def dashboard_walk_control(directory): | Function definition | Binds dashboard_walk_control with arguments directory . | Defines the callable during module or class initialization; body runs on invocation. | dashboard_walk_control |
| 50 | directory.mkdir(mode=0o700, parents=True, exist_ok=True) | Function or method call | Applies directory.mkdir to the configured arguments. | Runs when dashboard_walk_control reaches the expression. | directory.mkdir |
| 51 | path = directory / "control.sock" | Assignment / annotation | Updates path from directory / 'control.sock'. | Evaluated in dashboard_walk_control; state changes may affect later calls. | path |
| 52 | with (directory / ".control.lock").open("a") as lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 53 | fcntl.flock(lock, fcntl.LOCK_EX \| fcntl.LOCK_NB) | Function or method call | Applies fcntl.flock to lock, fcntl.LOCK_EX \| fcntl.LOCK_NB. | Runs when dashboard_walk_control reaches the expression. | fcntl.flock |
| 54 | path.unlink(missing_ok=True) | Function or method call | Applies path.unlink to the configured arguments. | Runs when dashboard_walk_control reaches the expression. | path.unlink |
| 55 | with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 56 | receiver.bind(str(path)) | Function or method call | Applies receiver.bind to str(path). | Runs when dashboard_walk_control reaches the expression. | receiver.bind |
| 57 | receiver.setblocking(False) | Function or method call | Applies receiver.setblocking to False. | Runs when dashboard_walk_control reaches the expression. | receiver.setblocking |
| 58 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in dashboard_walk_control; effects depend on adjacent lines. | Enclosing construct |
| 59 | yield WalkControl(receiver) | Function or method call | Applies WalkControl to receiver. | Runs when dashboard_walk_control reaches the expression. | WalkControl |
| 60 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in dashboard_walk_control; effects depend on adjacent lines. | Enclosing construct |
| 61 | path.unlink(missing_ok=True) | Function or method call | Applies path.unlink to the configured arguments. | Runs when dashboard_walk_control reaches the expression. | path.unlink |

<a id="f-09c020de137428"></a>

#### 10.1228 Booster_T2/tools/dashboard_walk_state.py

- Package and format — · python · mode depends on caller. 51 lines.
- Role Publish the current simulated pelvis pose independently of ROS discovery..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](part_089.md#f-b5896f9323314c).
- Definitions DashboardWalkState L12, __init__ L13, publish L19.

**Original source with line numbers**

```python
    1  """Publish the current simulated pelvis pose independently of ROS discovery."""
    2  
    3  import json
    4  from pathlib import Path
    5  from tempfile import NamedTemporaryFile
    6  import time
    7  
    8  import numpy as np
    9  from scipy.spatial.transform import Rotation
   10  
   11  
   12  class DashboardWalkState:
   13      def __init__(self, directory):
   14          directory.mkdir(mode=0o700, parents=True, exist_ok=True)
   15          self.path = directory / "robot.json"
   16          self.next_update = 0.0
   17          self.previous = None
   18  
   19      def publish(self, data, activity, control=None):
   20          now = time.monotonic()
   21          if now < self.next_update:
   22              return
   23          self.next_update = now + 0.2
   24          position = data.qpos[:3].copy()
   25          if not np.isfinite(data.qpos[:7]).all() or not np.isfinite(data.time):
   26              return
   27          qw, qx, qy, qz = data.qpos[3:7]
   28          forward = Rotation.from_quat((qx, qy, qz, qw)).apply([1, 0, 0])
   29          speed = 0.0
   30          if self.previous is not None:
   31              previous_position, previous_time = self.previous
   32              elapsed = data.time - previous_time
   33              if elapsed > 0:
   34                  speed = float(np.linalg.norm(position[:2] - previous_position[:2]) / elapsed)
   35          self.previous = position, data.time
   36          state = {
   37              "activity": activity,
   38              "automatic": control.automatic if control is not None else None,
   39              "position": position.tolist(),
   40              "heading_deg": float(np.degrees(np.arctan2(forward[1], forward[0]))),
   41              "speed_mps": speed,
   42              "sim_seconds": data.time,
   43          }
   44          with NamedTemporaryFile(mode="w", dir=self.path.parent, delete=False) as temporary:
   45              path = Path(temporary.name)
   46              try:
   47                  json.dump(state, temporary, allow_nan=False)
   48                  temporary.close()
   49                  path.replace(self.path)
   50              finally:
   51                  path.unlink(missing_ok=True)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Publish the current simulated pelvis pose independently of ROS discovery.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from tempfile import NamedTemporaryFile | Python import | from tempfile import NamedTemporaryFile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from scipy.spatial.transform import Rotation | Python import | from scipy.spatial.transform import Rotation | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | class DashboardWalkState: | Class definition | Binds DashboardWalkState with bases object. | Class body is evaluated when the definition is reached. | DashboardWalkState |
| 13 | def __init__(self, directory): | Function definition | Binds __init__ with arguments self, directory . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 14 | directory.mkdir(mode=0o700, parents=True, exist_ok=True) | Function or method call | Applies directory.mkdir to the configured arguments. | Runs when DashboardWalkState.__init__ reaches the expression. | directory.mkdir |
| 15 | self.path = directory / "robot.json" | Assignment / annotation | Updates self.path from directory / 'robot.json'. | Evaluated in DashboardWalkState.__init__; state changes may affect later calls. | self.path |
| 16 | self.next_update = 0.0 | Assignment / annotation | Updates self.next_update from 0.0. | Evaluated in DashboardWalkState.__init__; state changes may affect later calls. | self.next_update |
| 17 | self.previous = None | Assignment / annotation | Updates self.previous from None. | Evaluated in DashboardWalkState.__init__; state changes may affect later calls. | self.previous |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def publish(self, data, activity, control=None): | Function definition | Binds publish with arguments self, data, activity, control=None . | Defines the callable during module or class initialization; body runs on invocation. | publish |
| 20 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | now |
| 21 | if now &lt; self.next_update: | Conditional | Checks now &lt; self.next_update. | Only the matching branch executes in DashboardWalkState.publish. | Branch body |
| 22 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 23 | self.next_update = now + 0.2 | Assignment / annotation | Updates self.next_update from now + 0.2. | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | self.next_update |
| 24 | position = data.qpos[:3].copy() | Assignment / annotation | Updates position from data.qpos[:3].copy(). | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | position |
| 25 | if not np.isfinite(data.qpos[:7]).all() or not np.isfinite(data.time): | Conditional | Checks not np.isfinite(data.qpos[:7]).all() or not np.isfinite(data.time). | Only the matching branch executes in DashboardWalkState.publish. | Branch body |
| 26 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 27 | qw, qx, qy, qz = data.qpos[3:7] | Assignment / annotation | Updates (qw, qx, qy, qz) from data.qpos[3:7]. | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | (qw, qx, qy, qz) |
| 28 | forward = Rotation.from_quat((qx, qy, qz, qw)).apply([1, 0, 0]) | Assignment / annotation | Updates forward from Rotation.from_quat((qx, qy, qz, qw)).apply([1, 0, 0]). | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | forward |
| 29 | speed = 0.0 | Assignment / annotation | Updates speed from 0.0. | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | speed |
| 30 | if self.previous is not None: | Conditional | Checks self.previous is not None. | Only the matching branch executes in DashboardWalkState.publish. | Branch body |
| 31 | previous_position, previous_time = self.previous | Assignment / annotation | Updates (previous_position, previous_time) from self.previous. | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | (previous_position, previous_time) |
| 32 | elapsed = data.time - previous_time | Assignment / annotation | Updates elapsed from data.time - previous_time. | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | elapsed |
| 33 | if elapsed &gt; 0: | Conditional | Checks elapsed &gt; 0. | Only the matching branch executes in DashboardWalkState.publish. | Branch body |
| 34 | speed = float(np.linalg.norm(position[:2] - previous_position[:2]) / elapsed) | Assignment / annotation | Updates speed from float(np.linalg.norm(position[:2] - previous_position[:2]) / elapsed). | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | speed |
| 35 | self.previous = position, data.time | Assignment / annotation | Updates self.previous from (position, data.time). | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | self.previous |
| 36 | state = { | Assignment / annotation | Updates state from {'activity': activity, 'automatic': control.automatic if control is not None else None, 'position': position.tolist(), 'heading_deg': float(np.degrees(np.arcta…. | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | state |
| 37 | "activity": activity, | Statement / continuation | Contributes "activity": activity, to the surrounding expression, declaration or configuration. | Interpreted in DashboardWalkState.publish; effects depend on adjacent lines. | Enclosing construct |
| 38 | "automatic": control.automatic if control is not None else None, | Statement / continuation | Contributes "automatic": control.automatic if control is not None else None, to the surrounding expression, declaration or configuration. | Interpreted in DashboardWalkState.publish; effects depend on adjacent lines. | Enclosing construct |
| 39 | "position": position.tolist(), | Function or method call | Applies position.tolist to the configured arguments. | Runs when DashboardWalkState.publish reaches the expression. | position.tolist |
| 40 | "heading_deg": float(np.degrees(np.arctan2(forward[1], forward[0]))), | Function or method call | Applies float to np.degrees(np.arctan2(forward[1], forward[0])). | Runs when DashboardWalkState.publish reaches the expression. | float |
| 41 | "speed_mps": speed, | Statement / continuation | Contributes "speed_mps": speed, to the surrounding expression, declaration or configuration. | Interpreted in DashboardWalkState.publish; effects depend on adjacent lines. | Enclosing construct |
| 42 | "sim_seconds": data.time, | Statement / continuation | Contributes "sim_seconds": data.time, to the surrounding expression, declaration or configuration. | Interpreted in DashboardWalkState.publish; effects depend on adjacent lines. | Enclosing construct |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | with NamedTemporaryFile(mode="w", dir=self.path.parent, delete=False) as temporary: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 45 | path = Path(temporary.name) | Assignment / annotation | Updates path from Path(temporary.name). | Evaluated in DashboardWalkState.publish; state changes may affect later calls. | path |
| 46 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in DashboardWalkState.publish; effects depend on adjacent lines. | Enclosing construct |
| 47 | json.dump(state, temporary, allow_nan=False) | Function or method call | Applies json.dump to state, temporary. | Runs when DashboardWalkState.publish reaches the expression. | json.dump |
| 48 | temporary.close() | Function or method call | Applies temporary.close to the configured arguments. | Runs when DashboardWalkState.publish reaches the expression. | temporary.close |
| 49 | path.replace(self.path) | Function or method call | Applies path.replace to self.path. | Runs when DashboardWalkState.publish reaches the expression. | path.replace |
| 50 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in DashboardWalkState.publish; effects depend on adjacent lines. | Enclosing construct |
| 51 | path.unlink(missing_ok=True) | Function or method call | Applies path.unlink to the configured arguments. | Runs when DashboardWalkState.publish reaches the expression. | path.unlink |

<a id="f-c6bba86c9b6d8c"></a>

#### 10.1229 Booster_T2/tools/gazebo_walk_goal/CMakeLists.txt

- Package and format — · cmake · simulation. 13 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cmake
    1  cmake_minimum_required(VERSION 3.16)
    2  project(GazeboWalkGoal LANGUAGES CXX)
    3  
    4  find_package(gz-gui9 REQUIRED)
    5  find_package(gz-transport14 REQUIRED)
    6  find_package(gz-msgs11 REQUIRED)
    7  find_package(Qt5 REQUIRED COMPONENTS Core)
    8  
    9  set(CMAKE_AUTORCC ON)
   10  add_library(GazeboWalkGoal SHARED GazeboWalkGoal.cc GazeboWalkGoal.qrc)
   11  target_compile_features(GazeboWalkGoal PRIVATE cxx_std_17)
   12  target_link_libraries(GazeboWalkGoal PRIVATE
   13    gz-gui9::gz-gui9 gz-transport14::gz-transport14 gz-msgs11::gz-msgs11 Qt5::Core)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | cmake_minimum_required(VERSION 3.16) | CMake command / argument | Contributes cmake_minimum_required(VERSION 3.16) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 2 | project(GazeboWalkGoal LANGUAGES CXX) | CMake command / argument | Contributes project(GazeboWalkGoal LANGUAGES CXX) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | find_package(gz-gui9 REQUIRED) | CMake command / argument | Contributes find_package(gz-gui9 REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 5 | find_package(gz-transport14 REQUIRED) | CMake command / argument | Contributes find_package(gz-transport14 REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 6 | find_package(gz-msgs11 REQUIRED) | CMake command / argument | Contributes find_package(gz-msgs11 REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 7 | find_package(Qt5 REQUIRED COMPONENTS Core) | CMake command / argument | Contributes find_package(Qt5 REQUIRED COMPONENTS Core) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | set(CMAKE_AUTORCC ON) | CMake command / argument | Contributes set(CMAKE_AUTORCC ON) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 10 | add_library(GazeboWalkGoal SHARED GazeboWalkGoal.cc GazeboWalkGoal.qrc) | CMake command / argument | Contributes add_library(GazeboWalkGoal SHARED GazeboWalkGoal.cc GazeboWalkGoal.qrc) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 11 | target_compile_features(GazeboWalkGoal PRIVATE cxx_std_17) | CMake command / argument | Contributes target_compile_features(GazeboWalkGoal PRIVATE cxx_std_17) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 12 | target_link_libraries(GazeboWalkGoal PRIVATE | CMake command / argument | Contributes target_link_libraries(GazeboWalkGoal PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 13 | gz-gui9::gz-gui9 gz-transport14::gz-transport14 gz-msgs11::gz-msgs11 Qt5::Core) | CMake command / argument | Contributes gz-gui9::gz-gui9 gz-transport14::gz-transport14 gz-msgs11::gz-msgs11 Qt5::Core) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |

<a id="f-2dd787c53c2da4"></a>

#### 10.1230 Booster_T2/tools/gazebo_walk_goal/GazeboWalkGoal.cc

- Package and format — · cpp · simulation. 65 lines.
- Role GazeboWalkGoal — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cmath>
    2  #include <iostream>
    3  #include <optional>
    4  
    5  #include <gz/gui/Application.hh>
    6  #include <gz/gui/GuiEvents.hh>
    7  #include <gz/gui/MainWindow.hh>
    8  #include <gz/gui/Plugin.hh>
    9  #include <gz/msgs/vector3d.pb.h>
   10  #include <gz/plugin/Register.hh>
   11  #include <gz/transport/Node.hh>
   12  
   13  class GazeboWalkGoal : public gz::gui::Plugin
   14  {
   15    public: void LoadConfig(const tinyxml2::XMLElement *) override
   16    {
   17      this->title = "Click to walk";
   18      this->publisher = this->node.Advertise<gz::msgs::Vector3d>(
   19          "/booster_t2/gazebo/walk_goal");
   20      auto *window = gz::gui::App()->findChild<gz::gui::MainWindow *>();
   21      if (window && this->publisher)
   22      {
   23        window->installEventFilter(this);
   24        std::cout << "Gazebo floor-click goal input ready." << std::endl;
   25      }
   26    }
   27  
   28    protected: bool eventFilter(QObject *, QEvent *event) override
   29    {
   30      if (event->type() == gz::gui::events::MousePressOnScene::kType)
   31      {
   32        const auto &mouse = static_cast<gz::gui::events::MousePressOnScene *>(event)->Mouse();
   33        if (mouse.Button() == gz::common::MouseEvent::LEFT)
   34          this->press = mouse.Pos();
   35      }
   36      else if (event->type() == gz::gui::events::LeftClickToScene::kType)
   37      {
   38        this->point = static_cast<gz::gui::events::LeftClickToScene *>(event)->Point();
   39      }
   40      else if (event->type() == gz::gui::events::LeftClickOnScene::kType)
   41      {
   42        const auto &mouse = static_cast<gz::gui::events::LeftClickOnScene *>(event)->Mouse();
   43        const bool click = this->press && mouse.Pos().Distance(*this->press) <= 4;
   44        this->press.reset();
   45        if (click && !mouse.Dragging() &&
   46            !mouse.Shift() && !mouse.Control() && !mouse.Alt() &&
   47            this->point.IsFinite() && std::abs(this->point.Z()) < 0.15)
   48        {
   49          gz::msgs::Vector3d message;
   50          message.set_x(this->point.X());
   51          message.set_y(this->point.Y());
   52          message.set_z(this->point.Z());
   53          this->publisher.Publish(message);
   54        }
   55      }
   56      return false;
   57    }
   58  
   59    private: gz::transport::Node node;
   60    private: gz::transport::Node::Publisher publisher;
   61    private: gz::math::Vector3d point;
   62    private: std::optional<gz::math::Vector2i> press;
   63  };
   64  
   65  GZ_ADD_PLUGIN(GazeboWalkGoal, gz::gui::Plugin)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;optional&gt; | Preprocessor directive | Applies #include &lt;optional&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;gz/gui/Application.hh&gt; | Preprocessor directive | Applies #include &lt;gz/gui/Application.hh&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;gz/gui/GuiEvents.hh&gt; | Preprocessor directive | Applies #include &lt;gz/gui/GuiEvents.hh&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;gz/gui/MainWindow.hh&gt; | Preprocessor directive | Applies #include &lt;gz/gui/MainWindow.hh&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;gz/gui/Plugin.hh&gt; | Preprocessor directive | Applies #include &lt;gz/gui/Plugin.hh&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;gz/msgs/vector3d.pb.h&gt; | Preprocessor directive | Applies #include &lt;gz/msgs/vector3d.pb.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include &lt;gz/plugin/Register.hh&gt; | Preprocessor directive | Applies #include &lt;gz/plugin/Register.hh&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 | #include &lt;gz/transport/Node.hh&gt; | Preprocessor directive | Applies #include &lt;gz/transport/Node.hh&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class GazeboWalkGoal : public gz::gui::Plugin | Type, namespace or function declaration | Introduces class GazeboWalkGoal : public gz::gui::Plugin. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | public: void LoadConfig(const tinyxml2::XMLElement *) override | Call, signature or argument list | Uses LoadConfig in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LoadConfig |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | this-&gt;title = "Click to walk"; | Assignment / declaration | Sets or initializes state with this-&gt;title = "Click to walk";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | this-&gt;publisher = this-&gt;node.Advertise&lt;gz::msgs::Vector3d&gt;( | Assignment / declaration | Sets or initializes state with this-&gt;publisher = this-&gt;node.Advertise&lt;gz::msgs::Vector3d&gt;(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | "/booster_t2/gazebo/walk_goal"); | Statement / continuation | Contributes "/booster_t2/gazebo/walk_goal"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | auto *window = gz::gui::App()-&gt;findChild&lt;gz::gui::MainWindow *&gt;(); | Assignment / declaration | Sets or initializes state with auto *window = gz::gui::App()-&gt;findChild&lt;gz::gui::MainWindow *&gt;();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | if (window && this-&gt;publisher) | Branch, loop or handler | Controls the following block with if (window && this-&gt;publisher). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | window-&gt;installEventFilter(this); | Call, signature or argument list | Uses &gt;installEventFilter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;installEventFilter |
| 24 | std::cout &lt;&lt; "Gazebo floor-click goal input ready." &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "Gazebo floor-click goal input ready." &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | protected: bool eventFilter(QObject *, QEvent *event) override | Call, signature or argument list | Uses eventFilter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | eventFilter |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | if (event-&gt;type() == gz::gui::events::MousePressOnScene::kType) | Branch, loop or handler | Controls the following block with if (event-&gt;type() == gz::gui::events::MousePressOnScene::kType). | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | const auto &mouse = static_cast&lt;gz::gui::events::MousePressOnScene *&gt;(event)-&gt;Mouse(); | Assignment / declaration | Sets or initializes state with const auto &mouse = static_cast&lt;gz::gui::events::MousePressOnScene *&gt;(event)-&gt;Mouse();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | if (mouse.Button() == gz::common::MouseEvent::LEFT) | Branch, loop or handler | Controls the following block with if (mouse.Button() == gz::common::MouseEvent::LEFT). | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | this-&gt;press = mouse.Pos(); | Assignment / declaration | Sets or initializes state with this-&gt;press = mouse.Pos();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | else if (event-&gt;type() == gz::gui::events::LeftClickToScene::kType) | Branch, loop or handler | Controls the following block with else if (event-&gt;type() == gz::gui::events::LeftClickToScene::kType). | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | this-&gt;point = static_cast&lt;gz::gui::events::LeftClickToScene *&gt;(event)-&gt;Point(); | Assignment / declaration | Sets or initializes state with this-&gt;point = static_cast&lt;gz::gui::events::LeftClickToScene *&gt;(event)-&gt;Point();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | else if (event-&gt;type() == gz::gui::events::LeftClickOnScene::kType) | Branch, loop or handler | Controls the following block with else if (event-&gt;type() == gz::gui::events::LeftClickOnScene::kType). | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | const auto &mouse = static_cast&lt;gz::gui::events::LeftClickOnScene *&gt;(event)-&gt;Mouse(); | Assignment / declaration | Sets or initializes state with const auto &mouse = static_cast&lt;gz::gui::events::LeftClickOnScene *&gt;(event)-&gt;Mouse();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | const bool click = this-&gt;press && mouse.Pos().Distance(*this-&gt;press) &lt;= 4; | Assignment / declaration | Sets or initializes state with const bool click = this-&gt;press && mouse.Pos().Distance(*this-&gt;press) &lt;= 4;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | this-&gt;press.reset(); | Call, signature or argument list | Uses &gt;press.reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;press.reset |
| 45 | if (click && !mouse.Dragging() && | Branch, loop or handler | Controls the following block with if (click && !mouse.Dragging() &&. | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | !mouse.Shift() && !mouse.Control() && !mouse.Alt() && | Call, signature or argument list | Uses mouse.Shift in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mouse.Shift |
| 47 | this-&gt;point.IsFinite() && std::abs(this-&gt;point.Z()) &lt; 0.15) | Call, signature or argument list | Uses &gt;point.IsFinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;point.IsFinite |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | gz::msgs::Vector3d message; | Statement / continuation | Contributes gz::msgs::Vector3d message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | message.set_x(this-&gt;point.X()); | Call, signature or argument list | Uses message.set_x in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | message.set_x |
| 51 | message.set_y(this-&gt;point.Y()); | Call, signature or argument list | Uses message.set_y in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | message.set_y |
| 52 | message.set_z(this-&gt;point.Z()); | Call, signature or argument list | Uses message.set_z in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | message.set_z |
| 53 | this-&gt;publisher.Publish(message); | Call, signature or argument list | Uses &gt;publisher.Publish in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;publisher.Publish |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | private: gz::transport::Node node; | Statement / continuation | Contributes private: gz::transport::Node node; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | private: gz::transport::Node::Publisher publisher; | Statement / continuation | Contributes private: gz::transport::Node::Publisher publisher; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | private: gz::math::Vector3d point; | Statement / continuation | Contributes private: gz::math::Vector3d point; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | private: std::optional&lt;gz::math::Vector2i&gt; press; | Statement / continuation | Contributes private: std::optional&lt;gz::math::Vector2i&gt; press; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | GZ_ADD_PLUGIN(GazeboWalkGoal, gz::gui::Plugin) | Call, signature or argument list | Uses GZ_ADD_PLUGIN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GZ_ADD_PLUGIN |

<a id="f-8d3088c15d78cc"></a>

#### 10.1231 Booster_T2/tools/gazebo_walk_goal/GazeboWalkGoal.qml

- Package and format — · qml · simulation. 6 lines.
- Role GazeboWalkGoal — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```qml
    1  import QtQuick 2.9
    2  
    3  Item {
    4    implicitWidth: 0
    5    implicitHeight: 0
    6  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import QtQuick 2.9 | Statement / continuation | Contributes import QtQuick 2.9 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Item { | Statement / continuation | Contributes Item { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | implicitWidth: 0 | Statement / continuation | Contributes implicitWidth: 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | implicitHeight: 0 | Statement / continuation | Contributes implicitHeight: 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1f140bf34f9bd0"></a>

#### 10.1232 Booster_T2/tools/gazebo_walk_goal/GazeboWalkGoal.qrc

- Package and format — · xml · simulation. 5 lines.
- Role GazeboWalkGoal — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <RCC>
    2    <qresource prefix="/GazeboWalkGoal">
    3      <file>GazeboWalkGoal.qml</file>
    4    </qresource>
    5  </RCC>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;RCC&gt; | Markup element | Defines or closes the RCC element. | Parsed by the owning manifest, model or markup loader. | RCC |
| 2 | &lt;qresource prefix="/GazeboWalkGoal"&gt; | Markup element | Defines or closes the qresource element. | Parsed by the owning manifest, model or markup loader. | qresource |
| 3 | &lt;file&gt;GazeboWalkGoal.qml&lt;/file&gt; | Markup element | Defines or closes the file element. | Parsed by the owning manifest, model or markup loader. | file |
| 4 | &lt;/qresource&gt; | Markup element | Defines or closes the qresource element. | Parsed by the owning manifest, model or markup loader. | qresource |
| 5 | &lt;/RCC&gt; | Markup element | Defines or closes the RCC element. | Parsed by the owning manifest, model or markup loader. | RCC |

