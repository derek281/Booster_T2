# Source atlas · Part 75

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_074.md) · [Next part](part_076.md)

<a id="f-a1f5012ba642c1"></a>

#### 10.785 Booster_T2/include/booster_t2/arm_state_validator.hpp

- Package and format — · cpp · mode depends on caller. 27 lines.
- Role arm state validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/arm_state.hpp](part_074.md#f-80a21d5bff7728).
- Referenced by [Booster_T2/src/core/arm_state_service.cpp](part_077.md#f-834806b051cd4a), [Booster_T2/src/core/arm_state_validator.cpp](part_077.md#f-b5e2a6b8a59aba), [Booster_T2/tests/test_arm_state.cpp](part_082.md#f-8f027ab20e323c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/arm_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct ArmStateValidationResult
    8  {
    9      bool connected = false;
   10  
   11      bool left_count_ok = false;
   12      bool right_count_ok = false;
   13  
   14      bool indices_ok = false;
   15      bool finite = false;
   16  
   17      bool overall_valid = false;
   18  };
   19  
   20  class ArmStateValidator
   21  {
   22  public:
   23      ArmStateValidationResult validate(
   24          const ArmState& state) const;
   25  };
   26  
   27  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/arm_state.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct ArmStateValidationResult | Type, namespace or function declaration | Introduces struct ArmStateValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | bool left_count_ok = false; | Assignment / declaration | Sets or initializes state with bool left_count_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | bool right_count_ok = false; | Assignment / declaration | Sets or initializes state with bool right_count_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | bool indices_ok = false; | Assignment / declaration | Sets or initializes state with bool indices_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | class ArmStateValidator | Type, namespace or function declaration | Introduces class ArmStateValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | ArmStateValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 24 | const ArmState& state) const; | Statement / continuation | Contributes const ArmState& state) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-74ba4c9cc609d7"></a>

#### 10.786 Booster_T2/include/booster_t2/booster_discovery.hpp

- Package and format — · cpp · mode depends on caller. 17 lines.
- Role booster discovery — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/discovery.hpp](#f-a3c97b8f504bfd).
- Referenced by [Booster_T2/src/core/booster_discovery.cpp](part_077.md#f-78e05bfe67f5b9), [Booster_T2/src/core/discovery_service.cpp](part_078.md#f-0c5d36c1e9a90b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/discovery.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class BoosterDiscovery :
    8      public DiscoveryInterface
    9  {
   10  public:
   11      DiscoveryResult discover(
   12          const DiscoveryOptions& options) override;
   13  
   14      const char* backendName() const override;
   15  };
   16  
   17  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class BoosterDiscovery : | Type, namespace or function declaration | Introduces class BoosterDiscovery :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public DiscoveryInterface | Statement / continuation | Contributes public DiscoveryInterface to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | DiscoveryResult discover( | Call, signature or argument list | Uses discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discover |
| 12 | const DiscoveryOptions& options) override; | Statement / continuation | Contributes const DiscoveryOptions& options) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | const char* backendName() const override; | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 15 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b37410d3f4cd2b"></a>

#### 10.787 Booster_T2/include/booster_t2/booster_sdk_robot.hpp

- Package and format — · cpp · hardware-facing or SDK; inspect gates. 62 lines.
- Role booster sdk robot — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/command_interface.hpp](#f-f01c51cf8e01af), [Booster_T2/include/booster_t2/robot_interface.hpp](part_076.md#f-757a27c6213193).
- Referenced by [Booster_T2/src/core/application.cpp](part_077.md#f-dbf8449a6ae943), [Booster_T2/src/core/booster_sdk_robot.cpp](part_078.md#f-722bc0fded3140), [Booster_T2/tests/test_booster_sdk_robot.cpp](part_082.md#f-78b732fc4fe9d4).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <memory>
    4  #include <string>
    5  
    6  #include "booster_t2/robot_interface.hpp"
    7  #include "booster_t2/command_interface.hpp"
    8  
    9  namespace booster {
   10  namespace robot {
   11  namespace b1 {
   12  class B1LocoClient;
   13  }
   14  }
   15  }
   16  
   17  namespace booster_t2 {
   18  
   19  class BoosterSdkRobot :
   20      public RobotInterface,
   21      public CommandInterface
   22  {
   23  public:
   24      BoosterSdkRobot();
   25  
   26      ~BoosterSdkRobot() override;
   27  
   28      bool initialize(const RobotConfig& config) override;
   29  
   30      bool isConnected() const override;
   31  
   32      RobotState getState() const override;
   33  
   34      void shutdown() override;
   35  
   36      bool commandsEnabled() const override;
   37  
   38      bool stop() override;
   39  
   40      bool move(
   41          double vx,
   42          double vy,
   43          double vyaw) override;
   44  
   45      bool hardwareEnabled() const;
   46  
   47      bool sdkTransportInitialized() const;
   48  
   49      const RobotConfig& config() const;
   50  
   51  private:
   52      RobotConfig config_;
   53      RobotState state_;
   54  
   55      bool transport_initialized_ = false;
   56  
   57      std::unique_ptr<
   58          booster::robot::b1::B1LocoClient>
   59          loco_client_;
   60  };
   61  
   62  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/robot_interface.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_interface.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/command_interface.hpp" | Preprocessor directive | Applies #include "booster_t2/command_interface.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster { | Type, namespace or function declaration | Introduces namespace booster {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | namespace robot { | Type, namespace or function declaration | Introduces namespace robot {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | namespace b1 { | Type, namespace or function declaration | Introduces namespace b1 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | class B1LocoClient; | Type, namespace or function declaration | Introduces class B1LocoClient;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | class BoosterSdkRobot : | Type, namespace or function declaration | Introduces class BoosterSdkRobot :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 | public RobotInterface, | Statement / continuation | Contributes public RobotInterface, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | public CommandInterface | Statement / continuation | Contributes public CommandInterface to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | BoosterSdkRobot(); | Call, signature or argument list | Uses BoosterSdkRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | ~BoosterSdkRobot() override; | Call, signature or argument list | Uses BoosterSdkRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkRobot |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | bool initialize(const RobotConfig& config) override; | Call, signature or argument list | Uses initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | initialize |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | bool isConnected() const override; | Call, signature or argument list | Uses isConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isConnected |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | RobotState getState() const override; | Call, signature or argument list | Uses getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | getState |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | void shutdown() override; | Call, signature or argument list | Uses shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | shutdown |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | bool commandsEnabled() const override; | Call, signature or argument list | Uses commandsEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | commandsEnabled |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | bool stop() override; | Call, signature or argument list | Uses stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool move( | Call, signature or argument list | Uses move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move |
| 41 | double vx, | Statement / continuation | Contributes double vx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | double vy, | Statement / continuation | Contributes double vy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | double vyaw) override; | Statement / continuation | Contributes double vyaw) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | bool hardwareEnabled() const; | Call, signature or argument list | Uses hardwareEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | hardwareEnabled |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | bool sdkTransportInitialized() const; | Call, signature or argument list | Uses sdkTransportInitialized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sdkTransportInitialized |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | const RobotConfig& config() const; | Call, signature or argument list | Uses config in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | RobotConfig config_; | Statement / continuation | Contributes RobotConfig config_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | RobotState state_; | Statement / continuation | Contributes RobotState state_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | bool transport_initialized_ = false; | Assignment / declaration | Sets or initializes state with bool transport_initialized_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | std::unique_ptr&lt; | Statement / continuation | Contributes std::unique_ptr&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | booster::robot::b1::B1LocoClient&gt; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | loco_client_; | Statement / continuation | Contributes loco_client_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-3993faa9c5616f"></a>

#### 10.788 Booster_T2/include/booster_t2/booster_t2_wrapper.hpp

- Package and format — · cpp · mode depends on caller. 256 lines.
- Role booster t2 wrapper — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/application_state_machine.hpp](part_074.md#f-e23360e979be6c).
- Referenced by [Booster_T2/include/booster_t2/booster_t2_wrapper_formatter.hpp](#f-f642e0f782461a), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp](part_014.md#f-8c3387c2814f12), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](part_014.md#f-281eb044a9596a), [Booster_T2/src/core/booster_t2_wrapper.cpp](part_078.md#f-6188cec9571583), [Booster_T2/tests/test_booster_t2_wrapper.cpp](part_082.md#f-efa2f76b9bd314), [Booster_T2/tools/booster_wrapper_status.cpp](part_088.md#f-c3854ae7f5a03e).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <functional>
    5  #include <string>
    6  #include <vector>
    7  
    8  #include "booster_t2/application_state_machine.hpp"
    9  
   10  
   11  namespace booster_t2
   12  {
   13  
   14  
   15  enum class WrapperOperation
   16  {
   17      STOP = 0,
   18      POSTURE,
   19      LOCOMOTION,
   20      BUILTIN_ACTION,
   21      HEAD,
   22      GRIPPER,
   23      DEXTEROUS_HAND
   24  };
   25  
   26  
   27  enum class WrapperResultCode
   28  {
   29      SUCCESS = 0,
   30      NOT_INITIALIZED,
   31      APPLICATION_STATE_REJECTED,
   32      EXECUTION_DISABLED,
   33      BACKEND_UNAVAILABLE,
   34      INVALID_REQUEST,
   35      BACKEND_REJECTED
   36  };
   37  
   38  
   39  struct WrapperCapabilities
   40  {
   41      bool read_only_state = true;
   42  
   43      bool posture = false;
   44  
   45      bool locomotion = false;
   46  
   47      bool builtin_action = false;
   48  
   49      bool head = false;
   50  
   51      bool gripper = false;
   52  
   53      bool dexterous_hand = false;
   54  };
   55  
   56  
   57  struct WrapperStatusSnapshot
   58  {
   59      bool initialized = false;
   60  
   61      bool execution_enabled = false;
   62  
   63      ApplicationState application_state =
   64          ApplicationState::STARTUP;
   65  
   66      std::string backend_name;
   67  
   68      std::uint64_t operation_count = 0;
   69  };
   70  
   71  
   72  struct WrapperOperationRequest
   73  {
   74      WrapperOperation operation =
   75          WrapperOperation::STOP;
   76  
   77      std::string name;
   78  
   79      double value_a = 0.0;
   80  
   81      double value_b = 0.0;
   82  
   83      double value_c = 0.0;
   84  
   85      std::uint32_t duration_ms = 0;
   86  
   87      bool execute = false;
   88  };
   89  
   90  
   91  struct WrapperOperationResult
   92  {
   93      std::uint64_t sequence = 0;
   94  
   95      WrapperOperation operation =
   96          WrapperOperation::STOP;
   97  
   98      WrapperResultCode code =
   99          WrapperResultCode::INVALID_REQUEST;
  100  
  101      bool accepted = false;
  102  
  103      bool executed = false;
  104  
  105      std::string reason;
  106  };
  107  
  108  
  109  using WrapperBackend =
  110      std::function<
  111          bool(
  112              const WrapperOperationRequest& request,
  113              std::string& reason
  114          )
  115      >;
  116  
  117  
  118  class BoosterT2Wrapper
  119  {
  120  
  121  public:
  122  
  123      BoosterT2Wrapper();
  124  
  125  
  126      bool Initialize(
  127          const std::string& backend_name = "unbound"
  128      );
  129  
  130  
  131      bool SetExecutionEnabled(
  132          bool enabled
  133      );
  134  
  135  
  136      bool ExecutionEnabled() const;
  137  
  138  
  139      bool SetApplicationState(
  140          ApplicationState state,
  141          const std::string& reason = ""
  142      );
  143  
  144  
  145      ApplicationState ApplicationStateValue() const;
  146  
  147  
  148      void SetCapabilities(
  149          const WrapperCapabilities& capabilities
  150      );
  151  
  152  
  153      const WrapperCapabilities&
  154      Capabilities() const;
  155  
  156  
  157      void SetBackend(
  158          WrapperOperation operation,
  159          WrapperBackend backend
  160      );
  161  
  162  
  163      WrapperOperationResult Request(
  164          const WrapperOperationRequest& request
  165      );
  166  
  167  
  168      WrapperStatusSnapshot Status() const;
  169  
  170  
  171      const std::vector<WrapperOperationResult>&
  172      History() const;
  173  
  174  
  175      bool Initialized() const;
  176  
  177  
  178      const std::string&
  179      BackendName() const;
  180  
  181  
  182      static const char*
  183      OperationName(
  184          WrapperOperation operation
  185      );
  186  
  187  
  188      static const char*
  189      ResultCodeName(
  190          WrapperResultCode code
  191      );
  192  
  193  
  194  private:
  195  
  196      bool CapabilityAvailable(
  197          WrapperOperation operation
  198      ) const;
  199  
  200  
  201      WrapperBackend*
  202      BackendFor(
  203          WrapperOperation operation
  204      );
  205  
  206  
  207      WrapperOperationResult MakeResult(
  208          WrapperOperation operation,
  209          WrapperResultCode code,
  210          bool accepted,
  211          bool executed,
  212          const std::string& reason
  213      );
  214  
  215  
  216      bool initialized_ = false;
  217  
  218      bool execution_enabled_ = false;
  219  
  220  
  221      std::string backend_name_ =
  222          "unbound";
  223  
  224  
  225      WrapperCapabilities capabilities_;
  226  
  227  
  228      ApplicationStateMachine
  229          application_state_machine_;
  230  
  231  
  232      WrapperBackend stop_backend_;
  233  
  234      WrapperBackend posture_backend_;
  235  
  236      WrapperBackend locomotion_backend_;
  237  
  238      WrapperBackend builtin_action_backend_;
  239  
  240      WrapperBackend head_backend_;
  241  
  242      WrapperBackend gripper_backend_;
  243  
  244      WrapperBackend dexterous_hand_backend_;
  245  
  246  
  247      std::uint64_t operation_sequence_ = 0;
  248  
  249  
  250      std::vector<WrapperOperationResult>
  251          history_;
  252  
  253  };
  254  
  255  
  256  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;functional&gt; | Preprocessor directive | Applies #include &lt;functional&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | #include "booster_t2/application_state_machine.hpp" | Preprocessor directive | Applies #include "booster_t2/application_state_machine.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | enum class WrapperOperation | Type, namespace or function declaration | Introduces enum class WrapperOperation. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | STOP = 0, | Assignment / declaration | Sets or initializes state with STOP = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | POSTURE, | Statement / continuation | Contributes POSTURE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | LOCOMOTION, | Statement / continuation | Contributes LOCOMOTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | BUILTIN_ACTION, | Statement / continuation | Contributes BUILTIN_ACTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | HEAD, | Statement / continuation | Contributes HEAD, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | GRIPPER, | Statement / continuation | Contributes GRIPPER, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | DEXTEROUS_HAND | Statement / continuation | Contributes DEXTEROUS_HAND to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | enum class WrapperResultCode | Type, namespace or function declaration | Introduces enum class WrapperResultCode. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | SUCCESS = 0, | Assignment / declaration | Sets or initializes state with SUCCESS = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | NOT_INITIALIZED, | Statement / continuation | Contributes NOT_INITIALIZED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | APPLICATION_STATE_REJECTED, | Statement / continuation | Contributes APPLICATION_STATE_REJECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | EXECUTION_DISABLED, | Statement / continuation | Contributes EXECUTION_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | BACKEND_UNAVAILABLE, | Statement / continuation | Contributes BACKEND_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | INVALID_REQUEST, | Statement / continuation | Contributes INVALID_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | BACKEND_REJECTED | Statement / continuation | Contributes BACKEND_REJECTED to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | struct WrapperCapabilities | Type, namespace or function declaration | Introduces struct WrapperCapabilities. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | bool read_only_state = true; | Assignment / declaration | Sets or initializes state with bool read_only_state = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | bool posture = false; | Assignment / declaration | Sets or initializes state with bool posture = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | bool locomotion = false; | Assignment / declaration | Sets or initializes state with bool locomotion = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | bool builtin_action = false; | Assignment / declaration | Sets or initializes state with bool builtin_action = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | bool head = false; | Assignment / declaration | Sets or initializes state with bool head = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | bool gripper = false; | Assignment / declaration | Sets or initializes state with bool gripper = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | bool dexterous_hand = false; | Assignment / declaration | Sets or initializes state with bool dexterous_hand = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | struct WrapperStatusSnapshot | Type, namespace or function declaration | Introduces struct WrapperStatusSnapshot. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | bool initialized = false; | Assignment / declaration | Sets or initializes state with bool initialized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | bool execution_enabled = false; | Assignment / declaration | Sets or initializes state with bool execution_enabled = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | ApplicationState application_state = | Statement / continuation | Contributes ApplicationState application_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | ApplicationState::STARTUP; | Statement / continuation | Contributes ApplicationState::STARTUP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | std::string backend_name; | Statement / continuation | Contributes std::string backend_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::uint64_t operation_count = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t operation_count = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | struct WrapperOperationRequest | Type, namespace or function declaration | Introduces struct WrapperOperationRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | WrapperOperation operation = | Statement / continuation | Contributes WrapperOperation operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | WrapperOperation::STOP; | Statement / continuation | Contributes WrapperOperation::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | std::string name; | Statement / continuation | Contributes std::string name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | double value_a = 0.0; | Assignment / declaration | Sets or initializes state with double value_a = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | double value_b = 0.0; | Assignment / declaration | Sets or initializes state with double value_b = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | double value_c = 0.0; | Assignment / declaration | Sets or initializes state with double value_c = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | std::uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with std::uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | bool execute = false; | Assignment / declaration | Sets or initializes state with bool execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | struct WrapperOperationResult | Type, namespace or function declaration | Introduces struct WrapperOperationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | std::uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | WrapperOperation operation = | Statement / continuation | Contributes WrapperOperation operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | WrapperOperation::STOP; | Statement / continuation | Contributes WrapperOperation::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | WrapperResultCode code = | Statement / continuation | Contributes WrapperResultCode code = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | WrapperResultCode::INVALID_REQUEST; | Statement / continuation | Contributes WrapperResultCode::INVALID_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | bool accepted = false; | Assignment / declaration | Sets or initializes state with bool accepted = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | bool executed = false; | Assignment / declaration | Sets or initializes state with bool executed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | using WrapperBackend = | Type, namespace or function declaration | Introduces using WrapperBackend =. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 110 | std::function&lt; | Statement / continuation | Contributes std::function&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | bool( | Call, signature or argument list | Uses bool in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | bool |
| 112 | const WrapperOperationRequest& request, | Statement / continuation | Contributes const WrapperOperationRequest& request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | &gt;; | Statement / continuation | Contributes &gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | class BoosterT2Wrapper | Type, namespace or function declaration | Introduces class BoosterT2Wrapper. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 119 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | BoosterT2Wrapper(); | Call, signature or argument list | Uses BoosterT2Wrapper in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2Wrapper |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | bool Initialize( | Call, signature or argument list | Uses Initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Initialize |
| 127 | const std::string& backend_name = "unbound" | Assignment / declaration | Sets or initializes state with const std::string& backend_name = "unbound". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | bool SetExecutionEnabled( | Call, signature or argument list | Uses SetExecutionEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SetExecutionEnabled |
| 132 | bool enabled | Statement / continuation | Contributes bool enabled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | bool ExecutionEnabled() const; | Call, signature or argument list | Uses ExecutionEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExecutionEnabled |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | bool SetApplicationState( | Call, signature or argument list | Uses SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SetApplicationState |
| 140 | ApplicationState state, | Statement / continuation | Contributes ApplicationState state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | const std::string& reason = "" | Assignment / declaration | Sets or initializes state with const std::string& reason = "". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 142 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | ApplicationState ApplicationStateValue() const; | Call, signature or argument list | Uses ApplicationStateValue in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateValue |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | void SetCapabilities( | Call, signature or argument list | Uses SetCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SetCapabilities |
| 149 | const WrapperCapabilities& capabilities | Statement / continuation | Contributes const WrapperCapabilities& capabilities to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | const WrapperCapabilities& | Statement / continuation | Contributes const WrapperCapabilities& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | Capabilities() const; | Call, signature or argument list | Uses Capabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Capabilities |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | void SetBackend( | Call, signature or argument list | Uses SetBackend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SetBackend |
| 158 | WrapperOperation operation, | Statement / continuation | Contributes WrapperOperation operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | WrapperBackend backend | Statement / continuation | Contributes WrapperBackend backend to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | WrapperOperationResult Request( | Call, signature or argument list | Uses Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Request |
| 164 | const WrapperOperationRequest& request | Statement / continuation | Contributes const WrapperOperationRequest& request to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | WrapperStatusSnapshot Status() const; | Call, signature or argument list | Uses Status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Status |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | const std::vector&lt;WrapperOperationResult&gt;& | Statement / continuation | Contributes const std::vector&lt;WrapperOperationResult&gt;& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | History() const; | Call, signature or argument list | Uses History in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | History |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | bool Initialized() const; | Call, signature or argument list | Uses Initialized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Initialized |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | const std::string& | Statement / continuation | Contributes const std::string& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | BackendName() const; | Call, signature or argument list | Uses BackendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BackendName |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | static const char* | Statement / continuation | Contributes static const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | OperationName( | Call, signature or argument list | Uses OperationName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OperationName |
| 184 | WrapperOperation operation | Statement / continuation | Contributes WrapperOperation operation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | static const char* | Statement / continuation | Contributes static const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | ResultCodeName( | Call, signature or argument list | Uses ResultCodeName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ResultCodeName |
| 190 | WrapperResultCode code | Statement / continuation | Contributes WrapperResultCode code to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | bool CapabilityAvailable( | Call, signature or argument list | Uses CapabilityAvailable in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CapabilityAvailable |
| 197 | WrapperOperation operation | Statement / continuation | Contributes WrapperOperation operation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | ) const; | Statement / continuation | Contributes ) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | WrapperBackend* | Statement / continuation | Contributes WrapperBackend* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | BackendFor( | Call, signature or argument list | Uses BackendFor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BackendFor |
| 203 | WrapperOperation operation | Statement / continuation | Contributes WrapperOperation operation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | WrapperOperationResult MakeResult( | Call, signature or argument list | Uses MakeResult in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MakeResult |
| 208 | WrapperOperation operation, | Statement / continuation | Contributes WrapperOperation operation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | WrapperResultCode code, | Statement / continuation | Contributes WrapperResultCode code, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | bool accepted, | Statement / continuation | Contributes bool accepted, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | bool executed, | Statement / continuation | Contributes bool executed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | const std::string& reason | Statement / continuation | Contributes const std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | bool initialized_ = false; | Assignment / declaration | Sets or initializes state with bool initialized_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | bool execution_enabled_ = false; | Assignment / declaration | Sets or initializes state with bool execution_enabled_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | std::string backend_name_ = | Statement / continuation | Contributes std::string backend_name_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | "unbound"; | Statement / continuation | Contributes "unbound"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | WrapperCapabilities capabilities_; | Statement / continuation | Contributes WrapperCapabilities capabilities_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | ApplicationStateMachine | Statement / continuation | Contributes ApplicationStateMachine to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | application_state_machine_; | Statement / continuation | Contributes application_state_machine_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | WrapperBackend stop_backend_; | Statement / continuation | Contributes WrapperBackend stop_backend_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | WrapperBackend posture_backend_; | Statement / continuation | Contributes WrapperBackend posture_backend_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | WrapperBackend locomotion_backend_; | Statement / continuation | Contributes WrapperBackend locomotion_backend_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | WrapperBackend builtin_action_backend_; | Statement / continuation | Contributes WrapperBackend builtin_action_backend_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | WrapperBackend head_backend_; | Statement / continuation | Contributes WrapperBackend head_backend_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | WrapperBackend gripper_backend_; | Statement / continuation | Contributes WrapperBackend gripper_backend_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | WrapperBackend dexterous_hand_backend_; | Statement / continuation | Contributes WrapperBackend dexterous_hand_backend_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | std::uint64_t operation_sequence_ = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t operation_sequence_ = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | std::vector&lt;WrapperOperationResult&gt; | Statement / continuation | Contributes std::vector&lt;WrapperOperationResult&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | history_; | Statement / continuation | Contributes history_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f642e0f782461a"></a>

#### 10.789 Booster_T2/include/booster_t2/booster_t2_wrapper_formatter.hpp

- Package and format — · cpp · mode depends on caller. 35 lines.
- Role booster t2 wrapper formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/booster_t2_wrapper.hpp](#f-3993faa9c5616f).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp](part_014.md#f-8c3387c2814f12), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](part_014.md#f-281eb044a9596a), [Booster_T2/src/core/booster_t2_wrapper_formatter.cpp](part_078.md#f-e79ecffcb051fe), [Booster_T2/tests/test_booster_t2_wrapper.cpp](part_082.md#f-efa2f76b9bd314), [Booster_T2/tools/booster_wrapper_status.cpp](part_088.md#f-c3854ae7f5a03e).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/booster_t2_wrapper.hpp"
    6  
    7  
    8  namespace booster_t2
    9  {
   10  
   11  
   12  class BoosterT2WrapperFormatter
   13  {
   14  
   15  public:
   16  
   17      static std::string FormatStatus(
   18          const WrapperStatusSnapshot& status
   19      );
   20  
   21  
   22      static std::string FormatCapabilities(
   23          const WrapperCapabilities& capabilities
   24      );
   25  
   26  
   27      static std::string FormatResult(
   28          const WrapperOperationResult& result
   29      );
   30  
   31  
   32  };
   33  
   34  
   35  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/booster_t2_wrapper.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | class BoosterT2WrapperFormatter | Type, namespace or function declaration | Introduces class BoosterT2WrapperFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | static std::string FormatStatus( | Call, signature or argument list | Uses FormatStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatStatus |
| 18 | const WrapperStatusSnapshot& status | Statement / continuation | Contributes const WrapperStatusSnapshot& status to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | static std::string FormatCapabilities( | Call, signature or argument list | Uses FormatCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatCapabilities |
| 23 | const WrapperCapabilities& capabilities | Statement / continuation | Contributes const WrapperCapabilities& capabilities to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | static std::string FormatResult( | Call, signature or argument list | Uses FormatResult in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatResult |
| 28 | const WrapperOperationResult& result | Statement / continuation | Contributes const WrapperOperationResult& result to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-469d02cffc841e"></a>

#### 10.790 Booster_T2/include/booster_t2/builtin_action.hpp

- Package and format — · cpp · mode depends on caller. 62 lines.
- Role builtin action — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/builtin_action_controller.hpp](#f-088d2cd83525d9), [Booster_T2/include/booster_t2/builtin_action_formatter.hpp](#f-7d66c2d83c3f25), [Booster_T2/include/booster_t2/builtin_action_gate.hpp](#f-1b20d6874bbb56), [Booster_T2/include/booster_t2/builtin_action_service.hpp](#f-1b9ec43d2fd040), [Booster_T2/include/booster_t2/builtin_action_store.hpp](#f-73941afd3bb083), [Booster_T2/src/core/builtin_action.cpp](part_078.md#f-86530f3120a72a).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class BuiltinActionType
    9  {
   10      NONE = 0,
   11      WAVE_HAND,
   12      HANDSHAKE,
   13      HAND_ON_CHEST_GREETING,
   14      BOW_AND_ARROW,
   15      CHARLESTON_DANCE
   16  };
   17  
   18  enum class BuiltinActionStatus
   19  {
   20      UNKNOWN = 0,
   21      READY,
   22      BLOCKED,
   23      SUCCESS,
   24      SERVICE_UNAVAILABLE,
   25      RPC_ERROR,
   26      NOT_IMPLEMENTED
   27  };
   28  
   29  const char* builtinActionTypeToString(
   30      BuiltinActionType type);
   31  
   32  const char* builtinActionStatusToString(
   33      BuiltinActionStatus status);
   34  
   35  struct BuiltinActionRequest
   36  {
   37      BuiltinActionType type =
   38          BuiltinActionType::NONE;
   39  
   40      bool enable_hardware = false;
   41      bool enable_commands = false;
   42      bool explicit_execute = false;
   43  };
   44  
   45  struct BuiltinActionResult
   46  {
   47      BuiltinActionType type =
   48          BuiltinActionType::NONE;
   49  
   50      BuiltinActionStatus status =
   51          BuiltinActionStatus::UNKNOWN;
   52  
   53      bool authorized = false;
   54      bool sent = false;
   55  
   56      int32_t rpc_code = 0;
   57  
   58      std::string backend;
   59      std::string message;
   60  };
   61  
   62  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | enum class BuiltinActionType | Type, namespace or function declaration | Introduces enum class BuiltinActionType. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | NONE = 0, | Assignment / declaration | Sets or initializes state with NONE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | WAVE_HAND, | Statement / continuation | Contributes WAVE_HAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | HANDSHAKE, | Statement / continuation | Contributes HANDSHAKE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | HAND_ON_CHEST_GREETING, | Statement / continuation | Contributes HAND_ON_CHEST_GREETING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | BOW_AND_ARROW, | Statement / continuation | Contributes BOW_AND_ARROW, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | CHARLESTON_DANCE | Statement / continuation | Contributes CHARLESTON_DANCE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | enum class BuiltinActionStatus | Type, namespace or function declaration | Introduces enum class BuiltinActionStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | READY, | Statement / continuation | Contributes READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | BLOCKED, | Statement / continuation | Contributes BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | SUCCESS, | Statement / continuation | Contributes SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | RPC_ERROR, | Statement / continuation | Contributes RPC_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | NOT_IMPLEMENTED | Statement / continuation | Contributes NOT_IMPLEMENTED to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | const char* builtinActionTypeToString( | Call, signature or argument list | Uses builtinActionTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builtinActionTypeToString |
| 30 | BuiltinActionType type); | Statement / continuation | Contributes BuiltinActionType type); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | const char* builtinActionStatusToString( | Call, signature or argument list | Uses builtinActionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builtinActionStatusToString |
| 33 | BuiltinActionStatus status); | Statement / continuation | Contributes BuiltinActionStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | struct BuiltinActionRequest | Type, namespace or function declaration | Introduces struct BuiltinActionRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | BuiltinActionType type = | Statement / continuation | Contributes BuiltinActionType type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | BuiltinActionType::NONE; | Statement / continuation | Contributes BuiltinActionType::NONE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | struct BuiltinActionResult | Type, namespace or function declaration | Introduces struct BuiltinActionResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | BuiltinActionType type = | Statement / continuation | Contributes BuiltinActionType type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | BuiltinActionType::NONE; | Statement / continuation | Contributes BuiltinActionType::NONE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | BuiltinActionStatus status = | Statement / continuation | Contributes BuiltinActionStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | BuiltinActionStatus::UNKNOWN; | Statement / continuation | Contributes BuiltinActionStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | bool authorized = false; | Assignment / declaration | Sets or initializes state with bool authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | bool sent = false; | Assignment / declaration | Sets or initializes state with bool sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | int32_t rpc_code = 0; | Assignment / declaration | Sets or initializes state with int32_t rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-088d2cd83525d9"></a>

#### 10.791 Booster_T2/include/booster_t2/builtin_action_controller.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role builtin action controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/builtin_action.hpp](#f-469d02cffc841e).
- Referenced by [Booster_T2/include/booster_t2/builtin_action_service.hpp](#f-1b9ec43d2fd040), [Booster_T2/include/booster_t2/mock_builtin_action_controller.hpp](#f-fca04a407e59f9).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/builtin_action.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class BuiltinActionController
    8  {
    9  public:
   10      virtual ~BuiltinActionController() = default;
   11  
   12      virtual BuiltinActionResult execute(
   13          const BuiltinActionRequest& request) = 0;
   14  };
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/builtin_action.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class BuiltinActionController | Type, namespace or function declaration | Introduces class BuiltinActionController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~BuiltinActionController() = default; | Assignment / declaration | Sets or initializes state with virtual ~BuiltinActionController() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual BuiltinActionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 13 | const BuiltinActionRequest& request) = 0; | Assignment / declaration | Sets or initializes state with const BuiltinActionRequest& request) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7d66c2d83c3f25"></a>

#### 10.792 Booster_T2/include/booster_t2/builtin_action_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role builtin action formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/builtin_action.hpp](#f-469d02cffc841e).
- Referenced by [Booster_T2/src/core/builtin_action_formatter.cpp](part_078.md#f-3683ddd9c6a350), [Booster_T2/tests/test_builtin_action.cpp](part_082.md#f-b9cfb4de96fa28), [Booster_T2/tools/booster_builtin_action.cpp](part_085.md#f-2071fabbbebfca).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/builtin_action.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class BuiltinActionFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const BuiltinActionResult& result) const;
   14  
   15      std::string toJson(
   16          const BuiltinActionResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/builtin_action.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class BuiltinActionFormatter | Type, namespace or function declaration | Introduces class BuiltinActionFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const BuiltinActionResult& result) const; | Statement / continuation | Contributes const BuiltinActionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const BuiltinActionResult& result) const; | Statement / continuation | Contributes const BuiltinActionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1b20d6874bbb56"></a>

#### 10.793 Booster_T2/include/booster_t2/builtin_action_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role builtin action gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/builtin_action.hpp](#f-469d02cffc841e).
- Referenced by [Booster_T2/src/core/builtin_action_gate.cpp](part_078.md#f-271e29b61cfdb9), [Booster_T2/src/core/mock_builtin_action_controller.cpp](part_080.md#f-7084fef3269e4a), [Booster_T2/tests/test_builtin_action.cpp](part_082.md#f-b9cfb4de96fa28).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/builtin_action.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class BuiltinActionGate
    8  {
    9  public:
   10      bool authorize(
   11          const BuiltinActionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/builtin_action.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class BuiltinActionGate | Type, namespace or function declaration | Introduces class BuiltinActionGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool authorize( | Call, signature or argument list | Uses authorize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | authorize |
| 11 | const BuiltinActionRequest& request) const; | Statement / continuation | Contributes const BuiltinActionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1b9ec43d2fd040"></a>

#### 10.794 Booster_T2/include/booster_t2/builtin_action_service.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role builtin action service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/builtin_action.hpp](#f-469d02cffc841e), [Booster_T2/include/booster_t2/builtin_action_controller.hpp](#f-088d2cd83525d9).
- Referenced by [Booster_T2/src/core/builtin_action_service.cpp](part_078.md#f-6e849246cf0e4f), [Booster_T2/tests/test_builtin_action.cpp](part_082.md#f-b9cfb4de96fa28), [Booster_T2/tools/booster_builtin_action.cpp](part_085.md#f-2071fabbbebfca).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/builtin_action.hpp"
    4  #include "booster_t2/builtin_action_controller.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  class BuiltinActionService
    9  {
   10  public:
   11      BuiltinActionResult execute(
   12          BuiltinActionController& controller,
   13          const BuiltinActionRequest& request) const;
   14  };
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/builtin_action.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/builtin_action_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | class BuiltinActionService | Type, namespace or function declaration | Introduces class BuiltinActionService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | BuiltinActionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 12 | BuiltinActionController& controller, | Statement / continuation | Contributes BuiltinActionController& controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | const BuiltinActionRequest& request) const; | Statement / continuation | Contributes const BuiltinActionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-73941afd3bb083"></a>

#### 10.795 Booster_T2/include/booster_t2/builtin_action_store.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role builtin action store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/builtin_action.hpp](#f-469d02cffc841e).
- Referenced by [Booster_T2/src/core/builtin_action_store.cpp](part_078.md#f-aad9a742eda6d8), [Booster_T2/tests/test_builtin_action.cpp](part_082.md#f-b9cfb4de96fa28).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/builtin_action.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class BuiltinActionStore
   10  {
   11  public:
   12      void update(
   13          const BuiltinActionResult& result);
   14  
   15      BuiltinActionResult snapshot() const;
   16  
   17  private:
   18      mutable std::mutex mutex_;
   19      BuiltinActionResult result_;
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/builtin_action.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class BuiltinActionStore | Type, namespace or function declaration | Introduces class BuiltinActionStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const BuiltinActionResult& result); | Statement / continuation | Contributes const BuiltinActionResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | BuiltinActionResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | BuiltinActionResult result_; | Statement / continuation | Contributes BuiltinActionResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f01c51cf8e01af"></a>

#### 10.796 Booster_T2/include/booster_t2/command_interface.hpp

- Package and format — · cpp · mode depends on caller. 20 lines.
- Role command interface — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/application.hpp](part_074.md#f-c5b00b3181e157), [Booster_T2/include/booster_t2/booster_sdk_robot.hpp](#f-b37410d3f4cd2b), [Booster_T2/include/booster_t2/mock_robot.hpp](part_076.md#f-4cd4ad8c36087e).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  namespace booster_t2 {
    4  
    5  class CommandInterface
    6  {
    7  public:
    8      virtual ~CommandInterface() = default;
    9  
   10      virtual bool commandsEnabled() const = 0;
   11  
   12      virtual bool stop() = 0;
   13  
   14      virtual bool move(
   15          double vx,
   16          double vy,
   17          double vyaw) = 0;
   18  };
   19  
   20  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | class CommandInterface | Type, namespace or function declaration | Introduces class CommandInterface. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | virtual ~CommandInterface() = default; | Assignment / declaration | Sets or initializes state with virtual ~CommandInterface() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | virtual bool commandsEnabled() const = 0; | Assignment / declaration | Sets or initializes state with virtual bool commandsEnabled() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual bool stop() = 0; | Assignment / declaration | Sets or initializes state with virtual bool stop() = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | virtual bool move( | Call, signature or argument list | Uses move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move |
| 15 | double vx, | Statement / continuation | Contributes double vx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | double vy, | Statement / continuation | Contributes double vy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | double vyaw) = 0; | Assignment / declaration | Sets or initializes state with double vyaw) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5bd36cbef09891"></a>

#### 10.797 Booster_T2/include/booster_t2/config_loader.hpp

- Package and format — · cpp · mode depends on caller. 27 lines.
- Role config loader — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/profile.hpp](part_076.md#f-b47343b10b66b1).
- Referenced by [Booster_T2/src/core/config_loader.cpp](part_078.md#f-7a6aee6e967e90), [Booster_T2/tests/test_application_factory.cpp](part_082.md#f-3fadc2db05a27d), [Booster_T2/tests/test_config_loader.cpp](part_082.md#f-82bd60d7009e77), [Booster_T2/tools/booster_app.cpp](part_085.md#f-bec2c6847b67cd), [Booster_T2/tools/booster_discover.cpp](part_085.md#f-3e469612b44c8a), [Booster_T2/tools/booster_profile.cpp](part_086.md#f-c854ccc69fae43).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/profile.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ConfigLoader
   10  {
   11  public:
   12      bool load(
   13          const std::string& path,
   14          StartupProfile profile,
   15          ProfileConfig& result,
   16          std::string& error) const;
   17  
   18  private:
   19      static std::string trim(
   20          const std::string& value);
   21  
   22      static bool parseBool(
   23          const std::string& value,
   24          bool& result);
   25  };
   26  
   27  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ConfigLoader | Type, namespace or function declaration | Introduces class ConfigLoader. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | bool load( | Call, signature or argument list | Uses load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | load |
| 13 | const std::string& path, | Statement / continuation | Contributes const std::string& path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | StartupProfile profile, | Statement / continuation | Contributes StartupProfile profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ProfileConfig& result, | Statement / continuation | Contributes ProfileConfig& result, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | std::string& error) const; | Statement / continuation | Contributes std::string& error) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | static std::string trim( | Call, signature or argument list | Uses trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trim |
| 20 | const std::string& value); | Statement / continuation | Contributes const std::string& value); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | static bool parseBool( | Call, signature or argument list | Uses parseBool in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | parseBool |
| 23 | const std::string& value, | Statement / continuation | Contributes const std::string& value, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | bool& result); | Statement / continuation | Contributes bool& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-bde38354c9eeba"></a>

#### 10.798 Booster_T2/include/booster_t2/dexterous_hand.hpp

- Package and format — · cpp · mode depends on caller. 102 lines.
- Role dexterous hand — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/dexterous_hand_controller.hpp](#f-49bfabaa65d36f), [Booster_T2/include/booster_t2/dexterous_hand_formatter.hpp](#f-37e65d90f1263a), [Booster_T2/include/booster_t2/dexterous_hand_gate.hpp](#f-7a21853faf3286), [Booster_T2/include/booster_t2/dexterous_hand_store.hpp](#f-4b2d9fa7331b34), [Booster_T2/include/booster_t2/dexterous_hand_validator.hpp](#f-e0e7299f408b57), [Booster_T2/src/core/dexterous_hand.cpp](part_078.md#f-7920da17eb2ec7).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  #include <vector>
    6  
    7  namespace booster_t2 {
    8  
    9  enum class DexterousSide
   10  {
   11      LEFT = 0,
   12      RIGHT = 1
   13  };
   14  
   15  enum class DexterousHandType
   16  {
   17      INSPIRE = 0,
   18      INSPIRE_TOUCH = 2,
   19      REVO = 3,
   20      UNKNOWN = -1
   21  };
   22  
   23  enum class DexterousStatus
   24  {
   25      UNKNOWN = 0,
   26      READY,
   27      BLOCKED,
   28      SUCCESS,
   29      INVALID_AXIS_COUNT,
   30      INVALID_SEQUENCE,
   31      INVALID_ANGLE,
   32      SERVICE_UNAVAILABLE,
   33      HARDWARE_UNAVAILABLE,
   34      HAND_TYPE_UNVERIFIED,
   35      DAMPING_MODE,
   36      RPC_ERROR
   37  };
   38  
   39  struct DexterousAxisCommand
   40  {
   41      int32_t seq = 0;
   42      int32_t angle = 350;
   43      int32_t force = 400;
   44      int32_t speed = 800;
   45  };
   46  
   47  struct DexterousCommand
   48  {
   49      DexterousSide side = DexterousSide::RIGHT;
   50  
   51      DexterousHandType hand_type =
   52          DexterousHandType::INSPIRE;
   53  
   54      std::vector<DexterousAxisCommand> axes;
   55  };
   56  
   57  struct DexterousRequest
   58  {
   59      DexterousCommand command;
   60  
   61      bool hardware_enabled = false;
   62      bool commands_enabled = false;
   63      bool explicit_execute = false;
   64  
   65      bool service_available = false;
   66  
   67      bool hand_catalog_available = false;
   68      bool compatible_hand_confirmed = false;
   69  
   70      bool mode_query_valid = false;
   71      bool damping_mode = true;
   72  };
   73  
   74  struct DexterousResult
   75  {
   76      DexterousStatus status =
   77          DexterousStatus::UNKNOWN;
   78  
   79      bool authorized = false;
   80      bool sent = false;
   81  
   82      int32_t rpc_code = 0;
   83  
   84      DexterousCommand command;
   85  
   86      std::string backend;
   87      std::string reason;
   88  };
   89  
   90  const char* dexterousSideToString(
   91      DexterousSide side);
   92  
   93  const char* dexterousHandTypeToString(
   94      DexterousHandType type);
   95  
   96  const char* dexterousStatusToString(
   97      DexterousStatus status);
   98  
   99  DexterousCommand makeOfficialInspireGraspProfile(
  100      DexterousSide side);
  101  
  102  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | enum class DexterousSide | Type, namespace or function declaration | Introduces enum class DexterousSide. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | LEFT = 0, | Assignment / declaration | Sets or initializes state with LEFT = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | RIGHT = 1 | Assignment / declaration | Sets or initializes state with RIGHT = 1. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | enum class DexterousHandType | Type, namespace or function declaration | Introduces enum class DexterousHandType. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | INSPIRE = 0, | Assignment / declaration | Sets or initializes state with INSPIRE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | INSPIRE_TOUCH = 2, | Assignment / declaration | Sets or initializes state with INSPIRE_TOUCH = 2,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | REVO = 3, | Assignment / declaration | Sets or initializes state with REVO = 3,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | UNKNOWN = -1 | Assignment / declaration | Sets or initializes state with UNKNOWN = -1. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | enum class DexterousStatus | Type, namespace or function declaration | Introduces enum class DexterousStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | READY, | Statement / continuation | Contributes READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | BLOCKED, | Statement / continuation | Contributes BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | SUCCESS, | Statement / continuation | Contributes SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | INVALID_AXIS_COUNT, | Statement / continuation | Contributes INVALID_AXIS_COUNT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | INVALID_SEQUENCE, | Statement / continuation | Contributes INVALID_SEQUENCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | INVALID_ANGLE, | Statement / continuation | Contributes INVALID_ANGLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | HARDWARE_UNAVAILABLE, | Statement / continuation | Contributes HARDWARE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | HAND_TYPE_UNVERIFIED, | Statement / continuation | Contributes HAND_TYPE_UNVERIFIED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | DAMPING_MODE, | Statement / continuation | Contributes DAMPING_MODE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | RPC_ERROR | Statement / continuation | Contributes RPC_ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | struct DexterousAxisCommand | Type, namespace or function declaration | Introduces struct DexterousAxisCommand. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | int32_t seq = 0; | Assignment / declaration | Sets or initializes state with int32_t seq = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | int32_t angle = 350; | Assignment / declaration | Sets or initializes state with int32_t angle = 350;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | int32_t force = 400; | Assignment / declaration | Sets or initializes state with int32_t force = 400;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | int32_t speed = 800; | Assignment / declaration | Sets or initializes state with int32_t speed = 800;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | struct DexterousCommand | Type, namespace or function declaration | Introduces struct DexterousCommand. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | DexterousSide side = DexterousSide::RIGHT; | Assignment / declaration | Sets or initializes state with DexterousSide side = DexterousSide::RIGHT;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | DexterousHandType hand_type = | Statement / continuation | Contributes DexterousHandType hand_type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | DexterousHandType::INSPIRE; | Statement / continuation | Contributes DexterousHandType::INSPIRE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | std::vector&lt;DexterousAxisCommand&gt; axes; | Statement / continuation | Contributes std::vector&lt;DexterousAxisCommand&gt; axes; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | struct DexterousRequest | Type, namespace or function declaration | Introduces struct DexterousRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | DexterousCommand command; | Statement / continuation | Contributes DexterousCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | bool hardware_enabled = false; | Assignment / declaration | Sets or initializes state with bool hardware_enabled = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | bool commands_enabled = false; | Assignment / declaration | Sets or initializes state with bool commands_enabled = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | bool service_available = false; | Assignment / declaration | Sets or initializes state with bool service_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | bool hand_catalog_available = false; | Assignment / declaration | Sets or initializes state with bool hand_catalog_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | bool compatible_hand_confirmed = false; | Assignment / declaration | Sets or initializes state with bool compatible_hand_confirmed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | bool mode_query_valid = false; | Assignment / declaration | Sets or initializes state with bool mode_query_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | bool damping_mode = true; | Assignment / declaration | Sets or initializes state with bool damping_mode = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | struct DexterousResult | Type, namespace or function declaration | Introduces struct DexterousResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | DexterousStatus status = | Statement / continuation | Contributes DexterousStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | DexterousStatus::UNKNOWN; | Statement / continuation | Contributes DexterousStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | bool authorized = false; | Assignment / declaration | Sets or initializes state with bool authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | bool sent = false; | Assignment / declaration | Sets or initializes state with bool sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | int32_t rpc_code = 0; | Assignment / declaration | Sets or initializes state with int32_t rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | DexterousCommand command; | Statement / continuation | Contributes DexterousCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | const char* dexterousSideToString( | Call, signature or argument list | Uses dexterousSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousSideToString |
| 91 | DexterousSide side); | Statement / continuation | Contributes DexterousSide side); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | const char* dexterousHandTypeToString( | Call, signature or argument list | Uses dexterousHandTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousHandTypeToString |
| 94 | DexterousHandType type); | Statement / continuation | Contributes DexterousHandType type); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | const char* dexterousStatusToString( | Call, signature or argument list | Uses dexterousStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | dexterousStatusToString |
| 97 | DexterousStatus status); | Statement / continuation | Contributes DexterousStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | DexterousCommand makeOfficialInspireGraspProfile( | Call, signature or argument list | Uses makeOfficialInspireGraspProfile in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeOfficialInspireGraspProfile |
| 100 | DexterousSide side); | Statement / continuation | Contributes DexterousSide side); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-49bfabaa65d36f"></a>

#### 10.799 Booster_T2/include/booster_t2/dexterous_hand_controller.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role dexterous hand controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/dexterous_hand.hpp](#f-bde38354c9eeba).
- Referenced by [Booster_T2/include/booster_t2/dexterous_hand_service.hpp](#f-a3770a818da147), [Booster_T2/include/booster_t2/mock_dexterous_hand_controller.hpp](#f-91e8d58bde12ab).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/dexterous_hand.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class DexterousHandController
    8  {
    9  public:
   10      virtual ~DexterousHandController() = default;
   11  
   12      virtual DexterousResult execute(
   13          const DexterousRequest& request) = 0;
   14  };
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/dexterous_hand.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class DexterousHandController | Type, namespace or function declaration | Introduces class DexterousHandController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~DexterousHandController() = default; | Assignment / declaration | Sets or initializes state with virtual ~DexterousHandController() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual DexterousResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 13 | const DexterousRequest& request) = 0; | Assignment / declaration | Sets or initializes state with const DexterousRequest& request) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-37e65d90f1263a"></a>

#### 10.800 Booster_T2/include/booster_t2/dexterous_hand_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role dexterous hand formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/dexterous_hand.hpp](#f-bde38354c9eeba).
- Referenced by [Booster_T2/src/core/dexterous_hand_formatter.cpp](part_078.md#f-bd814bd10ba18b), [Booster_T2/tests/test_dexterous_hand.cpp](part_082.md#f-bbb284064b9f44), [Booster_T2/tools/booster_dexterous_hand.cpp](part_085.md#f-1f068066658173).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/dexterous_hand.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class DexterousHandFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const DexterousResult& result) const;
   14  
   15      std::string toJson(
   16          const DexterousResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/dexterous_hand.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class DexterousHandFormatter | Type, namespace or function declaration | Introduces class DexterousHandFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const DexterousResult& result) const; | Statement / continuation | Contributes const DexterousResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const DexterousResult& result) const; | Statement / continuation | Contributes const DexterousResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7a21853faf3286"></a>

#### 10.801 Booster_T2/include/booster_t2/dexterous_hand_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role dexterous hand gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/dexterous_hand.hpp](#f-bde38354c9eeba).
- Referenced by [Booster_T2/src/core/dexterous_hand_gate.cpp](part_078.md#f-2d47d8c35a72d1), [Booster_T2/src/core/mock_dexterous_hand_controller.cpp](part_080.md#f-ec853fd10ee1b1).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/dexterous_hand.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class DexterousHandGate
    8  {
    9  public:
   10      DexterousStatus evaluate(
   11          const DexterousRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/dexterous_hand.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class DexterousHandGate | Type, namespace or function declaration | Introduces class DexterousHandGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | DexterousStatus evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 11 | const DexterousRequest& request) const; | Statement / continuation | Contributes const DexterousRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a3770a818da147"></a>

#### 10.802 Booster_T2/include/booster_t2/dexterous_hand_service.hpp

- Package and format — · cpp · mode depends on caller. 15 lines.
- Role dexterous hand service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/dexterous_hand_controller.hpp](#f-49bfabaa65d36f).
- Referenced by [Booster_T2/src/core/dexterous_hand_service.cpp](part_078.md#f-00ebe45b488b16), [Booster_T2/tests/test_dexterous_hand.cpp](part_082.md#f-bbb284064b9f44), [Booster_T2/tools/booster_dexterous_hand.cpp](part_085.md#f-1f068066658173).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/dexterous_hand_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class DexterousHandService
    8  {
    9  public:
   10      DexterousResult execute(
   11          DexterousHandController& controller,
   12          const DexterousRequest& request) const;
   13  };
   14  
   15  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/dexterous_hand_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class DexterousHandService | Type, namespace or function declaration | Introduces class DexterousHandService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | DexterousResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 11 | DexterousHandController& controller, | Statement / continuation | Contributes DexterousHandController& controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | const DexterousRequest& request) const; | Statement / continuation | Contributes const DexterousRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4b2d9fa7331b34"></a>

#### 10.803 Booster_T2/include/booster_t2/dexterous_hand_store.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role dexterous hand store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/dexterous_hand.hpp](#f-bde38354c9eeba).
- Referenced by [Booster_T2/src/core/dexterous_hand_store.cpp](part_078.md#f-78820a701b8ebe), [Booster_T2/tests/test_dexterous_hand.cpp](part_082.md#f-bbb284064b9f44).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/dexterous_hand.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class DexterousHandStore
   10  {
   11  public:
   12      void update(
   13          const DexterousResult& result);
   14  
   15      DexterousResult snapshot() const;
   16  
   17  private:
   18      mutable std::mutex mutex_;
   19      DexterousResult result_;
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/dexterous_hand.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class DexterousHandStore | Type, namespace or function declaration | Introduces class DexterousHandStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const DexterousResult& result); | Statement / continuation | Contributes const DexterousResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | DexterousResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | DexterousResult result_; | Statement / continuation | Contributes DexterousResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e0e7299f408b57"></a>

#### 10.804 Booster_T2/include/booster_t2/dexterous_hand_validator.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role dexterous hand validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/dexterous_hand.hpp](#f-bde38354c9eeba).
- Referenced by [Booster_T2/src/core/dexterous_hand_gate.cpp](part_078.md#f-2d47d8c35a72d1), [Booster_T2/src/core/dexterous_hand_validator.cpp](part_078.md#f-98eeeaa0798c50), [Booster_T2/tests/test_dexterous_hand.cpp](part_082.md#f-bbb284064b9f44).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/dexterous_hand.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class DexterousHandValidator
    8  {
    9  public:
   10      DexterousStatus validate(
   11          const DexterousCommand& command) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/dexterous_hand.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class DexterousHandValidator | Type, namespace or function declaration | Introduces class DexterousHandValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | DexterousStatus validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 11 | const DexterousCommand& command) const; | Statement / continuation | Contributes const DexterousCommand& command) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-40c10200704f03"></a>

#### 10.805 Booster_T2/include/booster_t2/diagnostics.hpp

- Package and format — · cpp · mode depends on caller. 51 lines.
- Role diagnostics — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/robot_state.hpp](part_076.md#f-59f754e70455c5), [Booster_T2/include/booster_t2/state_health.hpp](part_076.md#f-de8a23f8c59e11).
- Referenced by [Booster_T2/src/core/diagnostics.cpp](part_078.md#f-0bbe101d3c7f53), [Booster_T2/tests/test_diagnostics.cpp](part_082.md#f-f930264d5b0e58), [Booster_T2/tools/booster_diagnostics.cpp](part_085.md#f-96a6f25f8bd78c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  #include "booster_t2/robot_state.hpp"
    7  #include "booster_t2/state_health.hpp"
    8  
    9  namespace booster_t2 {
   10  
   11  struct DiagnosticsSnapshot
   12  {
   13      uint64_t timestamp_ns = 0;
   14  
   15      bool connected = false;
   16  
   17      std::string mode;
   18      std::string robot_status;
   19  
   20      std::string overall_health;
   21  
   22      std::string imu_health;
   23      std::string battery_health;
   24      std::string odometry_health;
   25      std::string fall_health;
   26      std::string remote_health;
   27      std::string joints_health;
   28  
   29      std::size_t joint_count = 0;
   30  
   31      double battery_percentage = 0.0;
   32  
   33      bool fallen = false;
   34  };
   35  
   36  class DiagnosticsBuilder
   37  {
   38  public:
   39      DiagnosticsSnapshot build(
   40          const RobotState& state,
   41          const RobotHealth& health,
   42          uint64_t now_ns) const;
   43  
   44      std::string toText(
   45          const DiagnosticsSnapshot& snapshot) const;
   46  
   47      std::string toJson(
   48          const DiagnosticsSnapshot& snapshot) const;
   49  };
   50  
   51  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/robot_state.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/state_health.hpp" | Preprocessor directive | Applies #include "booster_t2/state_health.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | struct DiagnosticsSnapshot | Type, namespace or function declaration | Introduces struct DiagnosticsSnapshot. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | std::string mode; | Statement / continuation | Contributes std::string mode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | std::string robot_status; | Statement / continuation | Contributes std::string robot_status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | std::string overall_health; | Statement / continuation | Contributes std::string overall_health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | std::string imu_health; | Statement / continuation | Contributes std::string imu_health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | std::string battery_health; | Statement / continuation | Contributes std::string battery_health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | std::string odometry_health; | Statement / continuation | Contributes std::string odometry_health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | std::string fall_health; | Statement / continuation | Contributes std::string fall_health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | std::string remote_health; | Statement / continuation | Contributes std::string remote_health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | std::string joints_health; | Statement / continuation | Contributes std::string joints_health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | std::size_t joint_count = 0; | Assignment / declaration | Sets or initializes state with std::size_t joint_count = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | double battery_percentage = 0.0; | Assignment / declaration | Sets or initializes state with double battery_percentage = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | bool fallen = false; | Assignment / declaration | Sets or initializes state with bool fallen = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | class DiagnosticsBuilder | Type, namespace or function declaration | Introduces class DiagnosticsBuilder. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | DiagnosticsSnapshot build( | Call, signature or argument list | Uses build in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | build |
| 40 | const RobotState& state, | Statement / continuation | Contributes const RobotState& state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | const RobotHealth& health, | Statement / continuation | Contributes const RobotHealth& health, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | uint64_t now_ns) const; | Statement / continuation | Contributes uint64_t now_ns) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 45 | const DiagnosticsSnapshot& snapshot) const; | Statement / continuation | Contributes const DiagnosticsSnapshot& snapshot) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 48 | const DiagnosticsSnapshot& snapshot) const; | Statement / continuation | Contributes const DiagnosticsSnapshot& snapshot) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a3c97b8f504bfd"></a>

#### 10.806 Booster_T2/include/booster_t2/discovery.hpp

- Package and format — · cpp · mode depends on caller. 85 lines.
- Role discovery — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/booster_discovery.hpp](#f-74ba4c9cc609d7), [Booster_T2/include/booster_t2/discovery_formatter.hpp](#f-7f161c823f2637), [Booster_T2/include/booster_t2/discovery_service.hpp](#f-d832b04501c7c8), [Booster_T2/include/booster_t2/identity_store.hpp](#f-05ce2e9f17cf2c), [Booster_T2/include/booster_t2/mock_discovery.hpp](#f-a25b2b593a8a94), [Booster_T2/src/core/discovery.cpp](part_078.md#f-16087f2b46c70c), [Booster_T2/tests/test_discovery_model.cpp](part_082.md#f-5d0fc77ef100f3).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class DiscoveryStatus
    9  {
   10      UNKNOWN = 0,
   11      FOUND,
   12      NOT_FOUND,
   13      TIMEOUT,
   14      HARDWARE_PENDING,
   15      CONFIG_ERROR,
   16      ERROR
   17  };
   18  
   19  const char* discoveryStatusToString(
   20      DiscoveryStatus status);
   21  
   22  struct RobotIdentity
   23  {
   24      std::string robot_name;
   25  
   26      std::string model;
   27  
   28      std::string serial_number;
   29  
   30      std::string software_version;
   31  
   32      std::string sdk_compatible_version;
   33  
   34      std::string network_interface;
   35  
   36      std::string robot_address;
   37  
   38      int domain_id = 0;
   39  
   40      bool valid = false;
   41  };
   42  
   43  struct DiscoveryOptions
   44  {
   45      std::string network_interface;
   46  
   47      std::string robot_name;
   48  
   49      int domain_id = 0;
   50  
   51      uint64_t timeout_ms = 3000;
   52  
   53      bool enable_hardware = false;
   54  };
   55  
   56  struct DiscoveryResult
   57  {
   58      DiscoveryStatus status =
   59          DiscoveryStatus::UNKNOWN;
   60  
   61      RobotIdentity robot;
   62  
   63      std::string backend;
   64  
   65      std::string message;
   66  
   67      uint64_t started_at_ns = 0;
   68  
   69      uint64_t finished_at_ns = 0;
   70  
   71      uint64_t duration_ns = 0;
   72  };
   73  
   74  class DiscoveryInterface
   75  {
   76  public:
   77      virtual ~DiscoveryInterface() = default;
   78  
   79      virtual DiscoveryResult discover(
   80          const DiscoveryOptions& options) = 0;
   81  
   82      virtual const char* backendName() const = 0;
   83  };
   84  
   85  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | enum class DiscoveryStatus | Type, namespace or function declaration | Introduces enum class DiscoveryStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | FOUND, | Statement / continuation | Contributes FOUND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | NOT_FOUND, | Statement / continuation | Contributes NOT_FOUND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | TIMEOUT, | Statement / continuation | Contributes TIMEOUT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | HARDWARE_PENDING, | Statement / continuation | Contributes HARDWARE_PENDING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | CONFIG_ERROR, | Statement / continuation | Contributes CONFIG_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ERROR | Statement / continuation | Contributes ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const char* discoveryStatusToString( | Call, signature or argument list | Uses discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discoveryStatusToString |
| 20 | DiscoveryStatus status); | Statement / continuation | Contributes DiscoveryStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | struct RobotIdentity | Type, namespace or function declaration | Introduces struct RobotIdentity. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | std::string robot_name; | Statement / continuation | Contributes std::string robot_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::string model; | Statement / continuation | Contributes std::string model; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | std::string serial_number; | Statement / continuation | Contributes std::string serial_number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | std::string software_version; | Statement / continuation | Contributes std::string software_version; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | std::string sdk_compatible_version; | Statement / continuation | Contributes std::string sdk_compatible_version; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | std::string network_interface; | Statement / continuation | Contributes std::string network_interface; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | std::string robot_address; | Statement / continuation | Contributes std::string robot_address; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | struct DiscoveryOptions | Type, namespace or function declaration | Introduces struct DiscoveryOptions. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | std::string network_interface; | Statement / continuation | Contributes std::string network_interface; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | std::string robot_name; | Statement / continuation | Contributes std::string robot_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | uint64_t timeout_ms = 3000; | Assignment / declaration | Sets or initializes state with uint64_t timeout_ms = 3000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | struct DiscoveryResult | Type, namespace or function declaration | Introduces struct DiscoveryResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | DiscoveryStatus status = | Statement / continuation | Contributes DiscoveryStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | DiscoveryStatus::UNKNOWN; | Statement / continuation | Contributes DiscoveryStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | RobotIdentity robot; | Statement / continuation | Contributes RobotIdentity robot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | uint64_t started_at_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t started_at_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | uint64_t finished_at_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t finished_at_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | uint64_t duration_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t duration_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | class DiscoveryInterface | Type, namespace or function declaration | Introduces class DiscoveryInterface. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | virtual ~DiscoveryInterface() = default; | Assignment / declaration | Sets or initializes state with virtual ~DiscoveryInterface() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | virtual DiscoveryResult discover( | Call, signature or argument list | Uses discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discover |
| 80 | const DiscoveryOptions& options) = 0; | Assignment / declaration | Sets or initializes state with const DiscoveryOptions& options) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | virtual const char* backendName() const = 0; | Assignment / declaration | Sets or initializes state with virtual const char* backendName() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7f161c823f2637"></a>

#### 10.807 Booster_T2/include/booster_t2/discovery_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role discovery formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/discovery.hpp](#f-a3c97b8f504bfd).
- Referenced by [Booster_T2/src/core/discovery_formatter.cpp](part_078.md#f-f62809fd617578), [Booster_T2/tests/test_discovery.cpp](part_082.md#f-581229a63b8ba9), [Booster_T2/tools/booster_discover.cpp](part_085.md#f-3e469612b44c8a).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/discovery.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class DiscoveryFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const DiscoveryResult& result) const;
   14  
   15      std::string toJson(
   16          const DiscoveryResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class DiscoveryFormatter | Type, namespace or function declaration | Introduces class DiscoveryFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const DiscoveryResult& result) const; | Statement / continuation | Contributes const DiscoveryResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const DiscoveryResult& result) const; | Statement / continuation | Contributes const DiscoveryResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d832b04501c7c8"></a>

#### 10.808 Booster_T2/include/booster_t2/discovery_service.hpp

- Package and format — · cpp · mode depends on caller. 23 lines.
- Role discovery service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/discovery.hpp](#f-a3c97b8f504bfd), [Booster_T2/include/booster_t2/profile.hpp](part_076.md#f-b47343b10b66b1).
- Referenced by [Booster_T2/src/core/discovery_service.cpp](part_078.md#f-0c5d36c1e9a90b), [Booster_T2/tests/test_discovery.cpp](part_082.md#f-581229a63b8ba9), [Booster_T2/tools/booster_discover.cpp](part_085.md#f-3e469612b44c8a).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <memory>
    4  
    5  #include "booster_t2/discovery.hpp"
    6  #include "booster_t2/profile.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  class DiscoveryService
   11  {
   12  public:
   13      DiscoveryResult discover(
   14          StartupProfile profile,
   15          const DiscoveryOptions& options) const;
   16  
   17  private:
   18      std::unique_ptr<DiscoveryInterface>
   19      createBackend(
   20          StartupProfile profile) const;
   21  };
   22  
   23  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class DiscoveryService | Type, namespace or function declaration | Introduces class DiscoveryService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | DiscoveryResult discover( | Call, signature or argument list | Uses discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discover |
| 14 | StartupProfile profile, | Statement / continuation | Contributes StartupProfile profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | const DiscoveryOptions& options) const; | Statement / continuation | Contributes const DiscoveryOptions& options) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | std::unique_ptr&lt;DiscoveryInterface&gt; | Statement / continuation | Contributes std::unique_ptr&lt;DiscoveryInterface&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | createBackend( | Call, signature or argument list | Uses createBackend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createBackend |
| 20 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ec08e15863e7b3"></a>

#### 10.809 Booster_T2/include/booster_t2/end_effector_capability.hpp

- Package and format — · cpp · mode depends on caller. 49 lines.
- Role end effector capability — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/end_effector_formatter.hpp](#f-cbbc6b172109ba), [Booster_T2/include/booster_t2/end_effector_guard.hpp](#f-f414bd5ea3e375), [Booster_T2/include/booster_t2/end_effector_service.hpp](#f-9ec96c3fe28d96), [Booster_T2/include/booster_t2/t2_end_effector_capabilities.hpp](part_076.md#f-6fe3bc6d4eab7e), [Booster_T2/src/core/end_effector_capability.cpp](part_078.md#f-6357007accfce2).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  namespace booster_t2 {
    6  
    7  enum class EndEffectorOperation
    8  {
    9      NONE = 0,
   10  
   11      SINGLE_HAND_CARTESIAN_MOVE,
   12      DUAL_HAND_CARTESIAN_MOVE,
   13      STOP_CARTESIAN_MOVE,
   14  
   15      GRIPPER_CONTROL,
   16      DEXTEROUS_HAND_CONTROL
   17  };
   18  
   19  enum class EndEffectorSupport
   20  {
   21      UNKNOWN = 0,
   22  
   23      SUPPORTED_T2,
   24      UNSUPPORTED_T2,
   25      DEFERRED_TO_SECTION_22,
   26      DEFERRED_TO_SECTION_23
   27  };
   28  
   29  struct EndEffectorCapability
   30  {
   31      EndEffectorOperation operation =
   32          EndEffectorOperation::NONE;
   33  
   34      EndEffectorSupport support =
   35          EndEffectorSupport::UNKNOWN;
   36  
   37      bool command_allowed = false;
   38  
   39      std::string sdk_method;
   40      std::string reason;
   41  };
   42  
   43  const char* endEffectorOperationToString(
   44      EndEffectorOperation operation);
   45  
   46  const char* endEffectorSupportToString(
   47      EndEffectorSupport support);
   48  
   49  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | enum class EndEffectorOperation | Type, namespace or function declaration | Introduces enum class EndEffectorOperation. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | NONE = 0, | Assignment / declaration | Sets or initializes state with NONE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | SINGLE_HAND_CARTESIAN_MOVE, | Statement / continuation | Contributes SINGLE_HAND_CARTESIAN_MOVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | DUAL_HAND_CARTESIAN_MOVE, | Statement / continuation | Contributes DUAL_HAND_CARTESIAN_MOVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | STOP_CARTESIAN_MOVE, | Statement / continuation | Contributes STOP_CARTESIAN_MOVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | GRIPPER_CONTROL, | Statement / continuation | Contributes GRIPPER_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | DEXTEROUS_HAND_CONTROL | Statement / continuation | Contributes DEXTEROUS_HAND_CONTROL to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | enum class EndEffectorSupport | Type, namespace or function declaration | Introduces enum class EndEffectorSupport. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | SUPPORTED_T2, | Statement / continuation | Contributes SUPPORTED_T2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | UNSUPPORTED_T2, | Statement / continuation | Contributes UNSUPPORTED_T2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | DEFERRED_TO_SECTION_22, | Statement / continuation | Contributes DEFERRED_TO_SECTION_22, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | DEFERRED_TO_SECTION_23 | Statement / continuation | Contributes DEFERRED_TO_SECTION_23 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | struct EndEffectorCapability | Type, namespace or function declaration | Introduces struct EndEffectorCapability. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | EndEffectorOperation operation = | Statement / continuation | Contributes EndEffectorOperation operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | EndEffectorOperation::NONE; | Statement / continuation | Contributes EndEffectorOperation::NONE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | EndEffectorSupport support = | Statement / continuation | Contributes EndEffectorSupport support = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | EndEffectorSupport::UNKNOWN; | Statement / continuation | Contributes EndEffectorSupport::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | bool command_allowed = false; | Assignment / declaration | Sets or initializes state with bool command_allowed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | std::string sdk_method; | Statement / continuation | Contributes std::string sdk_method; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | const char* endEffectorOperationToString( | Call, signature or argument list | Uses endEffectorOperationToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | endEffectorOperationToString |
| 44 | EndEffectorOperation operation); | Statement / continuation | Contributes EndEffectorOperation operation); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | const char* endEffectorSupportToString( | Call, signature or argument list | Uses endEffectorSupportToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | endEffectorSupportToString |
| 47 | EndEffectorSupport support); | Statement / continuation | Contributes EndEffectorSupport support); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cbbc6b172109ba"></a>

#### 10.810 Booster_T2/include/booster_t2/end_effector_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role end effector formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/end_effector_capability.hpp](#f-ec08e15863e7b3).
- Referenced by [Booster_T2/src/core/end_effector_formatter.cpp](part_078.md#f-cf85fcc126ea79), [Booster_T2/tests/test_end_effector_capability.cpp](part_083.md#f-4dd744340f17d0), [Booster_T2/tools/booster_end_effector_capability.cpp](part_085.md#f-2397164b415038).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/end_effector_capability.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class EndEffectorFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const EndEffectorCapability& capability) const;
   14  
   15      std::string toJson(
   16          const EndEffectorCapability& capability) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/end_effector_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class EndEffectorFormatter | Type, namespace or function declaration | Introduces class EndEffectorFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const EndEffectorCapability& capability) const; | Statement / continuation | Contributes const EndEffectorCapability& capability) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const EndEffectorCapability& capability) const; | Statement / continuation | Contributes const EndEffectorCapability& capability) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f414bd5ea3e375"></a>

#### 10.811 Booster_T2/include/booster_t2/end_effector_guard.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role end effector guard — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/end_effector_capability.hpp](#f-ec08e15863e7b3).
- Referenced by [Booster_T2/src/core/end_effector_guard.cpp](part_078.md#f-72edbfea280a05), [Booster_T2/tests/test_end_effector_capability.cpp](part_083.md#f-4dd744340f17d0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/end_effector_capability.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class EndEffectorGuard
    8  {
    9  public:
   10      bool allowForT2(
   11          EndEffectorOperation operation) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/end_effector_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class EndEffectorGuard | Type, namespace or function declaration | Introduces class EndEffectorGuard. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool allowForT2( | Call, signature or argument list | Uses allowForT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | allowForT2 |
| 11 | EndEffectorOperation operation) const; | Statement / continuation | Contributes EndEffectorOperation operation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9ec96c3fe28d96"></a>

#### 10.812 Booster_T2/include/booster_t2/end_effector_service.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role end effector service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/end_effector_capability.hpp](#f-ec08e15863e7b3).
- Referenced by [Booster_T2/src/core/end_effector_service.cpp](part_078.md#f-96230dfc125d72), [Booster_T2/tests/test_end_effector_capability.cpp](part_083.md#f-4dd744340f17d0), [Booster_T2/tools/booster_end_effector_capability.cpp](part_085.md#f-2397164b415038).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/end_effector_capability.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class EndEffectorService
    8  {
    9  public:
   10      EndEffectorCapability queryT2(
   11          EndEffectorOperation operation) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/end_effector_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class EndEffectorService | Type, namespace or function declaration | Introduces class EndEffectorService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | EndEffectorCapability queryT2( | Call, signature or argument list | Uses queryT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | queryT2 |
| 11 | EndEffectorOperation operation) const; | Statement / continuation | Contributes EndEffectorOperation operation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f21c40e66d9bef"></a>

#### 10.813 Booster_T2/include/booster_t2/extended_action_capability.hpp

- Package and format — · cpp · mode depends on caller. 91 lines.
- Role extended action capability — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/action_sequence.hpp](part_074.md#f-b33b4e80207cff), [Booster_T2/include/booster_t2/action_validation.hpp](part_074.md#f-722ed5f88799e0), [Booster_T2/include/booster_t2/extended_action_formatter.hpp](#f-9cfba88704e5ff), [Booster_T2/src/core/extended_action_capability.cpp](part_078.md#f-4cf4d9a71eb26f), [Booster_T2/tests/test_extended_action_capability.cpp](part_083.md#f-140478c2dcc047), [Booster_T2/tools/booster_extended_action_catalog.cpp](part_085.md#f-f680ead15cb1a0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  #include <vector>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class ExtendedAction
    9  {
   10      WAVE_HAND,
   11      HANDSHAKE,
   12      HAND_ON_CHEST_GREETING,
   13      WHOLE_BODY_DANCE,
   14  
   15      LIE_DOWN,
   16  
   17      GET_UP_V1,
   18      GET_UP_V2,
   19      GET_UP_WITH_MODE_WALKING_V1,
   20      GET_UP_WITH_MODE_SOCCER,
   21  
   22      LOAD_CUSTOM_TRAINED_TRAJ,
   23      ACTIVATE_CUSTOM_TRAINED_TRAJ,
   24      UNLOAD_CUSTOM_TRAINED_TRAJ,
   25      GET_TRAINED_TRAJ_STATUS,
   26  
   27      RECORD_TRAJECTORY,
   28      REPLAY_TRAJECTORY,
   29  
   30      DANCE,
   31  
   32      SHOOT,
   33      VISUAL_KICK,
   34  
   35      ENTER_WBC_GAIT,
   36      EXIT_WBC_GAIT,
   37  
   38      LION_DANCE_PREPARE,
   39      LION_DANCE_START,
   40      LION_DANCE_MOVE,
   41  
   42      UPPER_BODY_CUSTOM_CONTROL,
   43  
   44      MOVE_HAND_END_EFFECTOR,
   45      MOVE_DUAL_HAND_END_EFFECTOR,
   46      STOP_HAND_END_EFFECTOR,
   47  
   48      HEAD_CONTROL,
   49      GRIPPER_CONTROL,
   50      DEXTEROUS_HAND_CONTROL,
   51      LOCOMOTION_MOVE
   52  };
   53  
   54  enum class ActionCapabilityState
   55  {
   56      ALREADY_IMPLEMENTED,
   57      T2_SUPPORTED,
   58      T2_SUPPORTED_REQUIRES_ARTIFACT,
   59      CONFIGURATION_DEPENDENT,
   60      NOT_T2_SUPPORTED,
   61      EXCLUDED_BY_POLICY,
   62      COVERED_OTHER_SECTION
   63  };
   64  
   65  struct ExtendedActionCapability
   66  {
   67      ExtendedAction action;
   68  
   69      ActionCapabilityState state;
   70  
   71      std::string sdk_method;
   72      std::string detail;
   73  
   74      bool executable_in_section24 = false;
   75  };
   76  
   77  const char* extendedActionToString(
   78      ExtendedAction action);
   79  
   80  const char* actionCapabilityStateToString(
   81      ActionCapabilityState state);
   82  
   83  std::vector<ExtendedActionCapability>
   84  makeT2ExtendedActionCatalog();
   85  
   86  const ExtendedActionCapability*
   87  findExtendedActionCapability(
   88      const std::vector<ExtendedActionCapability>& catalog,
   89      ExtendedAction action);
   90  
   91  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | enum class ExtendedAction | Type, namespace or function declaration | Introduces enum class ExtendedAction. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | WAVE_HAND, | Statement / continuation | Contributes WAVE_HAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | HANDSHAKE, | Statement / continuation | Contributes HANDSHAKE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | HAND_ON_CHEST_GREETING, | Statement / continuation | Contributes HAND_ON_CHEST_GREETING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | WHOLE_BODY_DANCE, | Statement / continuation | Contributes WHOLE_BODY_DANCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | LIE_DOWN, | Statement / continuation | Contributes LIE_DOWN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | GET_UP_V1, | Statement / continuation | Contributes GET_UP_V1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | GET_UP_V2, | Statement / continuation | Contributes GET_UP_V2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | GET_UP_WITH_MODE_WALKING_V1, | Statement / continuation | Contributes GET_UP_WITH_MODE_WALKING_V1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | GET_UP_WITH_MODE_SOCCER, | Statement / continuation | Contributes GET_UP_WITH_MODE_SOCCER, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | LOAD_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes LOAD_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | ACTIVATE_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes ACTIVATE_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | UNLOAD_CUSTOM_TRAINED_TRAJ, | Statement / continuation | Contributes UNLOAD_CUSTOM_TRAINED_TRAJ, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | GET_TRAINED_TRAJ_STATUS, | Statement / continuation | Contributes GET_TRAINED_TRAJ_STATUS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | RECORD_TRAJECTORY, | Statement / continuation | Contributes RECORD_TRAJECTORY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | REPLAY_TRAJECTORY, | Statement / continuation | Contributes REPLAY_TRAJECTORY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | DANCE, | Statement / continuation | Contributes DANCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | SHOOT, | Statement / continuation | Contributes SHOOT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | VISUAL_KICK, | Statement / continuation | Contributes VISUAL_KICK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | ENTER_WBC_GAIT, | Statement / continuation | Contributes ENTER_WBC_GAIT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | EXIT_WBC_GAIT, | Statement / continuation | Contributes EXIT_WBC_GAIT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | LION_DANCE_PREPARE, | Statement / continuation | Contributes LION_DANCE_PREPARE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | LION_DANCE_START, | Statement / continuation | Contributes LION_DANCE_START, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | LION_DANCE_MOVE, | Statement / continuation | Contributes LION_DANCE_MOVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | UPPER_BODY_CUSTOM_CONTROL, | Statement / continuation | Contributes UPPER_BODY_CUSTOM_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | MOVE_HAND_END_EFFECTOR, | Statement / continuation | Contributes MOVE_HAND_END_EFFECTOR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | MOVE_DUAL_HAND_END_EFFECTOR, | Statement / continuation | Contributes MOVE_DUAL_HAND_END_EFFECTOR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | STOP_HAND_END_EFFECTOR, | Statement / continuation | Contributes STOP_HAND_END_EFFECTOR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | HEAD_CONTROL, | Statement / continuation | Contributes HEAD_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | GRIPPER_CONTROL, | Statement / continuation | Contributes GRIPPER_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | DEXTEROUS_HAND_CONTROL, | Statement / continuation | Contributes DEXTEROUS_HAND_CONTROL, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | LOCOMOTION_MOVE | Statement / continuation | Contributes LOCOMOTION_MOVE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | enum class ActionCapabilityState | Type, namespace or function declaration | Introduces enum class ActionCapabilityState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | ALREADY_IMPLEMENTED, | Statement / continuation | Contributes ALREADY_IMPLEMENTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | T2_SUPPORTED, | Statement / continuation | Contributes T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | T2_SUPPORTED_REQUIRES_ARTIFACT, | Statement / continuation | Contributes T2_SUPPORTED_REQUIRES_ARTIFACT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | CONFIGURATION_DEPENDENT, | Statement / continuation | Contributes CONFIGURATION_DEPENDENT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | NOT_T2_SUPPORTED, | Statement / continuation | Contributes NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | EXCLUDED_BY_POLICY, | Statement / continuation | Contributes EXCLUDED_BY_POLICY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | COVERED_OTHER_SECTION | Statement / continuation | Contributes COVERED_OTHER_SECTION to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | struct ExtendedActionCapability | Type, namespace or function declaration | Introduces struct ExtendedActionCapability. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | ExtendedAction action; | Statement / continuation | Contributes ExtendedAction action; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | ActionCapabilityState state; | Statement / continuation | Contributes ActionCapabilityState state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::string sdk_method; | Statement / continuation | Contributes std::string sdk_method; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | std::string detail; | Statement / continuation | Contributes std::string detail; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | bool executable_in_section24 = false; | Assignment / declaration | Sets or initializes state with bool executable_in_section24 = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | const char* extendedActionToString( | Call, signature or argument list | Uses extendedActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | extendedActionToString |
| 78 | ExtendedAction action); | Statement / continuation | Contributes ExtendedAction action); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | const char* actionCapabilityStateToString( | Call, signature or argument list | Uses actionCapabilityStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionCapabilityStateToString |
| 81 | ActionCapabilityState state); | Statement / continuation | Contributes ActionCapabilityState state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | std::vector&lt;ExtendedActionCapability&gt; | Statement / continuation | Contributes std::vector&lt;ExtendedActionCapability&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | makeT2ExtendedActionCatalog(); | Call, signature or argument list | Uses makeT2ExtendedActionCatalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeT2ExtendedActionCatalog |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | const ExtendedActionCapability* | Statement / continuation | Contributes const ExtendedActionCapability* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | findExtendedActionCapability( | Call, signature or argument list | Uses findExtendedActionCapability in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | findExtendedActionCapability |
| 88 | const std::vector&lt;ExtendedActionCapability&gt;& catalog, | Statement / continuation | Contributes const std::vector&lt;ExtendedActionCapability&gt;& catalog, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | ExtendedAction action); | Statement / continuation | Contributes ExtendedAction action); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9cfba88704e5ff"></a>

#### 10.814 Booster_T2/include/booster_t2/extended_action_formatter.hpp

- Package and format — · cpp · mode depends on caller. 20 lines.
- Role extended action formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/extended_action_capability.hpp](#f-f21c40e66d9bef).
- Referenced by [Booster_T2/src/core/extended_action_formatter.cpp](part_078.md#f-c6fb5768f55263), [Booster_T2/tests/test_extended_action_capability.cpp](part_083.md#f-140478c2dcc047), [Booster_T2/tools/booster_extended_action_catalog.cpp](part_085.md#f-f680ead15cb1a0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  #include <vector>
    5  
    6  #include "booster_t2/extended_action_capability.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  class ExtendedActionFormatter
   11  {
   12  public:
   13      std::string toText(
   14          const std::vector<ExtendedActionCapability>& catalog) const;
   15  
   16      std::string toJson(
   17          const std::vector<ExtendedActionCapability>& catalog) const;
   18  };
   19  
   20  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/extended_action_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class ExtendedActionFormatter | Type, namespace or function declaration | Introduces class ExtendedActionFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 14 | const std::vector&lt;ExtendedActionCapability&gt;& catalog) const; | Statement / continuation | Contributes const std::vector&lt;ExtendedActionCapability&gt;& catalog) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 17 | const std::vector&lt;ExtendedActionCapability&gt;& catalog) const; | Statement / continuation | Contributes const std::vector&lt;ExtendedActionCapability&gt;& catalog) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-57e3be14e102aa"></a>

#### 10.815 Booster_T2/include/booster_t2/gamepad_axis.hpp

- Package and format — · cpp · mode depends on caller. 18 lines.
- Role gamepad axis — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/src/core/gamepad_axis.cpp](part_078.md#f-1d97cf89dc3426), [Booster_T2/src/core/gamepad_teleop_mapper.cpp](part_079.md#f-3ac4ccbaf3ffa8), [Booster_T2/src/core/linux_gamepad.cpp](part_079.md#f-2e8ea02cfc20d4), [Booster_T2/tests/test_gamepad_teleop.cpp](part_083.md#f-3c26f1e2109323).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  
    5  namespace booster_t2 {
    6  
    7  class GamepadAxis
    8  {
    9  public:
   10      static float normalize(
   11          std::int16_t raw);
   12  
   13      static float applyDeadzone(
   14          float value,
   15          float deadzone);
   16  };
   17  
   18  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class GamepadAxis | Type, namespace or function declaration | Introduces class GamepadAxis. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | static float normalize( | Call, signature or argument list | Uses normalize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | normalize |
| 11 | std::int16_t raw); | Statement / continuation | Contributes std::int16_t raw); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | static float applyDeadzone( | Call, signature or argument list | Uses applyDeadzone in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | applyDeadzone |
| 14 | float value, | Statement / continuation | Contributes float value, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | float deadzone); | Statement / continuation | Contributes float deadzone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2b6a9397cc1722"></a>

#### 10.816 Booster_T2/include/booster_t2/gamepad_teleop.hpp

- Package and format — · cpp · mode depends on caller. 74 lines.
- Role gamepad teleop — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/locomotion_supervisor.hpp](#f-9f4b437345e5ab).
- Referenced by [Booster_T2/include/booster_t2/gamepad_teleop_evaluator.hpp](#f-4a962894e88b87), [Booster_T2/include/booster_t2/gamepad_teleop_formatter.hpp](#f-59f02e489b0ab2), [Booster_T2/include/booster_t2/gamepad_teleop_mapper.hpp](#f-1b4be73280c790), [Booster_T2/include/booster_t2/linux_gamepad.hpp](#f-a8d39da4b5e727), [Booster_T2/src/core/gamepad_teleop.cpp](part_078.md#f-f1169fbe2cb021).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  #include "booster_t2/locomotion_supervisor.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  enum class GamepadTeleopStatus
   11  {
   12      IDLE = 0,
   13      MOTION_REQUEST,
   14      STOP_REQUEST,
   15      INVALID_INPUT,
   16      DISCONNECTED,
   17      READ_ERROR,
   18      BLOCKED_SUPERVISOR
   19  };
   20  
   21  struct GamepadMapping
   22  {
   23      std::uint8_t axis_vx = 1;
   24      std::uint8_t axis_vy = 0;
   25      std::uint8_t axis_vyaw = 3;
   26  
   27      std::uint8_t deadman_button = 4;
   28  };
   29  
   30  struct GamepadTeleopConfig
   31  {
   32      float forward_speed_mps = 0.08F;
   33      float lateral_speed_mps = 0.06F;
   34      float yaw_rate_rad_s = 0.15F;
   35  
   36      float deadzone = 0.15F;
   37  
   38      std::uint32_t command_duration_ms = 1000;
   39  
   40      GamepadMapping mapping;
   41  };
   42  
   43  struct GamepadState
   44  {
   45      bool connected = true;
   46      bool read_ok = true;
   47  
   48      float axis_vx = 0.0F;
   49      float axis_vy = 0.0F;
   50      float axis_vyaw = 0.0F;
   51  
   52      bool deadman_pressed = false;
   53  };
   54  
   55  struct GamepadTeleopDecision
   56  {
   57      GamepadTeleopStatus status =
   58          GamepadTeleopStatus::IDLE;
   59  
   60      LocomotionCommand command;
   61  
   62      bool supervisor_evaluated = false;
   63      bool motion_authorized = false;
   64      bool stop_required = false;
   65  
   66      LocomotionSupervisorDecision supervisor_decision;
   67  
   68      std::string reason;
   69  };
   70  
   71  const char* gamepadTeleopStatusToString(
   72      GamepadTeleopStatus status);
   73  
   74  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/locomotion_supervisor.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | enum class GamepadTeleopStatus | Type, namespace or function declaration | Introduces enum class GamepadTeleopStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | IDLE = 0, | Assignment / declaration | Sets or initializes state with IDLE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | MOTION_REQUEST, | Statement / continuation | Contributes MOTION_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | STOP_REQUEST, | Statement / continuation | Contributes STOP_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | INVALID_INPUT, | Statement / continuation | Contributes INVALID_INPUT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | DISCONNECTED, | Statement / continuation | Contributes DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | READ_ERROR, | Statement / continuation | Contributes READ_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | BLOCKED_SUPERVISOR | Statement / continuation | Contributes BLOCKED_SUPERVISOR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | struct GamepadMapping | Type, namespace or function declaration | Introduces struct GamepadMapping. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::uint8_t axis_vx = 1; | Assignment / declaration | Sets or initializes state with std::uint8_t axis_vx = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | std::uint8_t axis_vy = 0; | Assignment / declaration | Sets or initializes state with std::uint8_t axis_vy = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | std::uint8_t axis_vyaw = 3; | Assignment / declaration | Sets or initializes state with std::uint8_t axis_vyaw = 3;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | std::uint8_t deadman_button = 4; | Assignment / declaration | Sets or initializes state with std::uint8_t deadman_button = 4;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | struct GamepadTeleopConfig | Type, namespace or function declaration | Introduces struct GamepadTeleopConfig. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | float forward_speed_mps = 0.08F; | Assignment / declaration | Sets or initializes state with float forward_speed_mps = 0.08F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | float lateral_speed_mps = 0.06F; | Assignment / declaration | Sets or initializes state with float lateral_speed_mps = 0.06F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | float yaw_rate_rad_s = 0.15F; | Assignment / declaration | Sets or initializes state with float yaw_rate_rad_s = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | float deadzone = 0.15F; | Assignment / declaration | Sets or initializes state with float deadzone = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | std::uint32_t command_duration_ms = 1000; | Assignment / declaration | Sets or initializes state with std::uint32_t command_duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | GamepadMapping mapping; | Statement / continuation | Contributes GamepadMapping mapping; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | struct GamepadState | Type, namespace or function declaration | Introduces struct GamepadState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | bool connected = true; | Assignment / declaration | Sets or initializes state with bool connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | bool read_ok = true; | Assignment / declaration | Sets or initializes state with bool read_ok = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | float axis_vx = 0.0F; | Assignment / declaration | Sets or initializes state with float axis_vx = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | float axis_vy = 0.0F; | Assignment / declaration | Sets or initializes state with float axis_vy = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | float axis_vyaw = 0.0F; | Assignment / declaration | Sets or initializes state with float axis_vyaw = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | bool deadman_pressed = false; | Assignment / declaration | Sets or initializes state with bool deadman_pressed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | struct GamepadTeleopDecision | Type, namespace or function declaration | Introduces struct GamepadTeleopDecision. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | GamepadTeleopStatus status = | Statement / continuation | Contributes GamepadTeleopStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | GamepadTeleopStatus::IDLE; | Statement / continuation | Contributes GamepadTeleopStatus::IDLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | LocomotionCommand command; | Statement / continuation | Contributes LocomotionCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | bool supervisor_evaluated = false; | Assignment / declaration | Sets or initializes state with bool supervisor_evaluated = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | bool motion_authorized = false; | Assignment / declaration | Sets or initializes state with bool motion_authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | bool stop_required = false; | Assignment / declaration | Sets or initializes state with bool stop_required = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | LocomotionSupervisorDecision supervisor_decision; | Statement / continuation | Contributes LocomotionSupervisorDecision supervisor_decision; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | const char* gamepadTeleopStatusToString( | Call, signature or argument list | Uses gamepadTeleopStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gamepadTeleopStatusToString |
| 72 | GamepadTeleopStatus status); | Statement / continuation | Contributes GamepadTeleopStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4a962894e88b87"></a>

#### 10.817 Booster_T2/include/booster_t2/gamepad_teleop_evaluator.hpp

- Package and format — · cpp · mode depends on caller. 15 lines.
- Role gamepad teleop evaluator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gamepad_teleop.hpp](#f-2b6a9397cc1722).
- Referenced by [Booster_T2/src/core/gamepad_teleop_evaluator.cpp](part_078.md#f-90d0e5503b9ae7), [Booster_T2/tests/test_gamepad_teleop.cpp](part_083.md#f-3c26f1e2109323), [Booster_T2/tools/booster_gamepad_map.cpp](part_085.md#f-fd1a32d43cc296).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/gamepad_teleop.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class GamepadTeleopEvaluator
    8  {
    9  public:
   10      GamepadTeleopDecision evaluate(
   11          const GamepadTeleopDecision& mapped,
   12          const LocomotionSupervisorContext& context) const;
   13  };
   14  
   15  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gamepad_teleop.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class GamepadTeleopEvaluator | Type, namespace or function declaration | Introduces class GamepadTeleopEvaluator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | GamepadTeleopDecision evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 11 | const GamepadTeleopDecision& mapped, | Statement / continuation | Contributes const GamepadTeleopDecision& mapped, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | const LocomotionSupervisorContext& context) const; | Statement / continuation | Contributes const LocomotionSupervisorContext& context) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-59f02e489b0ab2"></a>

#### 10.818 Booster_T2/include/booster_t2/gamepad_teleop_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role gamepad teleop formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gamepad_teleop.hpp](#f-2b6a9397cc1722).
- Referenced by [Booster_T2/src/core/gamepad_teleop_formatter.cpp](part_078.md#f-b8076e0ed6c0a1), [Booster_T2/tests/test_gamepad_teleop.cpp](part_083.md#f-3c26f1e2109323), [Booster_T2/tools/booster_gamepad_map.cpp](part_085.md#f-fd1a32d43cc296).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/gamepad_teleop.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class GamepadTeleopFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const GamepadTeleopDecision& decision) const;
   14  
   15      std::string toJson(
   16          const GamepadTeleopDecision& decision) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/gamepad_teleop.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class GamepadTeleopFormatter | Type, namespace or function declaration | Introduces class GamepadTeleopFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const GamepadTeleopDecision& decision) const; | Statement / continuation | Contributes const GamepadTeleopDecision& decision) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const GamepadTeleopDecision& decision) const; | Statement / continuation | Contributes const GamepadTeleopDecision& decision) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1b4be73280c790"></a>

#### 10.819 Booster_T2/include/booster_t2/gamepad_teleop_mapper.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role gamepad teleop mapper — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gamepad_teleop.hpp](#f-2b6a9397cc1722).
- Referenced by [Booster_T2/src/core/gamepad_teleop_mapper.cpp](part_079.md#f-3ac4ccbaf3ffa8), [Booster_T2/tests/test_gamepad_teleop.cpp](part_083.md#f-3c26f1e2109323), [Booster_T2/tools/booster_gamepad_map.cpp](part_085.md#f-fd1a32d43cc296).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/gamepad_teleop.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class GamepadTeleopMapper
    8  {
    9  public:
   10      explicit GamepadTeleopMapper(
   11          GamepadTeleopConfig config = {});
   12  
   13      GamepadTeleopDecision map(
   14          const GamepadState& state) const;
   15  
   16      const GamepadTeleopConfig& config() const;
   17  
   18  private:
   19      GamepadTeleopConfig config_;
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gamepad_teleop.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class GamepadTeleopMapper | Type, namespace or function declaration | Introduces class GamepadTeleopMapper. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | explicit GamepadTeleopMapper( | Call, signature or argument list | Uses GamepadTeleopMapper in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadTeleopMapper |
| 11 | GamepadTeleopConfig config = {}); | Assignment / declaration | Sets or initializes state with GamepadTeleopConfig config = {});. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | GamepadTeleopDecision map( | Call, signature or argument list | Uses map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | map |
| 14 | const GamepadState& state) const; | Statement / continuation | Contributes const GamepadState& state) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | const GamepadTeleopConfig& config() const; | Call, signature or argument list | Uses config in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | GamepadTeleopConfig config_; | Statement / continuation | Contributes GamepadTeleopConfig config_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1e16a6a1425299"></a>

#### 10.820 Booster_T2/include/booster_t2/gripper_control.hpp

- Package and format — · cpp · mode depends on caller. 82 lines.
- Role gripper control — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/gripper_controller.hpp](#f-ca838154b7386e), [Booster_T2/include/booster_t2/gripper_formatter.hpp](#f-42dd1f31ef342b), [Booster_T2/include/booster_t2/gripper_gate.hpp](#f-1ba835fdfabaef), [Booster_T2/include/booster_t2/gripper_store.hpp](#f-01a215a2c5857c), [Booster_T2/include/booster_t2/gripper_validator.hpp](#f-76c4362d985bf3), [Booster_T2/src/core/gripper_control.cpp](part_079.md#f-d7e298618aed8f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class GripperSide
    9  {
   10      LEFT = 0,
   11      RIGHT = 1
   12  };
   13  
   14  enum class GripperMode
   15  {
   16      POSITION = 0,
   17      FORCE = 1
   18  };
   19  
   20  enum class GripperStatus
   21  {
   22      UNKNOWN = 0,
   23      READY,
   24      BLOCKED,
   25      SUCCESS,
   26      INVALID_PARAMETER,
   27      SERVICE_UNAVAILABLE,
   28      HARDWARE_UNAVAILABLE,
   29      DAMPING_MODE,
   30      RPC_ERROR
   31  };
   32  
   33  struct GripperCommand
   34  {
   35      GripperSide side = GripperSide::RIGHT;
   36      GripperMode mode = GripperMode::POSITION;
   37  
   38      int32_t position = 500;
   39      int32_t force = 200;
   40      int32_t speed = 200;
   41  };
   42  
   43  struct GripperRequest
   44  {
   45      GripperCommand command;
   46  
   47      bool hardware_enabled = false;
   48      bool commands_enabled = false;
   49      bool explicit_execute = false;
   50  
   51      bool service_available = false;
   52      bool hand_catalog_available = false;
   53      bool compatible_gripper_confirmed = false;
   54      bool mode_query_valid = false;
   55      bool damping_mode = true;
   56  };
   57  
   58  struct GripperResult
   59  {
   60      GripperStatus status = GripperStatus::UNKNOWN;
   61  
   62      bool authorized = false;
   63      bool sent = false;
   64  
   65      int32_t rpc_code = 0;
   66  
   67      GripperCommand command;
   68  
   69      std::string backend;
   70      std::string reason;
   71  };
   72  
   73  const char* gripperSideToString(
   74      GripperSide side);
   75  
   76  const char* gripperModeToString(
   77      GripperMode mode);
   78  
   79  const char* gripperStatusToString(
   80      GripperStatus status);
   81  
   82  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | enum class GripperSide | Type, namespace or function declaration | Introduces enum class GripperSide. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | LEFT = 0, | Assignment / declaration | Sets or initializes state with LEFT = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | RIGHT = 1 | Assignment / declaration | Sets or initializes state with RIGHT = 1. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | enum class GripperMode | Type, namespace or function declaration | Introduces enum class GripperMode. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | POSITION = 0, | Assignment / declaration | Sets or initializes state with POSITION = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | FORCE = 1 | Assignment / declaration | Sets or initializes state with FORCE = 1. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | enum class GripperStatus | Type, namespace or function declaration | Introduces enum class GripperStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | READY, | Statement / continuation | Contributes READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | BLOCKED, | Statement / continuation | Contributes BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | SUCCESS, | Statement / continuation | Contributes SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | INVALID_PARAMETER, | Statement / continuation | Contributes INVALID_PARAMETER, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | HARDWARE_UNAVAILABLE, | Statement / continuation | Contributes HARDWARE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | DAMPING_MODE, | Statement / continuation | Contributes DAMPING_MODE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | RPC_ERROR | Statement / continuation | Contributes RPC_ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | struct GripperCommand | Type, namespace or function declaration | Introduces struct GripperCommand. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | GripperSide side = GripperSide::RIGHT; | Assignment / declaration | Sets or initializes state with GripperSide side = GripperSide::RIGHT;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | GripperMode mode = GripperMode::POSITION; | Assignment / declaration | Sets or initializes state with GripperMode mode = GripperMode::POSITION;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | int32_t position = 500; | Assignment / declaration | Sets or initializes state with int32_t position = 500;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | int32_t force = 200; | Assignment / declaration | Sets or initializes state with int32_t force = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | int32_t speed = 200; | Assignment / declaration | Sets or initializes state with int32_t speed = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | struct GripperRequest | Type, namespace or function declaration | Introduces struct GripperRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | GripperCommand command; | Statement / continuation | Contributes GripperCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | bool hardware_enabled = false; | Assignment / declaration | Sets or initializes state with bool hardware_enabled = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | bool commands_enabled = false; | Assignment / declaration | Sets or initializes state with bool commands_enabled = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | bool service_available = false; | Assignment / declaration | Sets or initializes state with bool service_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | bool hand_catalog_available = false; | Assignment / declaration | Sets or initializes state with bool hand_catalog_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | bool compatible_gripper_confirmed = false; | Assignment / declaration | Sets or initializes state with bool compatible_gripper_confirmed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | bool mode_query_valid = false; | Assignment / declaration | Sets or initializes state with bool mode_query_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | bool damping_mode = true; | Assignment / declaration | Sets or initializes state with bool damping_mode = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | struct GripperResult | Type, namespace or function declaration | Introduces struct GripperResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | GripperStatus status = GripperStatus::UNKNOWN; | Assignment / declaration | Sets or initializes state with GripperStatus status = GripperStatus::UNKNOWN;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | bool authorized = false; | Assignment / declaration | Sets or initializes state with bool authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | bool sent = false; | Assignment / declaration | Sets or initializes state with bool sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | int32_t rpc_code = 0; | Assignment / declaration | Sets or initializes state with int32_t rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | GripperCommand command; | Statement / continuation | Contributes GripperCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | const char* gripperSideToString( | Call, signature or argument list | Uses gripperSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperSideToString |
| 74 | GripperSide side); | Statement / continuation | Contributes GripperSide side); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | const char* gripperModeToString( | Call, signature or argument list | Uses gripperModeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperModeToString |
| 77 | GripperMode mode); | Statement / continuation | Contributes GripperMode mode); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | const char* gripperStatusToString( | Call, signature or argument list | Uses gripperStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperStatusToString |
| 80 | GripperStatus status); | Statement / continuation | Contributes GripperStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ca838154b7386e"></a>

#### 10.821 Booster_T2/include/booster_t2/gripper_controller.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role gripper controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gripper_control.hpp](#f-1e16a6a1425299).
- Referenced by [Booster_T2/include/booster_t2/gripper_service.hpp](#f-f4aaecd7508214), [Booster_T2/include/booster_t2/mock_gripper_controller.hpp](#f-5041279cf4097c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/gripper_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class GripperController
    8  {
    9  public:
   10      virtual ~GripperController() = default;
   11  
   12      virtual GripperResult execute(
   13          const GripperRequest& request) = 0;
   14  };
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gripper_control.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class GripperController | Type, namespace or function declaration | Introduces class GripperController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~GripperController() = default; | Assignment / declaration | Sets or initializes state with virtual ~GripperController() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual GripperResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 13 | const GripperRequest& request) = 0; | Assignment / declaration | Sets or initializes state with const GripperRequest& request) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-42dd1f31ef342b"></a>

#### 10.822 Booster_T2/include/booster_t2/gripper_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role gripper formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gripper_control.hpp](#f-1e16a6a1425299).
- Referenced by [Booster_T2/src/core/gripper_formatter.cpp](part_079.md#f-b1e2e0f688aef8), [Booster_T2/tests/test_gripper_control.cpp](part_083.md#f-b744f83560e4db), [Booster_T2/tools/booster_gripper.cpp](part_085.md#f-06bc28b634f08b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/gripper_control.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class GripperFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const GripperResult& result) const;
   14  
   15      std::string toJson(
   16          const GripperResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/gripper_control.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class GripperFormatter | Type, namespace or function declaration | Introduces class GripperFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const GripperResult& result) const; | Statement / continuation | Contributes const GripperResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const GripperResult& result) const; | Statement / continuation | Contributes const GripperResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1ba835fdfabaef"></a>

#### 10.823 Booster_T2/include/booster_t2/gripper_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role gripper gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gripper_control.hpp](#f-1e16a6a1425299).
- Referenced by [Booster_T2/src/core/gripper_gate.cpp](part_079.md#f-0412413d198e1d), [Booster_T2/src/core/mock_gripper_controller.cpp](part_080.md#f-c7c4d9b683680c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/gripper_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class GripperGate
    8  {
    9  public:
   10      GripperStatus evaluate(
   11          const GripperRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gripper_control.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class GripperGate | Type, namespace or function declaration | Introduces class GripperGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | GripperStatus evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 11 | const GripperRequest& request) const; | Statement / continuation | Contributes const GripperRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f4aaecd7508214"></a>

#### 10.824 Booster_T2/include/booster_t2/gripper_service.hpp

- Package and format — · cpp · mode depends on caller. 15 lines.
- Role gripper service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gripper_controller.hpp](#f-ca838154b7386e).
- Referenced by [Booster_T2/src/core/gripper_service.cpp](part_079.md#f-5abd3a09f27110), [Booster_T2/tests/test_gripper_control.cpp](part_083.md#f-b744f83560e4db), [Booster_T2/tools/booster_gripper.cpp](part_085.md#f-06bc28b634f08b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/gripper_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class GripperService
    8  {
    9  public:
   10      GripperResult execute(
   11          GripperController& controller,
   12          const GripperRequest& request) const;
   13  };
   14  
   15  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gripper_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class GripperService | Type, namespace or function declaration | Introduces class GripperService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | GripperResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 11 | GripperController& controller, | Statement / continuation | Contributes GripperController& controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | const GripperRequest& request) const; | Statement / continuation | Contributes const GripperRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-01a215a2c5857c"></a>

#### 10.825 Booster_T2/include/booster_t2/gripper_store.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role gripper store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gripper_control.hpp](#f-1e16a6a1425299).
- Referenced by [Booster_T2/src/core/gripper_store.cpp](part_079.md#f-ff67c5d660d13b), [Booster_T2/tests/test_gripper_control.cpp](part_083.md#f-b744f83560e4db).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/gripper_control.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class GripperStore
   10  {
   11  public:
   12      void update(
   13          const GripperResult& result);
   14  
   15      GripperResult snapshot() const;
   16  
   17  private:
   18      mutable std::mutex mutex_;
   19      GripperResult result_;
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/gripper_control.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class GripperStore | Type, namespace or function declaration | Introduces class GripperStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const GripperResult& result); | Statement / continuation | Contributes const GripperResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | GripperResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | GripperResult result_; | Statement / continuation | Contributes GripperResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-76c4362d985bf3"></a>

#### 10.826 Booster_T2/include/booster_t2/gripper_validator.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role gripper validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gripper_control.hpp](#f-1e16a6a1425299).
- Referenced by [Booster_T2/src/core/gripper_gate.cpp](part_079.md#f-0412413d198e1d), [Booster_T2/src/core/gripper_validator.cpp](part_079.md#f-10d1c588b9ea8a), [Booster_T2/tests/test_gripper_control.cpp](part_083.md#f-b744f83560e4db).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/gripper_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class GripperValidator
    8  {
    9  public:
   10      bool valid(
   11          const GripperCommand& command) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gripper_control.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class GripperValidator | Type, namespace or function declaration | Introduces class GripperValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool valid( | Call, signature or argument list | Uses valid in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | valid |
| 11 | const GripperCommand& command) const; | Statement / continuation | Contributes const GripperCommand& command) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-975c3f9c491996"></a>

#### 10.827 Booster_T2/include/booster_t2/head_control.hpp

- Package and format — · cpp · mode depends on caller. 93 lines.
- Role head control — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/head_control_formatter.hpp](#f-b52c20f481ff24), [Booster_T2/include/booster_t2/head_control_gate.hpp](#f-194db26c6f402f), [Booster_T2/include/booster_t2/head_control_service.hpp](#f-87c40baf0d9425), [Booster_T2/include/booster_t2/head_control_store.hpp](#f-452081a9ac0d4c), [Booster_T2/include/booster_t2/head_control_validator.hpp](#f-e17a386501c874), [Booster_T2/include/booster_t2/mock_head_controller.hpp](#f-2eb002f196484c), [Booster_T2/src/core/head_control.cpp](part_079.md#f-d475351866ecab).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class HeadCommandType
    9  {
   10      NONE = 0,
   11      POSITION,
   12      POSITION_WITH_TIME,
   13      DIRECTION
   14  };
   15  
   16  enum class HeadCommandStatus
   17  {
   18      UNKNOWN = 0,
   19      READY,
   20      BLOCKED,
   21      SUCCESS,
   22      INVALID_REQUEST,
   23      SERVICE_UNAVAILABLE,
   24      RPC_ERROR,
   25      HARDWARE_UNAVAILABLE
   26  };
   27  
   28  const char* headCommandTypeToString(
   29      HeadCommandType type);
   30  
   31  const char* headCommandStatusToString(
   32      HeadCommandStatus status);
   33  
   34  struct HeadCommandRequest
   35  {
   36      HeadCommandType type =
   37          HeadCommandType::NONE;
   38  
   39      /*
   40       * Absolute target arguments passed directly to
   41       * B1LocoClient::RotateHead / RotateHeadWithTime.
   42       *
   43       * Unit: rad.
   44       *
   45       * The local SDK inspection does not provide the
   46       * physical T2 joint ranges here.
   47       */
   48      float pitch_rad = 0.0F;
   49      float yaw_rad = 0.0F;
   50  
   51      /*
   52       * Used by RotateHeadWithTime.
   53       */
   54      int time_millis = 0;
   55  
   56      /*
   57       * Used by RotateHeadWithDirection.
   58       * Exact SDK contract: -1, 0, or +1.
   59       */
   60      int pitch_direction = 0;
   61      int yaw_direction = 0;
   62  
   63      bool enable_hardware = false;
   64      bool enable_commands = false;
   65      bool explicit_execute = false;
   66  };
   67  
   68  struct HeadCommandResult
   69  {
   70      HeadCommandType type =
   71          HeadCommandType::NONE;
   72  
   73      HeadCommandStatus status =
   74          HeadCommandStatus::UNKNOWN;
   75  
   76      bool command_authorized = false;
   77      bool command_sent = false;
   78  
   79      float requested_pitch_rad = 0.0F;
   80      float requested_yaw_rad = 0.0F;
   81  
   82      int requested_time_millis = 0;
   83  
   84      int requested_pitch_direction = 0;
   85      int requested_yaw_direction = 0;
   86  
   87      int32_t rpc_code = -1;
   88  
   89      std::string backend;
   90      std::string message;
   91  };
   92  
   93  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | enum class HeadCommandType | Type, namespace or function declaration | Introduces enum class HeadCommandType. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | NONE = 0, | Assignment / declaration | Sets or initializes state with NONE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | POSITION, | Statement / continuation | Contributes POSITION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | POSITION_WITH_TIME, | Statement / continuation | Contributes POSITION_WITH_TIME, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | DIRECTION | Statement / continuation | Contributes DIRECTION to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | enum class HeadCommandStatus | Type, namespace or function declaration | Introduces enum class HeadCommandStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | READY, | Statement / continuation | Contributes READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | BLOCKED, | Statement / continuation | Contributes BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | SUCCESS, | Statement / continuation | Contributes SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | INVALID_REQUEST, | Statement / continuation | Contributes INVALID_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | RPC_ERROR, | Statement / continuation | Contributes RPC_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | HARDWARE_UNAVAILABLE | Statement / continuation | Contributes HARDWARE_UNAVAILABLE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | const char* headCommandTypeToString( | Call, signature or argument list | Uses headCommandTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | headCommandTypeToString |
| 29 | HeadCommandType type); | Statement / continuation | Contributes HeadCommandType type); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | const char* headCommandStatusToString( | Call, signature or argument list | Uses headCommandStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | headCommandStatusToString |
| 32 | HeadCommandStatus status); | Statement / continuation | Contributes HeadCommandStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | struct HeadCommandRequest | Type, namespace or function declaration | Introduces struct HeadCommandRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | HeadCommandType type = | Statement / continuation | Contributes HeadCommandType type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | HeadCommandType::NONE; | Statement / continuation | Contributes HeadCommandType::NONE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | * Absolute target arguments passed directly to | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | * B1LocoClient::RotateHead / RotateHeadWithTime. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | * Unit: rad. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | * The local SDK inspection does not provide the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * physical T2 joint ranges here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | float pitch_rad = 0.0F; | Assignment / declaration | Sets or initializes state with float pitch_rad = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | float yaw_rad = 0.0F; | Assignment / declaration | Sets or initializes state with float yaw_rad = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | * Used by RotateHeadWithTime. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | int time_millis = 0; | Assignment / declaration | Sets or initializes state with int time_millis = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * Used by RotateHeadWithDirection. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * Exact SDK contract: -1, 0, or +1. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | int pitch_direction = 0; | Assignment / declaration | Sets or initializes state with int pitch_direction = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | int yaw_direction = 0; | Assignment / declaration | Sets or initializes state with int yaw_direction = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | struct HeadCommandResult | Type, namespace or function declaration | Introduces struct HeadCommandResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | HeadCommandType type = | Statement / continuation | Contributes HeadCommandType type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | HeadCommandType::NONE; | Statement / continuation | Contributes HeadCommandType::NONE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | HeadCommandStatus status = | Statement / continuation | Contributes HeadCommandStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | HeadCommandStatus::UNKNOWN; | Statement / continuation | Contributes HeadCommandStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | bool command_authorized = false; | Assignment / declaration | Sets or initializes state with bool command_authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | bool command_sent = false; | Assignment / declaration | Sets or initializes state with bool command_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | float requested_pitch_rad = 0.0F; | Assignment / declaration | Sets or initializes state with float requested_pitch_rad = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | float requested_yaw_rad = 0.0F; | Assignment / declaration | Sets or initializes state with float requested_yaw_rad = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | int requested_time_millis = 0; | Assignment / declaration | Sets or initializes state with int requested_time_millis = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | int requested_pitch_direction = 0; | Assignment / declaration | Sets or initializes state with int requested_pitch_direction = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | int requested_yaw_direction = 0; | Assignment / declaration | Sets or initializes state with int requested_yaw_direction = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | int32_t rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b52c20f481ff24"></a>

#### 10.828 Booster_T2/include/booster_t2/head_control_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role head control formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/head_control.hpp](#f-975c3f9c491996).
- Referenced by [Booster_T2/src/core/head_control_formatter.cpp](part_079.md#f-14e5af998d84ba), [Booster_T2/tests/test_head_control.cpp](part_083.md#f-bcd09f2e634c86), [Booster_T2/tools/booster_head_control.cpp](part_085.md#f-3969b0f057f4cb).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/head_control.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class HeadControlFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const HeadCommandResult& result) const;
   14  
   15      std::string toJson(
   16          const HeadCommandResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/head_control.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class HeadControlFormatter | Type, namespace or function declaration | Introduces class HeadControlFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const HeadCommandResult& result) const; | Statement / continuation | Contributes const HeadCommandResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const HeadCommandResult& result) const; | Statement / continuation | Contributes const HeadCommandResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-194db26c6f402f"></a>

#### 10.829 Booster_T2/include/booster_t2/head_control_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role head control gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/head_control.hpp](#f-975c3f9c491996).
- Referenced by [Booster_T2/src/core/head_control_gate.cpp](part_079.md#f-38e6ce4ed197cd), [Booster_T2/src/core/mock_head_controller.cpp](part_080.md#f-df0ed54d0a0d0f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/head_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class HeadControlGate
    8  {
    9  public:
   10      bool authorized(
   11          const HeadCommandRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/head_control.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class HeadControlGate | Type, namespace or function declaration | Introduces class HeadControlGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool authorized( | Call, signature or argument list | Uses authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | authorized |
| 11 | const HeadCommandRequest& request) const; | Statement / continuation | Contributes const HeadCommandRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-87c40baf0d9425"></a>

#### 10.830 Booster_T2/include/booster_t2/head_control_service.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role head control service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/head_control.hpp](#f-975c3f9c491996).
- Referenced by [Booster_T2/src/core/head_control_service.cpp](part_079.md#f-b811db52eccda2), [Booster_T2/tests/test_head_control.cpp](part_083.md#f-bcd09f2e634c86), [Booster_T2/tools/booster_head_control.cpp](part_085.md#f-3969b0f057f4cb).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/head_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class HeadControlService
    8  {
    9  public:
   10      HeadCommandResult executeMock(
   11          const HeadCommandRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/head_control.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class HeadControlService | Type, namespace or function declaration | Introduces class HeadControlService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | HeadCommandResult executeMock( | Call, signature or argument list | Uses executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executeMock |
| 11 | const HeadCommandRequest& request) const; | Statement / continuation | Contributes const HeadCommandRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-452081a9ac0d4c"></a>

#### 10.831 Booster_T2/include/booster_t2/head_control_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role head control store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/head_control.hpp](#f-975c3f9c491996).
- Referenced by [Booster_T2/src/core/head_control_store.cpp](part_079.md#f-3f48b72862be37), [Booster_T2/tests/test_head_control.cpp](part_083.md#f-bcd09f2e634c86).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/head_control.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class HeadControlStore
   10  {
   11  public:
   12      void update(
   13          const HeadCommandResult& result);
   14  
   15      HeadCommandResult snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      HeadCommandResult result_;
   23  };
   24  
   25  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/head_control.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class HeadControlStore | Type, namespace or function declaration | Introduces class HeadControlStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const HeadCommandResult& result); | Statement / continuation | Contributes const HeadCommandResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | HeadCommandResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | HeadCommandResult result_; | Statement / continuation | Contributes HeadCommandResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e17a386501c874"></a>

#### 10.832 Booster_T2/include/booster_t2/head_control_validator.hpp

- Package and format — · cpp · mode depends on caller. 48 lines.
- Role head control validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/head_control.hpp](#f-975c3f9c491996).
- Referenced by [Booster_T2/src/core/head_control_validator.cpp](part_079.md#f-7bd4a19a24913b), [Booster_T2/src/core/mock_head_controller.cpp](part_080.md#f-df0ed54d0a0d0f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/head_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct HeadControlValidationLimits
    8  {
    9      /*
   10       * APPLICATION DEVELOPMENT TEST LIMITS ONLY.
   11       *
   12       * These are intentionally small and are NOT claimed
   13       * to be Booster T2 mechanical or firmware limits.
   14       */
   15      float max_abs_pitch_rad = 0.30F;
   16      float max_abs_yaw_rad = 0.30F;
   17  
   18      int max_time_millis = 3000;
   19  };
   20  
   21  struct HeadControlValidationResult
   22  {
   23      bool type_valid = false;
   24      bool finite = false;
   25      bool angle_valid = false;
   26      bool time_valid = false;
   27      bool direction_valid = false;
   28  
   29      bool overall_valid = false;
   30  
   31      std::string message;
   32  };
   33  
   34  class HeadControlValidator
   35  {
   36  public:
   37      explicit HeadControlValidator(
   38          const HeadControlValidationLimits& limits =
   39              HeadControlValidationLimits{});
   40  
   41      HeadControlValidationResult validate(
   42          const HeadCommandRequest& request) const;
   43  
   44  private:
   45      HeadControlValidationLimits limits_;
   46  };
   47  
   48  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/head_control.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct HeadControlValidationLimits | Type, namespace or function declaration | Introduces struct HeadControlValidationLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * APPLICATION DEVELOPMENT TEST LIMITS ONLY. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * These are intentionally small and are NOT claimed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * to be Booster T2 mechanical or firmware limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | float max_abs_pitch_rad = 0.30F; | Assignment / declaration | Sets or initializes state with float max_abs_pitch_rad = 0.30F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | float max_abs_yaw_rad = 0.30F; | Assignment / declaration | Sets or initializes state with float max_abs_yaw_rad = 0.30F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | int max_time_millis = 3000; | Assignment / declaration | Sets or initializes state with int max_time_millis = 3000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | struct HeadControlValidationResult | Type, namespace or function declaration | Introduces struct HeadControlValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | bool type_valid = false; | Assignment / declaration | Sets or initializes state with bool type_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | bool angle_valid = false; | Assignment / declaration | Sets or initializes state with bool angle_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | bool time_valid = false; | Assignment / declaration | Sets or initializes state with bool time_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | bool direction_valid = false; | Assignment / declaration | Sets or initializes state with bool direction_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | class HeadControlValidator | Type, namespace or function declaration | Introduces class HeadControlValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | explicit HeadControlValidator( | Call, signature or argument list | Uses HeadControlValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlValidator |
| 38 | const HeadControlValidationLimits& limits = | Statement / continuation | Contributes const HeadControlValidationLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | HeadControlValidationLimits{}); | Statement / continuation | Contributes HeadControlValidationLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | HeadControlValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 42 | const HeadCommandRequest& request) const; | Statement / continuation | Contributes const HeadCommandRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | HeadControlValidationLimits limits_; | Statement / continuation | Contributes HeadControlValidationLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5ff034d18536ef"></a>

#### 10.833 Booster_T2/include/booster_t2/health_monitor.hpp

- Package and format — · cpp · mode depends on caller. 27 lines.
- Role health monitor — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/state_health.hpp](part_076.md#f-de8a23f8c59e11).
- Referenced by [Booster_T2/src/core/health_monitor.cpp](part_079.md#f-6b3ed9cd317cfd), [Booster_T2/tests/test_diagnostics.cpp](part_082.md#f-f930264d5b0e58), [Booster_T2/tests/test_health_monitor.cpp](part_083.md#f-cfa60f0945fc72), [Booster_T2/tools/booster_diagnostics.cpp](part_085.md#f-96a6f25f8bd78c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/state_health.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class HealthMonitor
    8  {
    9  public:
   10      explicit HealthMonitor(
   11          const HealthThresholds& thresholds = HealthThresholds{});
   12  
   13      RobotHealth evaluate(
   14          const RobotState& state,
   15          uint64_t now_ns) const;
   16  
   17  private:
   18      StreamHealth evaluateStream(
   19          bool valid,
   20          uint64_t timestamp_ns,
   21          uint64_t timeout_ns,
   22          uint64_t now_ns) const;
   23  
   24      HealthThresholds thresholds_;
   25  };
   26  
   27  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/state_health.hpp" | Preprocessor directive | Applies #include "booster_t2/state_health.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class HealthMonitor | Type, namespace or function declaration | Introduces class HealthMonitor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | explicit HealthMonitor( | Call, signature or argument list | Uses HealthMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HealthMonitor |
| 11 | const HealthThresholds& thresholds = HealthThresholds{}); | Assignment / declaration | Sets or initializes state with const HealthThresholds& thresholds = HealthThresholds{});. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | RobotHealth evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 14 | const RobotState& state, | Statement / continuation | Contributes const RobotState& state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | uint64_t now_ns) const; | Statement / continuation | Contributes uint64_t now_ns) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | StreamHealth evaluateStream( | Call, signature or argument list | Uses evaluateStream in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluateStream |
| 19 | bool valid, | Statement / continuation | Contributes bool valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | uint64_t timestamp_ns, | Statement / continuation | Contributes uint64_t timestamp_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | uint64_t timeout_ns, | Statement / continuation | Contributes uint64_t timeout_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | uint64_t now_ns) const; | Statement / continuation | Contributes uint64_t now_ns) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | HealthThresholds thresholds_; | Statement / continuation | Contributes HealthThresholds thresholds_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-05ce2e9f17cf2c"></a>

#### 10.834 Booster_T2/include/booster_t2/identity_store.hpp

- Package and format — · cpp · mode depends on caller. 27 lines.
- Role identity store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/discovery.hpp](#f-a3c97b8f504bfd).
- Referenced by [Booster_T2/src/core/identity_store.cpp](part_079.md#f-22801dd08bec5f), [Booster_T2/tests/test_discovery.cpp](part_082.md#f-581229a63b8ba9).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/discovery.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class IdentityStore
   10  {
   11  public:
   12      void clear();
   13  
   14      void update(
   15          const RobotIdentity& identity);
   16  
   17      RobotIdentity snapshot() const;
   18  
   19      bool valid() const;
   20  
   21  private:
   22      mutable std::mutex mutex_;
   23  
   24      RobotIdentity identity_;
   25  };
   26  
   27  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class IdentityStore | Type, namespace or function declaration | Introduces class IdentityStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 15 | const RobotIdentity& identity); | Statement / continuation | Contributes const RobotIdentity& identity); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | RobotIdentity snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | bool valid() const; | Call, signature or argument list | Uses valid in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | valid |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | RobotIdentity identity_; | Statement / continuation | Contributes RobotIdentity identity_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5bc658e010c99a"></a>

#### 10.835 Booster_T2/include/booster_t2/imu_formatter.hpp

- Package and format — · cpp · mode depends on caller. 23 lines.
- Role imu formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/imu_state.hpp](#f-b747a29ea09ccc).
- Referenced by [Booster_T2/src/core/imu_formatter.cpp](part_079.md#f-c6bdd890196204), [Booster_T2/tests/test_imu.cpp](part_083.md#f-2fad4619f45593), [Booster_T2/tools/booster_imu.cpp](part_085.md#f-568589e4e406b0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/imu_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ImuFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const ImuSample& sample,
   14          const ImuStatus& status,
   15          const ImuValidationResult& validation) const;
   16  
   17      std::string toJson(
   18          const ImuSample& sample,
   19          const ImuStatus& status,
   20          const ImuValidationResult& validation) const;
   21  };
   22  
   23  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/imu_state.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ImuFormatter | Type, namespace or function declaration | Introduces class ImuFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const ImuSample& sample, | Statement / continuation | Contributes const ImuSample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | const ImuStatus& status, | Statement / continuation | Contributes const ImuStatus& status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | const ImuValidationResult& validation) const; | Statement / continuation | Contributes const ImuValidationResult& validation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 18 | const ImuSample& sample, | Statement / continuation | Contributes const ImuSample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | const ImuStatus& status, | Statement / continuation | Contributes const ImuStatus& status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | const ImuValidationResult& validation) const; | Statement / continuation | Contributes const ImuValidationResult& validation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1c4a1bb03e568b"></a>

#### 10.836 Booster_T2/include/booster_t2/imu_monitor.hpp

- Package and format — · cpp · mode depends on caller. 24 lines.
- Role imu monitor — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/imu_state.hpp](#f-b747a29ea09ccc).
- Referenced by [Booster_T2/src/core/imu_monitor.cpp](part_079.md#f-53085edebe71d2), [Booster_T2/tests/test_imu.cpp](part_083.md#f-2fad4619f45593), [Booster_T2/tools/booster_imu.cpp](part_085.md#f-568589e4e406b0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  
    5  #include "booster_t2/imu_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ImuMonitor
   10  {
   11  public:
   12      explicit ImuMonitor(
   13          uint64_t stale_threshold_ns =
   14              1000000000ULL);
   15  
   16      ImuStatus evaluate(
   17          const ImuSample& sample,
   18          uint64_t now_ns) const;
   19  
   20  private:
   21      uint64_t stale_threshold_ns_;
   22  };
   23  
   24  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/imu_state.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ImuMonitor | Type, namespace or function declaration | Introduces class ImuMonitor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | explicit ImuMonitor( | Call, signature or argument list | Uses ImuMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuMonitor |
| 13 | uint64_t stale_threshold_ns = | Statement / continuation | Contributes uint64_t stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | ImuStatus evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 17 | const ImuSample& sample, | Statement / continuation | Contributes const ImuSample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | uint64_t now_ns) const; | Statement / continuation | Contributes uint64_t now_ns) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | uint64_t stale_threshold_ns_; | Statement / continuation | Contributes uint64_t stale_threshold_ns_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-70a85e39a78feb"></a>

#### 10.837 Booster_T2/include/booster_t2/imu_service.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role imu service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/imu_source.hpp](#f-891821e82a263d), [Booster_T2/include/booster_t2/profile.hpp](part_076.md#f-b47343b10b66b1).
- Referenced by [Booster_T2/src/core/imu_service.cpp](part_079.md#f-2ec5af5b566e28), [Booster_T2/tests/test_imu.cpp](part_083.md#f-2fad4619f45593), [Booster_T2/tools/booster_imu.cpp](part_085.md#f-568589e4e406b0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <memory>
    4  
    5  #include "booster_t2/imu_source.hpp"
    6  #include "booster_t2/profile.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  class ImuService
   11  {
   12  public:
   13      ImuSample read(
   14          StartupProfile profile) const;
   15  
   16  private:
   17      std::unique_ptr<ImuSource>
   18      createSource(
   19          StartupProfile profile) const;
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/imu_source.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class ImuService | Type, namespace or function declaration | Introduces class ImuService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ImuSample read( | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 14 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | std::unique_ptr&lt;ImuSource&gt; | Statement / continuation | Contributes std::unique_ptr&lt;ImuSource&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | createSource( | Call, signature or argument list | Uses createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createSource |
| 19 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-891821e82a263d"></a>

#### 10.838 Booster_T2/include/booster_t2/imu_source.hpp

- Package and format — · cpp · mode depends on caller. 17 lines.
- Role imu source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/imu_state.hpp](#f-b747a29ea09ccc).
- Referenced by [Booster_T2/include/booster_t2/imu_service.hpp](#f-70a85e39a78feb), [Booster_T2/include/booster_t2/mock_imu_source.hpp](#f-727c4b26d2b99e).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/imu_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class ImuSource
    8  {
    9  public:
   10      virtual ~ImuSource() = default;
   11  
   12      virtual ImuSample read() = 0;
   13  
   14      virtual const char* backendName() const = 0;
   15  };
   16  
   17  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/imu_state.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class ImuSource | Type, namespace or function declaration | Introduces class ImuSource. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~ImuSource() = default; | Assignment / declaration | Sets or initializes state with virtual ~ImuSource() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual ImuSample read() = 0; | Assignment / declaration | Sets or initializes state with virtual ImuSample read() = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | virtual const char* backendName() const = 0; | Assignment / declaration | Sets or initializes state with virtual const char* backendName() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b747a29ea09ccc"></a>

#### 10.839 Booster_T2/include/booster_t2/imu_state.hpp

- Package and format — · cpp · mode depends on caller. 84 lines.
- Role imu state — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/imu_formatter.hpp](#f-5bc658e010c99a), [Booster_T2/include/booster_t2/imu_monitor.hpp](#f-1c4a1bb03e568b), [Booster_T2/include/booster_t2/imu_source.hpp](#f-891821e82a263d), [Booster_T2/include/booster_t2/imu_store.hpp](#f-4caca75f88f75c), [Booster_T2/include/booster_t2/imu_validator.hpp](#f-efae96ae2fe425), [Booster_T2/src/core/imu_state.cpp](part_079.md#f-68a20ffe10316b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <array>
    4  #include <cstdint>
    5  #include <string>
    6  
    7  namespace booster_t2 {
    8  
    9  enum class ImuHealth
   10  {
   11      UNKNOWN = 0,
   12      OK,
   13      STALE,
   14      DISCONNECTED,
   15      INVALID,
   16      ERROR
   17  };
   18  
   19  const char* imuHealthToString(
   20      ImuHealth health);
   21  
   22  struct ImuSample
   23  {
   24      std::array<double, 3> rpy{
   25          0.0, 0.0, 0.0};
   26  
   27      std::array<double, 3> gyro{
   28          0.0, 0.0, 0.0};
   29  
   30      std::array<double, 3> acc{
   31          0.0, 0.0, 0.0};
   32  
   33      bool valid = false;
   34  
   35      bool connected = false;
   36  
   37      uint64_t timestamp_ns = 0;
   38  
   39      uint64_t sequence = 0;
   40  
   41      std::string source;
   42  
   43      std::string message;
   44  };
   45  
   46  struct ImuStatus
   47  {
   48      ImuHealth health =
   49          ImuHealth::UNKNOWN;
   50  
   51      uint64_t now_ns = 0;
   52  
   53      uint64_t timestamp_ns = 0;
   54  
   55      uint64_t age_ns = 0;
   56  
   57      uint64_t stale_threshold_ns =
   58          1000000000ULL;
   59  
   60      bool connected = false;
   61  
   62      bool valid = false;
   63  };
   64  
   65  struct ImuValidationResult
   66  {
   67      bool finite = false;
   68  
   69      bool rpy_plausible = false;
   70  
   71      bool gyro_plausible = false;
   72  
   73      bool acceleration_plausible = false;
   74  
   75      bool overall_valid = false;
   76  
   77      double gyro_norm = 0.0;
   78  
   79      double acceleration_norm = 0.0;
   80  
   81      std::string message;
   82  };
   83  
   84  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;array&gt; | Preprocessor directive | Applies #include &lt;array&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | enum class ImuHealth | Type, namespace or function declaration | Introduces enum class ImuHealth. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | OK, | Statement / continuation | Contributes OK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | STALE, | Statement / continuation | Contributes STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | DISCONNECTED, | Statement / continuation | Contributes DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | INVALID, | Statement / continuation | Contributes INVALID, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ERROR | Statement / continuation | Contributes ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const char* imuHealthToString( | Call, signature or argument list | Uses imuHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imuHealthToString |
| 20 | ImuHealth health); | Statement / continuation | Contributes ImuHealth health); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | struct ImuSample | Type, namespace or function declaration | Introduces struct ImuSample. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | std::array&lt;double, 3&gt; rpy{ | Statement / continuation | Contributes std::array&lt;double, 3&gt; rpy{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | 0.0, 0.0, 0.0}; | Statement / continuation | Contributes 0.0, 0.0, 0.0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | std::array&lt;double, 3&gt; gyro{ | Statement / continuation | Contributes std::array&lt;double, 3&gt; gyro{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | 0.0, 0.0, 0.0}; | Statement / continuation | Contributes 0.0, 0.0, 0.0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | std::array&lt;double, 3&gt; acc{ | Statement / continuation | Contributes std::array&lt;double, 3&gt; acc{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | 0.0, 0.0, 0.0}; | Statement / continuation | Contributes 0.0, 0.0, 0.0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | struct ImuStatus | Type, namespace or function declaration | Introduces struct ImuStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | ImuHealth health = | Statement / continuation | Contributes ImuHealth health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | ImuHealth::UNKNOWN; | Statement / continuation | Contributes ImuHealth::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | uint64_t now_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t now_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | uint64_t age_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t age_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | uint64_t stale_threshold_ns = | Statement / continuation | Contributes uint64_t stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | struct ImuValidationResult | Type, namespace or function declaration | Introduces struct ImuValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | bool rpy_plausible = false; | Assignment / declaration | Sets or initializes state with bool rpy_plausible = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | bool gyro_plausible = false; | Assignment / declaration | Sets or initializes state with bool gyro_plausible = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | bool acceleration_plausible = false; | Assignment / declaration | Sets or initializes state with bool acceleration_plausible = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | double gyro_norm = 0.0; | Assignment / declaration | Sets or initializes state with double gyro_norm = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | double acceleration_norm = 0.0; | Assignment / declaration | Sets or initializes state with double acceleration_norm = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4caca75f88f75c"></a>

#### 10.840 Booster_T2/include/booster_t2/imu_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role imu store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/imu_state.hpp](#f-b747a29ea09ccc).
- Referenced by [Booster_T2/src/core/imu_store.cpp](part_079.md#f-27958742d4aa14), [Booster_T2/tests/test_imu.cpp](part_083.md#f-2fad4619f45593).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/imu_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ImuStore
   10  {
   11  public:
   12      void update(
   13          const ImuSample& sample);
   14  
   15      ImuSample snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      ImuSample sample_;
   23  };
   24  
   25  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/imu_state.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ImuStore | Type, namespace or function declaration | Introduces class ImuStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const ImuSample& sample); | Statement / continuation | Contributes const ImuSample& sample); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | ImuSample snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | ImuSample sample_; | Statement / continuation | Contributes ImuSample sample_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-efae96ae2fe425"></a>

#### 10.841 Booster_T2/include/booster_t2/imu_validator.hpp

- Package and format — · cpp · mode depends on caller. 37 lines.
- Role imu validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/imu_state.hpp](#f-b747a29ea09ccc).
- Referenced by [Booster_T2/src/core/imu_validator.cpp](part_079.md#f-9bd6ef878f3fd4), [Booster_T2/tests/test_imu.cpp](part_083.md#f-2fad4619f45593), [Booster_T2/tools/booster_imu.cpp](part_085.md#f-568589e4e406b0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/imu_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct ImuValidationLimits
    8  {
    9      /*
   10       * Development-time broad limits only.
   11       *
   12       * These are not Booster hardware specifications.
   13       * Tune them later using physical measurements.
   14       */
   15  
   16      double max_abs_rpy = 20.0;
   17  
   18      double max_gyro_norm = 100.0;
   19  
   20      double max_acceleration_norm = 100.0;
   21  };
   22  
   23  class ImuValidator
   24  {
   25  public:
   26      explicit ImuValidator(
   27          const ImuValidationLimits& limits =
   28              ImuValidationLimits{});
   29  
   30      ImuValidationResult validate(
   31          const ImuSample& sample) const;
   32  
   33  private:
   34      ImuValidationLimits limits_;
   35  };
   36  
   37  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/imu_state.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct ImuValidationLimits | Type, namespace or function declaration | Introduces struct ImuValidationLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * Development-time broad limits only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * These are not Booster hardware specifications. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * Tune them later using physical measurements. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | double max_abs_rpy = 20.0; | Assignment / declaration | Sets or initializes state with double max_abs_rpy = 20.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | double max_gyro_norm = 100.0; | Assignment / declaration | Sets or initializes state with double max_gyro_norm = 100.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | double max_acceleration_norm = 100.0; | Assignment / declaration | Sets or initializes state with double max_acceleration_norm = 100.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | class ImuValidator | Type, namespace or function declaration | Introduces class ImuValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | explicit ImuValidator( | Call, signature or argument list | Uses ImuValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuValidator |
| 27 | const ImuValidationLimits& limits = | Statement / continuation | Contributes const ImuValidationLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ImuValidationLimits{}); | Statement / continuation | Contributes ImuValidationLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | ImuValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 31 | const ImuSample& sample) const; | Statement / continuation | Contributes const ImuSample& sample) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ImuValidationLimits limits_; | Statement / continuation | Contributes ImuValidationLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6ace34616bcffc"></a>

#### 10.842 Booster_T2/include/booster_t2/keyboard_teleop.hpp

- Package and format — · cpp · mode depends on caller. 45 lines.
- Role keyboard teleop — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/locomotion_supervisor.hpp](#f-9f4b437345e5ab).
- Referenced by [Booster_T2/include/booster_t2/keyboard_teleop_evaluator.hpp](#f-3d7638e3965126), [Booster_T2/include/booster_t2/keyboard_teleop_mapper.hpp](#f-a66c543dcdb0e4), [Booster_T2/src/core/keyboard_teleop.cpp](part_079.md#f-a19ef51759bd2c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  #include "booster_t2/locomotion_supervisor.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  enum class KeyboardTeleopAction
   11  {
   12      INVALID = 0,
   13      MOVE,
   14      STOP,
   15      QUIT
   16  };
   17  
   18  struct KeyboardTeleopConfig
   19  {
   20      float forward_speed_mps = 0.08F;
   21      float lateral_speed_mps = 0.06F;
   22      float yaw_rate_rad_s = 0.15F;
   23  
   24      std::uint32_t command_duration_ms = 1000;
   25  };
   26  
   27  struct KeyboardTeleopEvent
   28  {
   29      KeyboardTeleopAction action =
   30          KeyboardTeleopAction::INVALID;
   31  
   32      char key = '\0';
   33  
   34      LocomotionCommand command;
   35  
   36      bool stop_requested = false;
   37      bool quit_requested = false;
   38  
   39      std::string reason;
   40  };
   41  
   42  const char* keyboardTeleopActionToString(
   43      KeyboardTeleopAction action);
   44  
   45  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/locomotion_supervisor.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | enum class KeyboardTeleopAction | Type, namespace or function declaration | Introduces enum class KeyboardTeleopAction. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | INVALID = 0, | Assignment / declaration | Sets or initializes state with INVALID = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | MOVE, | Statement / continuation | Contributes MOVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | STOP, | Statement / continuation | Contributes STOP, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | QUIT | Statement / continuation | Contributes QUIT to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | struct KeyboardTeleopConfig | Type, namespace or function declaration | Introduces struct KeyboardTeleopConfig. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | float forward_speed_mps = 0.08F; | Assignment / declaration | Sets or initializes state with float forward_speed_mps = 0.08F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | float lateral_speed_mps = 0.06F; | Assignment / declaration | Sets or initializes state with float lateral_speed_mps = 0.06F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | float yaw_rate_rad_s = 0.15F; | Assignment / declaration | Sets or initializes state with float yaw_rate_rad_s = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | std::uint32_t command_duration_ms = 1000; | Assignment / declaration | Sets or initializes state with std::uint32_t command_duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | struct KeyboardTeleopEvent | Type, namespace or function declaration | Introduces struct KeyboardTeleopEvent. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | KeyboardTeleopAction action = | Statement / continuation | Contributes KeyboardTeleopAction action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | KeyboardTeleopAction::INVALID; | Statement / continuation | Contributes KeyboardTeleopAction::INVALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | char key = '\\0'; | Assignment / declaration | Sets or initializes state with char key = '\\0';. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | LocomotionCommand command; | Statement / continuation | Contributes LocomotionCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | bool stop_requested = false; | Assignment / declaration | Sets or initializes state with bool stop_requested = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | bool quit_requested = false; | Assignment / declaration | Sets or initializes state with bool quit_requested = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | const char* keyboardTeleopActionToString( | Call, signature or argument list | Uses keyboardTeleopActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | keyboardTeleopActionToString |
| 43 | KeyboardTeleopAction action); | Statement / continuation | Contributes KeyboardTeleopAction action); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-3d7638e3965126"></a>

#### 10.843 Booster_T2/include/booster_t2/keyboard_teleop_evaluator.hpp

- Package and format — · cpp · mode depends on caller. 33 lines.
- Role keyboard teleop evaluator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/keyboard_teleop.hpp](#f-6ace34616bcffc).
- Referenced by [Booster_T2/include/booster_t2/keyboard_teleop_formatter.hpp](#f-b450c234b6580c), [Booster_T2/src/core/keyboard_teleop_evaluator.cpp](part_079.md#f-65beb10ebcaa1c), [Booster_T2/tests/test_keyboard_teleop.cpp](part_083.md#f-f8d574c11537ed), [Booster_T2/tools/booster_keyboard_map.cpp](part_085.md#f-100fcfdf229fa9), [Booster_T2/tools/booster_keyboard_teleop.cpp](part_085.md#f-750406533660a8).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/keyboard_teleop.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  struct KeyboardTeleopDecision
   10  {
   11      KeyboardTeleopEvent event;
   12  
   13      bool supervisor_evaluated = false;
   14      bool motion_authorized = false;
   15  
   16      bool stop_required = false;
   17      bool quit_requested = false;
   18  
   19      LocomotionSupervisorDecision
   20          supervisor_decision;
   21  
   22      std::string reason;
   23  };
   24  
   25  class KeyboardTeleopEvaluator
   26  {
   27  public:
   28      KeyboardTeleopDecision evaluate(
   29          const KeyboardTeleopEvent& event,
   30          const LocomotionSupervisorContext& context) const;
   31  };
   32  
   33  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/keyboard_teleop.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | struct KeyboardTeleopDecision | Type, namespace or function declaration | Introduces struct KeyboardTeleopDecision. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | KeyboardTeleopEvent event; | Statement / continuation | Contributes KeyboardTeleopEvent event; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | bool supervisor_evaluated = false; | Assignment / declaration | Sets or initializes state with bool supervisor_evaluated = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | bool motion_authorized = false; | Assignment / declaration | Sets or initializes state with bool motion_authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | bool stop_required = false; | Assignment / declaration | Sets or initializes state with bool stop_required = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | bool quit_requested = false; | Assignment / declaration | Sets or initializes state with bool quit_requested = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | LocomotionSupervisorDecision | Statement / continuation | Contributes LocomotionSupervisorDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | supervisor_decision; | Statement / continuation | Contributes supervisor_decision; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | class KeyboardTeleopEvaluator | Type, namespace or function declaration | Introduces class KeyboardTeleopEvaluator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | KeyboardTeleopDecision evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 29 | const KeyboardTeleopEvent& event, | Statement / continuation | Contributes const KeyboardTeleopEvent& event, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | const LocomotionSupervisorContext& context) const; | Statement / continuation | Contributes const LocomotionSupervisorContext& context) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b450c234b6580c"></a>

#### 10.844 Booster_T2/include/booster_t2/keyboard_teleop_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role keyboard teleop formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/keyboard_teleop_evaluator.hpp](#f-3d7638e3965126).
- Referenced by [Booster_T2/src/core/keyboard_teleop_formatter.cpp](part_079.md#f-35534cf30a3c25), [Booster_T2/tests/test_keyboard_teleop.cpp](part_083.md#f-f8d574c11537ed), [Booster_T2/tools/booster_keyboard_map.cpp](part_085.md#f-100fcfdf229fa9), [Booster_T2/tools/booster_keyboard_teleop.cpp](part_085.md#f-750406533660a8).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/keyboard_teleop_evaluator.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class KeyboardTeleopFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const KeyboardTeleopDecision& decision) const;
   14  
   15      std::string toJson(
   16          const KeyboardTeleopDecision& decision) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/keyboard_teleop_evaluator.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_evaluator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class KeyboardTeleopFormatter | Type, namespace or function declaration | Introduces class KeyboardTeleopFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const KeyboardTeleopDecision& decision) const; | Statement / continuation | Contributes const KeyboardTeleopDecision& decision) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const KeyboardTeleopDecision& decision) const; | Statement / continuation | Contributes const KeyboardTeleopDecision& decision) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a66c543dcdb0e4"></a>

#### 10.845 Booster_T2/include/booster_t2/keyboard_teleop_mapper.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role keyboard teleop mapper — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/keyboard_teleop.hpp](#f-6ace34616bcffc).
- Referenced by [Booster_T2/src/core/keyboard_teleop_mapper.cpp](part_079.md#f-93cc59599c0f6c), [Booster_T2/tests/test_keyboard_teleop.cpp](part_083.md#f-f8d574c11537ed), [Booster_T2/tools/booster_keyboard_map.cpp](part_085.md#f-100fcfdf229fa9), [Booster_T2/tools/booster_keyboard_teleop.cpp](part_085.md#f-750406533660a8).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/keyboard_teleop.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class KeyboardTeleopMapper
    8  {
    9  public:
   10      explicit KeyboardTeleopMapper(
   11          KeyboardTeleopConfig config = {});
   12  
   13      KeyboardTeleopEvent map(
   14          char key) const;
   15  
   16      const KeyboardTeleopConfig& config() const;
   17  
   18  private:
   19      KeyboardTeleopConfig config_;
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/keyboard_teleop.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class KeyboardTeleopMapper | Type, namespace or function declaration | Introduces class KeyboardTeleopMapper. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | explicit KeyboardTeleopMapper( | Call, signature or argument list | Uses KeyboardTeleopMapper in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | KeyboardTeleopMapper |
| 11 | KeyboardTeleopConfig config = {}); | Assignment / declaration | Sets or initializes state with KeyboardTeleopConfig config = {});. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | KeyboardTeleopEvent map( | Call, signature or argument list | Uses map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | map |
| 14 | char key) const; | Statement / continuation | Contributes char key) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | const KeyboardTeleopConfig& config() const; | Call, signature or argument list | Uses config in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | KeyboardTeleopConfig config_; | Statement / continuation | Contributes KeyboardTeleopConfig config_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ce4c88dd90eb1e"></a>

#### 10.846 Booster_T2/include/booster_t2/lateral_motion.hpp

- Package and format — · cpp · mode depends on caller. 71 lines.
- Role lateral motion — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/lateral_motion_formatter.hpp](#f-dc9101169615fb), [Booster_T2/include/booster_t2/lateral_motion_gate.hpp](#f-a8456b10977b97), [Booster_T2/include/booster_t2/lateral_motion_service.hpp](#f-9c4bf6a7f34ffb), [Booster_T2/include/booster_t2/lateral_motion_store.hpp](#f-454ad640adb7aa), [Booster_T2/include/booster_t2/lateral_motion_validator.hpp](#f-51cee108aba957), [Booster_T2/include/booster_t2/mock_lateral_motion_controller.hpp](#f-ce32e6818ccace), [Booster_T2/src/core/lateral_motion.cpp](part_079.md#f-4afb63db42bef2).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class LateralDirection
    9  {
   10      STOP = 0,
   11      LEFT,
   12      RIGHT
   13  };
   14  
   15  enum class LateralMotionStatus
   16  {
   17      UNKNOWN = 0,
   18      BLOCKED,
   19      SUCCESS,
   20      INVALID_REQUEST,
   21      SERVICE_UNAVAILABLE,
   22      RPC_ERROR,
   23      HARDWARE_UNAVAILABLE
   24  };
   25  
   26  const char* lateralDirectionToString(
   27      LateralDirection direction);
   28  
   29  const char* lateralMotionStatusToString(
   30      LateralMotionStatus status);
   31  
   32  struct LateralMotionRequest
   33  {
   34      LateralDirection direction =
   35          LateralDirection::STOP;
   36  
   37      float speed_mps = 0.0F;
   38  
   39      uint32_t duration_ms = 0;
   40  
   41      bool enable_hardware = false;
   42      bool enable_commands = false;
   43      bool explicit_execute = false;
   44  };
   45  
   46  struct LateralMotionResult
   47  {
   48      LateralDirection direction =
   49          LateralDirection::STOP;
   50  
   51      LateralMotionStatus status =
   52          LateralMotionStatus::UNKNOWN;
   53  
   54      bool command_authorized = false;
   55      bool command_sent = false;
   56      bool stop_sent = false;
   57  
   58      float requested_speed_mps = 0.0F;
   59      float commanded_vy_mps = 0.0F;
   60  
   61      uint32_t duration_ms = 0;
   62  
   63      int32_t walking_mode_rpc_code = -1;
   64      int32_t move_rpc_code = -1;
   65      int32_t stop_rpc_code = -1;
   66  
   67      std::string backend;
   68      std::string message;
   69  };
   70  
   71  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | enum class LateralDirection | Type, namespace or function declaration | Introduces enum class LateralDirection. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | STOP = 0, | Assignment / declaration | Sets or initializes state with STOP = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | LEFT, | Statement / continuation | Contributes LEFT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | RIGHT | Statement / continuation | Contributes RIGHT to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | enum class LateralMotionStatus | Type, namespace or function declaration | Introduces enum class LateralMotionStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | BLOCKED, | Statement / continuation | Contributes BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | SUCCESS, | Statement / continuation | Contributes SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | INVALID_REQUEST, | Statement / continuation | Contributes INVALID_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | RPC_ERROR, | Statement / continuation | Contributes RPC_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | HARDWARE_UNAVAILABLE | Statement / continuation | Contributes HARDWARE_UNAVAILABLE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | const char* lateralDirectionToString( | Call, signature or argument list | Uses lateralDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lateralDirectionToString |
| 27 | LateralDirection direction); | Statement / continuation | Contributes LateralDirection direction); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | const char* lateralMotionStatusToString( | Call, signature or argument list | Uses lateralMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lateralMotionStatusToString |
| 30 | LateralMotionStatus status); | Statement / continuation | Contributes LateralMotionStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | struct LateralMotionRequest | Type, namespace or function declaration | Introduces struct LateralMotionRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | LateralDirection direction = | Statement / continuation | Contributes LateralDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | LateralDirection::STOP; | Statement / continuation | Contributes LateralDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | float speed_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float speed_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | struct LateralMotionResult | Type, namespace or function declaration | Introduces struct LateralMotionResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | LateralDirection direction = | Statement / continuation | Contributes LateralDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | LateralDirection::STOP; | Statement / continuation | Contributes LateralDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | LateralMotionStatus status = | Statement / continuation | Contributes LateralMotionStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | LateralMotionStatus::UNKNOWN; | Statement / continuation | Contributes LateralMotionStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | bool command_authorized = false; | Assignment / declaration | Sets or initializes state with bool command_authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | bool command_sent = false; | Assignment / declaration | Sets or initializes state with bool command_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | bool stop_sent = false; | Assignment / declaration | Sets or initializes state with bool stop_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | float requested_speed_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float requested_speed_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | float commanded_vy_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float commanded_vy_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | int32_t walking_mode_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t walking_mode_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | int32_t move_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t move_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | int32_t stop_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t stop_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-dc9101169615fb"></a>

#### 10.847 Booster_T2/include/booster_t2/lateral_motion_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role lateral motion formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/lateral_motion.hpp](#f-ce4c88dd90eb1e).
- Referenced by [Booster_T2/src/core/lateral_motion_formatter.cpp](part_079.md#f-c3ee4d7d1f03ab), [Booster_T2/tests/test_lateral_motion.cpp](part_083.md#f-ff91178ad01cd8), [Booster_T2/tools/booster_lateral_motion.cpp](part_085.md#f-ef4880a407ad70).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/lateral_motion.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class LateralMotionFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const LateralMotionResult& result) const;
   14  
   15      std::string toJson(
   16          const LateralMotionResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/lateral_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class LateralMotionFormatter | Type, namespace or function declaration | Introduces class LateralMotionFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const LateralMotionResult& result) const; | Statement / continuation | Contributes const LateralMotionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const LateralMotionResult& result) const; | Statement / continuation | Contributes const LateralMotionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a8456b10977b97"></a>

#### 10.848 Booster_T2/include/booster_t2/lateral_motion_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role lateral motion gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/lateral_motion.hpp](#f-ce4c88dd90eb1e).
- Referenced by [Booster_T2/src/core/lateral_motion_gate.cpp](part_079.md#f-1806c667134d32), [Booster_T2/src/core/mock_lateral_motion_controller.cpp](part_080.md#f-5286db521dd20c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/lateral_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class LateralMotionGate
    8  {
    9  public:
   10      bool authorized(
   11          const LateralMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/lateral_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class LateralMotionGate | Type, namespace or function declaration | Introduces class LateralMotionGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool authorized( | Call, signature or argument list | Uses authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | authorized |
| 11 | const LateralMotionRequest& request) const; | Statement / continuation | Contributes const LateralMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9c4bf6a7f34ffb"></a>

#### 10.849 Booster_T2/include/booster_t2/lateral_motion_service.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role lateral motion service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/lateral_motion.hpp](#f-ce4c88dd90eb1e).
- Referenced by [Booster_T2/src/core/lateral_motion_service.cpp](part_079.md#f-4d22b64d13a67c), [Booster_T2/tests/test_lateral_motion.cpp](part_083.md#f-ff91178ad01cd8), [Booster_T2/tools/booster_lateral_motion.cpp](part_085.md#f-ef4880a407ad70).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/lateral_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class LateralMotionService
    8  {
    9  public:
   10      LateralMotionResult executeMock(
   11          const LateralMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/lateral_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class LateralMotionService | Type, namespace or function declaration | Introduces class LateralMotionService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | LateralMotionResult executeMock( | Call, signature or argument list | Uses executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executeMock |
| 11 | const LateralMotionRequest& request) const; | Statement / continuation | Contributes const LateralMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-454ad640adb7aa"></a>

#### 10.850 Booster_T2/include/booster_t2/lateral_motion_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role lateral motion store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/lateral_motion.hpp](#f-ce4c88dd90eb1e).
- Referenced by [Booster_T2/src/core/lateral_motion_store.cpp](part_079.md#f-27f51611380b18), [Booster_T2/tests/test_lateral_motion.cpp](part_083.md#f-ff91178ad01cd8).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/lateral_motion.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class LateralMotionStore
   10  {
   11  public:
   12      void update(
   13          const LateralMotionResult& result);
   14  
   15      LateralMotionResult snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      LateralMotionResult result_;
   23  };
   24  
   25  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/lateral_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class LateralMotionStore | Type, namespace or function declaration | Introduces class LateralMotionStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const LateralMotionResult& result); | Statement / continuation | Contributes const LateralMotionResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | LateralMotionResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | LateralMotionResult result_; | Statement / continuation | Contributes LateralMotionResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-51cee108aba957"></a>

#### 10.851 Booster_T2/include/booster_t2/lateral_motion_validator.hpp

- Package and format — · cpp · mode depends on caller. 43 lines.
- Role lateral motion validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/lateral_motion.hpp](#f-ce4c88dd90eb1e).
- Referenced by [Booster_T2/src/core/lateral_motion_validator.cpp](part_079.md#f-0796c6529c1b4f), [Booster_T2/src/core/mock_lateral_motion_controller.cpp](part_080.md#f-5286db521dd20c), [Booster_T2/tests/test_speed_limits.cpp](part_084.md#f-bd28e99dc7b4d1).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/lateral_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct LateralMotionValidationLimits
    8  {
    9      /*
   10       * Application development-test limits.
   11       * NOT Booster T2 hardware limits.
   12       */
   13      float max_test_speed_mps = 0.50F;
   14  
   15      uint32_t max_test_duration_ms = 3000;
   16  };
   17  
   18  struct LateralMotionValidationResult
   19  {
   20      bool direction_valid = false;
   21      bool speed_valid = false;
   22      bool duration_valid = false;
   23  
   24      bool overall_valid = false;
   25  
   26      std::string message;
   27  };
   28  
   29  class LateralMotionValidator
   30  {
   31  public:
   32      explicit LateralMotionValidator(
   33          const LateralMotionValidationLimits& limits =
   34              LateralMotionValidationLimits{});
   35  
   36      LateralMotionValidationResult validate(
   37          const LateralMotionRequest& request) const;
   38  
   39  private:
   40      LateralMotionValidationLimits limits_;
   41  };
   42  
   43  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/lateral_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct LateralMotionValidationLimits | Type, namespace or function declaration | Introduces struct LateralMotionValidationLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * Application development-test limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * NOT Booster T2 hardware limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | float max_test_speed_mps = 0.50F; | Assignment / declaration | Sets or initializes state with float max_test_speed_mps = 0.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | uint32_t max_test_duration_ms = 3000; | Assignment / declaration | Sets or initializes state with uint32_t max_test_duration_ms = 3000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | struct LateralMotionValidationResult | Type, namespace or function declaration | Introduces struct LateralMotionValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | bool direction_valid = false; | Assignment / declaration | Sets or initializes state with bool direction_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | bool speed_valid = false; | Assignment / declaration | Sets or initializes state with bool speed_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | bool duration_valid = false; | Assignment / declaration | Sets or initializes state with bool duration_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | class LateralMotionValidator | Type, namespace or function declaration | Introduces class LateralMotionValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | explicit LateralMotionValidator( | Call, signature or argument list | Uses LateralMotionValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionValidator |
| 33 | const LateralMotionValidationLimits& limits = | Statement / continuation | Contributes const LateralMotionValidationLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | LateralMotionValidationLimits{}); | Statement / continuation | Contributes LateralMotionValidationLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | LateralMotionValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 37 | const LateralMotionRequest& request) const; | Statement / continuation | Contributes const LateralMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | LateralMotionValidationLimits limits_; | Statement / continuation | Contributes LateralMotionValidationLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a3d4104c7451eb"></a>

#### 10.852 Booster_T2/include/booster_t2/linear_motion.hpp

- Package and format — · cpp · mode depends on caller. 72 lines.
- Role linear motion — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/linear_motion_formatter.hpp](#f-76504c894b7268), [Booster_T2/include/booster_t2/linear_motion_gate.hpp](#f-3cc2e0d298cc97), [Booster_T2/include/booster_t2/linear_motion_service.hpp](#f-ccaf4f1505453c), [Booster_T2/include/booster_t2/linear_motion_store.hpp](#f-f15a9d24a21501), [Booster_T2/include/booster_t2/linear_motion_validator.hpp](#f-154adfab525797), [Booster_T2/include/booster_t2/mock_linear_motion_controller.hpp](#f-59fddc90554423), [Booster_T2/src/core/linear_motion.cpp](part_079.md#f-66964977bed4f4).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class LinearMotionDirection
    9  {
   10      STOP = 0,
   11      FORWARD,
   12      BACKWARD
   13  };
   14  
   15  enum class LinearMotionStatus
   16  {
   17      UNKNOWN = 0,
   18      READY,
   19      BLOCKED,
   20      SUCCESS,
   21      INVALID_REQUEST,
   22      SERVICE_UNAVAILABLE,
   23      RPC_ERROR,
   24      HARDWARE_UNAVAILABLE
   25  };
   26  
   27  const char* linearMotionDirectionToString(
   28      LinearMotionDirection direction);
   29  
   30  const char* linearMotionStatusToString(
   31      LinearMotionStatus status);
   32  
   33  struct LinearMotionRequest
   34  {
   35      LinearMotionDirection direction =
   36          LinearMotionDirection::STOP;
   37  
   38      float speed_mps = 0.0F;
   39  
   40      uint32_t duration_ms = 0;
   41  
   42      bool enable_hardware = false;
   43      bool enable_commands = false;
   44      bool explicit_execute = false;
   45  };
   46  
   47  struct LinearMotionResult
   48  {
   49      LinearMotionDirection direction =
   50          LinearMotionDirection::STOP;
   51  
   52      LinearMotionStatus status =
   53          LinearMotionStatus::UNKNOWN;
   54  
   55      bool command_authorized = false;
   56      bool command_sent = false;
   57      bool stop_sent = false;
   58  
   59      float requested_speed_mps = 0.0F;
   60      float commanded_vx_mps = 0.0F;
   61  
   62      uint32_t duration_ms = 0;
   63  
   64      int32_t walking_mode_rpc_code = -1;
   65      int32_t move_rpc_code = -1;
   66      int32_t stop_rpc_code = -1;
   67  
   68      std::string backend;
   69      std::string message;
   70  };
   71  
   72  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | enum class LinearMotionDirection | Type, namespace or function declaration | Introduces enum class LinearMotionDirection. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | STOP = 0, | Assignment / declaration | Sets or initializes state with STOP = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | FORWARD, | Statement / continuation | Contributes FORWARD, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | BACKWARD | Statement / continuation | Contributes BACKWARD to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | enum class LinearMotionStatus | Type, namespace or function declaration | Introduces enum class LinearMotionStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | READY, | Statement / continuation | Contributes READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | BLOCKED, | Statement / continuation | Contributes BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | SUCCESS, | Statement / continuation | Contributes SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | INVALID_REQUEST, | Statement / continuation | Contributes INVALID_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | RPC_ERROR, | Statement / continuation | Contributes RPC_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | HARDWARE_UNAVAILABLE | Statement / continuation | Contributes HARDWARE_UNAVAILABLE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | const char* linearMotionDirectionToString( | Call, signature or argument list | Uses linearMotionDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linearMotionDirectionToString |
| 28 | LinearMotionDirection direction); | Statement / continuation | Contributes LinearMotionDirection direction); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | const char* linearMotionStatusToString( | Call, signature or argument list | Uses linearMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linearMotionStatusToString |
| 31 | LinearMotionStatus status); | Statement / continuation | Contributes LinearMotionStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | struct LinearMotionRequest | Type, namespace or function declaration | Introduces struct LinearMotionRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | LinearMotionDirection direction = | Statement / continuation | Contributes LinearMotionDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | LinearMotionDirection::STOP; | Statement / continuation | Contributes LinearMotionDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | float speed_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float speed_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | struct LinearMotionResult | Type, namespace or function declaration | Introduces struct LinearMotionResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | LinearMotionDirection direction = | Statement / continuation | Contributes LinearMotionDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | LinearMotionDirection::STOP; | Statement / continuation | Contributes LinearMotionDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | LinearMotionStatus status = | Statement / continuation | Contributes LinearMotionStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | LinearMotionStatus::UNKNOWN; | Statement / continuation | Contributes LinearMotionStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | bool command_authorized = false; | Assignment / declaration | Sets or initializes state with bool command_authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | bool command_sent = false; | Assignment / declaration | Sets or initializes state with bool command_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | bool stop_sent = false; | Assignment / declaration | Sets or initializes state with bool stop_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | float requested_speed_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float requested_speed_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | float commanded_vx_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float commanded_vx_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | int32_t walking_mode_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t walking_mode_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | int32_t move_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t move_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | int32_t stop_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t stop_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-76504c894b7268"></a>

#### 10.853 Booster_T2/include/booster_t2/linear_motion_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role linear motion formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/linear_motion.hpp](#f-a3d4104c7451eb).
- Referenced by [Booster_T2/src/core/linear_motion_formatter.cpp](part_079.md#f-9162265e47bc4c), [Booster_T2/tests/test_linear_motion.cpp](part_083.md#f-813899cc45f325), [Booster_T2/tools/booster_linear_motion.cpp](part_085.md#f-587b8d0d65a8ba).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/linear_motion.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class LinearMotionFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const LinearMotionResult& result) const;
   14  
   15      std::string toJson(
   16          const LinearMotionResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/linear_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class LinearMotionFormatter | Type, namespace or function declaration | Introduces class LinearMotionFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const LinearMotionResult& result) const; | Statement / continuation | Contributes const LinearMotionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const LinearMotionResult& result) const; | Statement / continuation | Contributes const LinearMotionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-3cc2e0d298cc97"></a>

#### 10.854 Booster_T2/include/booster_t2/linear_motion_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role linear motion gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/linear_motion.hpp](#f-a3d4104c7451eb).
- Referenced by [Booster_T2/src/core/linear_motion_gate.cpp](part_079.md#f-a2f3254eea3597), [Booster_T2/src/core/mock_linear_motion_controller.cpp](part_080.md#f-80d134829f7abe).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/linear_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class LinearMotionGate
    8  {
    9  public:
   10      bool authorized(
   11          const LinearMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/linear_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class LinearMotionGate | Type, namespace or function declaration | Introduces class LinearMotionGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool authorized( | Call, signature or argument list | Uses authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | authorized |
| 11 | const LinearMotionRequest& request) const; | Statement / continuation | Contributes const LinearMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ccaf4f1505453c"></a>

#### 10.855 Booster_T2/include/booster_t2/linear_motion_service.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role linear motion service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/linear_motion.hpp](#f-a3d4104c7451eb).
- Referenced by [Booster_T2/src/core/linear_motion_service.cpp](part_079.md#f-f679f2c40f9e17), [Booster_T2/tests/test_linear_motion.cpp](part_083.md#f-813899cc45f325), [Booster_T2/tools/booster_linear_motion.cpp](part_085.md#f-587b8d0d65a8ba).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/linear_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class LinearMotionService
    8  {
    9  public:
   10      LinearMotionResult executeMock(
   11          const LinearMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/linear_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class LinearMotionService | Type, namespace or function declaration | Introduces class LinearMotionService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | LinearMotionResult executeMock( | Call, signature or argument list | Uses executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executeMock |
| 11 | const LinearMotionRequest& request) const; | Statement / continuation | Contributes const LinearMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f15a9d24a21501"></a>

#### 10.856 Booster_T2/include/booster_t2/linear_motion_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role linear motion store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/linear_motion.hpp](#f-a3d4104c7451eb).
- Referenced by [Booster_T2/src/core/linear_motion_store.cpp](part_079.md#f-8dec60d6722f61), [Booster_T2/tests/test_linear_motion.cpp](part_083.md#f-813899cc45f325).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/linear_motion.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class LinearMotionStore
   10  {
   11  public:
   12      void update(
   13          const LinearMotionResult& result);
   14  
   15      LinearMotionResult snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      LinearMotionResult result_;
   23  };
   24  
   25  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/linear_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class LinearMotionStore | Type, namespace or function declaration | Introduces class LinearMotionStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const LinearMotionResult& result); | Statement / continuation | Contributes const LinearMotionResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | LinearMotionResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | LinearMotionResult result_; | Statement / continuation | Contributes LinearMotionResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-154adfab525797"></a>

#### 10.857 Booster_T2/include/booster_t2/linear_motion_validator.hpp

- Package and format — · cpp · mode depends on caller. 43 lines.
- Role linear motion validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/linear_motion.hpp](#f-a3d4104c7451eb).
- Referenced by [Booster_T2/src/core/linear_motion_validator.cpp](part_079.md#f-06e76a4f374ad9), [Booster_T2/src/core/mock_linear_motion_controller.cpp](part_080.md#f-80d134829f7abe), [Booster_T2/tests/test_linear_motion.cpp](part_083.md#f-813899cc45f325), [Booster_T2/tests/test_speed_limits.cpp](part_084.md#f-bd28e99dc7b4d1).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/linear_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct LinearMotionValidationLimits
    8  {
    9      /*
   10       * Development-test limits for this application.
   11       * These are NOT Booster T2 hardware limits.
   12       */
   13      float max_test_speed_mps = 1.50F;
   14  
   15      uint32_t max_test_duration_ms = 3000;
   16  };
   17  
   18  struct LinearMotionValidationResult
   19  {
   20      bool direction_valid = false;
   21      bool speed_valid = false;
   22      bool duration_valid = false;
   23  
   24      bool overall_valid = false;
   25  
   26      std::string message;
   27  };
   28  
   29  class LinearMotionValidator
   30  {
   31  public:
   32      explicit LinearMotionValidator(
   33          const LinearMotionValidationLimits& limits =
   34              LinearMotionValidationLimits{});
   35  
   36      LinearMotionValidationResult validate(
   37          const LinearMotionRequest& request) const;
   38  
   39  private:
   40      LinearMotionValidationLimits limits_;
   41  };
   42  
   43  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/linear_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct LinearMotionValidationLimits | Type, namespace or function declaration | Introduces struct LinearMotionValidationLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * Development-test limits for this application. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * These are NOT Booster T2 hardware limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | float max_test_speed_mps = 1.50F; | Assignment / declaration | Sets or initializes state with float max_test_speed_mps = 1.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | uint32_t max_test_duration_ms = 3000; | Assignment / declaration | Sets or initializes state with uint32_t max_test_duration_ms = 3000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | struct LinearMotionValidationResult | Type, namespace or function declaration | Introduces struct LinearMotionValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | bool direction_valid = false; | Assignment / declaration | Sets or initializes state with bool direction_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | bool speed_valid = false; | Assignment / declaration | Sets or initializes state with bool speed_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | bool duration_valid = false; | Assignment / declaration | Sets or initializes state with bool duration_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | class LinearMotionValidator | Type, namespace or function declaration | Introduces class LinearMotionValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | explicit LinearMotionValidator( | Call, signature or argument list | Uses LinearMotionValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionValidator |
| 33 | const LinearMotionValidationLimits& limits = | Statement / continuation | Contributes const LinearMotionValidationLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | LinearMotionValidationLimits{}); | Statement / continuation | Contributes LinearMotionValidationLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | LinearMotionValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 37 | const LinearMotionRequest& request) const; | Statement / continuation | Contributes const LinearMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | LinearMotionValidationLimits limits_; | Statement / continuation | Contributes LinearMotionValidationLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a8d39da4b5e727"></a>

#### 10.858 Booster_T2/include/booster_t2/linux_gamepad.hpp

- Package and format — · cpp · mode depends on caller. 39 lines.
- Role linux gamepad — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gamepad_teleop.hpp](#f-2b6a9397cc1722).
- Referenced by [Booster_T2/src/core/linux_gamepad.cpp](part_079.md#f-2e8ea02cfc20d4), [Booster_T2/tests/test_gamepad_teleop.cpp](part_083.md#f-3c26f1e2109323).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <vector>
    5  
    6  #include "booster_t2/gamepad_teleop.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  class LinuxGamepadState
   11  {
   12  public:
   13      LinuxGamepadState(
   14          std::size_t axis_count,
   15          std::size_t button_count);
   16  
   17      bool applyAxis(
   18          std::uint8_t number,
   19          std::int16_t raw_value);
   20  
   21      bool applyButton(
   22          std::uint8_t number,
   23          std::int16_t raw_value);
   24  
   25      GamepadState toTeleopState(
   26          const GamepadMapping& mapping) const;
   27  
   28      void setConnected(bool connected);
   29      void setReadOk(bool read_ok);
   30  
   31  private:
   32      std::vector<std::int16_t> axes_;
   33      std::vector<bool> buttons_;
   34  
   35      bool connected_ = true;
   36      bool read_ok_ = true;
   37  };
   38  
   39  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/gamepad_teleop.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class LinuxGamepadState | Type, namespace or function declaration | Introduces class LinuxGamepadState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | LinuxGamepadState( | Call, signature or argument list | Uses LinuxGamepadState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinuxGamepadState |
| 14 | std::size_t axis_count, | Statement / continuation | Contributes std::size_t axis_count, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | std::size_t button_count); | Statement / continuation | Contributes std::size_t button_count); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | bool applyAxis( | Call, signature or argument list | Uses applyAxis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | applyAxis |
| 18 | std::uint8_t number, | Statement / continuation | Contributes std::uint8_t number, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | std::int16_t raw_value); | Statement / continuation | Contributes std::int16_t raw_value); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | bool applyButton( | Call, signature or argument list | Uses applyButton in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | applyButton |
| 22 | std::uint8_t number, | Statement / continuation | Contributes std::uint8_t number, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | std::int16_t raw_value); | Statement / continuation | Contributes std::int16_t raw_value); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | GamepadState toTeleopState( | Call, signature or argument list | Uses toTeleopState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toTeleopState |
| 26 | const GamepadMapping& mapping) const; | Statement / continuation | Contributes const GamepadMapping& mapping) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | void setConnected(bool connected); | Call, signature or argument list | Uses setConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setConnected |
| 29 | void setReadOk(bool read_ok); | Call, signature or argument list | Uses setReadOk in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setReadOk |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | std::vector&lt;std::int16_t&gt; axes_; | Statement / continuation | Contributes std::vector&lt;std::int16_t&gt; axes_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | std::vector&lt;bool&gt; buttons_; | Statement / continuation | Contributes std::vector&lt;bool&gt; buttons_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | bool connected_ = true; | Assignment / declaration | Sets or initializes state with bool connected_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | bool read_ok_ = true; | Assignment / declaration | Sets or initializes state with bool read_ok_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9f4b437345e5ab"></a>

#### 10.859 Booster_T2/include/booster_t2/locomotion_supervisor.hpp

- Package and format — · cpp · mode depends on caller. 98 lines.
- Role locomotion supervisor — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/gamepad_teleop.hpp](#f-2b6a9397cc1722), [Booster_T2/include/booster_t2/keyboard_teleop.hpp](#f-6ace34616bcffc), [Booster_T2/include/booster_t2/locomotion_supervisor_formatter.hpp](#f-ad8f6c953134be), [Booster_T2/src/core/locomotion_supervisor.cpp](part_079.md#f-6494f1b9f5007a), [Booster_T2/tests/test_locomotion_supervisor.cpp](part_083.md#f-7ba9b76bc47d77), [Booster_T2/tests/test_speed_limits.cpp](part_084.md#f-bd28e99dc7b4d1), [Booster_T2/tools/booster_locomotion_supervisor.cpp](part_085.md#f-82ad88d3917593), [Booster_T2/tools/booster_real_supervised_motion_probe.cpp](part_088.md#f-71f2ceee24bb5f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class LocomotionSupervisorStatus
    9  {
   10      UNKNOWN = 0,
   11      AUTHORIZED,
   12      BLOCKED_HARDWARE_DISABLED,
   13      BLOCKED_COMMANDS_DISABLED,
   14      BLOCKED_NO_EXPLICIT_EXECUTE,
   15      BLOCKED_DEADMAN_RELEASED,
   16      BLOCKED_SERVICE_UNAVAILABLE,
   17      BLOCKED_STATE_NOT_FRESH,
   18      BLOCKED_MODE_QUERY_INVALID,
   19      BLOCKED_NOT_WALKING,
   20      BLOCKED_NONFINITE,
   21      BLOCKED_LIMIT,
   22      BLOCKED_DURATION
   23  };
   24  
   25  const char* locomotionSupervisorStatusToString(
   26      LocomotionSupervisorStatus status);
   27  
   28  struct LocomotionCommand
   29  {
   30      float vx_mps = 0.0F;
   31      float vy_mps = 0.0F;
   32      float vyaw_rad_s = 0.0F;
   33  
   34      uint32_t duration_ms = 0;
   35  };
   36  
   37  struct LocomotionSupervisorContext
   38  {
   39      bool enable_hardware = false;
   40      bool enable_commands = false;
   41      bool explicit_execute = false;
   42  
   43      bool operator_deadman = false;
   44  
   45      bool service_available = false;
   46  
   47      bool state_fresh = false;
   48  
   49      bool mode_query_valid = false;
   50  
   51      int current_mode = -1;
   52  };
   53  
   54  struct LocomotionSupervisorLimits
   55  {
   56      /*
   57       * Application development-test limits.
   58       * NOT Booster T2 hardware limits.
   59       */
   60      float max_abs_vx_mps = 1.50F;
   61      float max_abs_vy_mps = 0.50F;
   62      float max_abs_vyaw_rad_s = 1.00F;
   63  
   64      uint32_t max_duration_ms = 3000;
   65  };
   66  
   67  struct LocomotionSupervisorDecision
   68  {
   69      LocomotionSupervisorStatus status =
   70          LocomotionSupervisorStatus::UNKNOWN;
   71  
   72      bool authorized = false;
   73  
   74      bool finite = false;
   75      bool limits_ok = false;
   76      bool duration_ok = false;
   77  
   78      LocomotionCommand command;
   79  
   80      std::string reason;
   81  };
   82  
   83  class LocomotionSupervisor
   84  {
   85  public:
   86      explicit LocomotionSupervisor(
   87          const LocomotionSupervisorLimits& limits =
   88              LocomotionSupervisorLimits{});
   89  
   90      LocomotionSupervisorDecision evaluate(
   91          const LocomotionCommand& command,
   92          const LocomotionSupervisorContext& context) const;
   93  
   94  private:
   95      LocomotionSupervisorLimits limits_;
   96  };
   97  
   98  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | enum class LocomotionSupervisorStatus | Type, namespace or function declaration | Introduces enum class LocomotionSupervisorStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | AUTHORIZED, | Statement / continuation | Contributes AUTHORIZED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | BLOCKED_HARDWARE_DISABLED, | Statement / continuation | Contributes BLOCKED_HARDWARE_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | BLOCKED_COMMANDS_DISABLED, | Statement / continuation | Contributes BLOCKED_COMMANDS_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | BLOCKED_NO_EXPLICIT_EXECUTE, | Statement / continuation | Contributes BLOCKED_NO_EXPLICIT_EXECUTE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | BLOCKED_DEADMAN_RELEASED, | Statement / continuation | Contributes BLOCKED_DEADMAN_RELEASED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | BLOCKED_SERVICE_UNAVAILABLE, | Statement / continuation | Contributes BLOCKED_SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | BLOCKED_STATE_NOT_FRESH, | Statement / continuation | Contributes BLOCKED_STATE_NOT_FRESH, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | BLOCKED_MODE_QUERY_INVALID, | Statement / continuation | Contributes BLOCKED_MODE_QUERY_INVALID, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | BLOCKED_NOT_WALKING, | Statement / continuation | Contributes BLOCKED_NOT_WALKING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | BLOCKED_NONFINITE, | Statement / continuation | Contributes BLOCKED_NONFINITE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | BLOCKED_LIMIT, | Statement / continuation | Contributes BLOCKED_LIMIT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | BLOCKED_DURATION | Statement / continuation | Contributes BLOCKED_DURATION to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | const char* locomotionSupervisorStatusToString( | Call, signature or argument list | Uses locomotionSupervisorStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | locomotionSupervisorStatusToString |
| 26 | LocomotionSupervisorStatus status); | Statement / continuation | Contributes LocomotionSupervisorStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | struct LocomotionCommand | Type, namespace or function declaration | Introduces struct LocomotionCommand. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | float vx_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float vx_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | float vy_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float vy_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | float vyaw_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with float vyaw_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | struct LocomotionSupervisorContext | Type, namespace or function declaration | Introduces struct LocomotionSupervisorContext. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | bool operator_deadman = false; | Assignment / declaration | Sets or initializes state with bool operator_deadman = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | bool service_available = false; | Assignment / declaration | Sets or initializes state with bool service_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | bool state_fresh = false; | Assignment / declaration | Sets or initializes state with bool state_fresh = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | bool mode_query_valid = false; | Assignment / declaration | Sets or initializes state with bool mode_query_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | int current_mode = -1; | Assignment / declaration | Sets or initializes state with int current_mode = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | struct LocomotionSupervisorLimits | Type, namespace or function declaration | Introduces struct LocomotionSupervisorLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * Application development-test limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * NOT Booster T2 hardware limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | float max_abs_vx_mps = 1.50F; | Assignment / declaration | Sets or initializes state with float max_abs_vx_mps = 1.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | float max_abs_vy_mps = 0.50F; | Assignment / declaration | Sets or initializes state with float max_abs_vy_mps = 0.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | float max_abs_vyaw_rad_s = 1.00F; | Assignment / declaration | Sets or initializes state with float max_abs_vyaw_rad_s = 1.00F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | uint32_t max_duration_ms = 3000; | Assignment / declaration | Sets or initializes state with uint32_t max_duration_ms = 3000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | struct LocomotionSupervisorDecision | Type, namespace or function declaration | Introduces struct LocomotionSupervisorDecision. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | LocomotionSupervisorStatus status = | Statement / continuation | Contributes LocomotionSupervisorStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | LocomotionSupervisorStatus::UNKNOWN; | Statement / continuation | Contributes LocomotionSupervisorStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | bool authorized = false; | Assignment / declaration | Sets or initializes state with bool authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 | bool limits_ok = false; | Assignment / declaration | Sets or initializes state with bool limits_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | bool duration_ok = false; | Assignment / declaration | Sets or initializes state with bool duration_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | LocomotionCommand command; | Statement / continuation | Contributes LocomotionCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | class LocomotionSupervisor | Type, namespace or function declaration | Introduces class LocomotionSupervisor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 84 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | explicit LocomotionSupervisor( | Call, signature or argument list | Uses LocomotionSupervisor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionSupervisor |
| 87 | const LocomotionSupervisorLimits& limits = | Statement / continuation | Contributes const LocomotionSupervisorLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | LocomotionSupervisorLimits{}); | Statement / continuation | Contributes LocomotionSupervisorLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | LocomotionSupervisorDecision evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 91 | const LocomotionCommand& command, | Statement / continuation | Contributes const LocomotionCommand& command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | const LocomotionSupervisorContext& context) const; | Statement / continuation | Contributes const LocomotionSupervisorContext& context) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | LocomotionSupervisorLimits limits_; | Statement / continuation | Contributes LocomotionSupervisorLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ad8f6c953134be"></a>

#### 10.860 Booster_T2/include/booster_t2/locomotion_supervisor_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role locomotion supervisor formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/locomotion_supervisor.hpp](#f-9f4b437345e5ab).
- Referenced by [Booster_T2/src/core/locomotion_supervisor_formatter.cpp](part_079.md#f-a3e66db550ab5e), [Booster_T2/tests/test_locomotion_supervisor.cpp](part_083.md#f-7ba9b76bc47d77), [Booster_T2/tools/booster_locomotion_supervisor.cpp](part_085.md#f-82ad88d3917593), [Booster_T2/tools/booster_real_supervised_motion_probe.cpp](part_088.md#f-71f2ceee24bb5f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/locomotion_supervisor.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class LocomotionSupervisorFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const LocomotionSupervisorDecision& decision) const;
   14  
   15      std::string toJson(
   16          const LocomotionSupervisorDecision& decision) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/locomotion_supervisor.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class LocomotionSupervisorFormatter | Type, namespace or function declaration | Introduces class LocomotionSupervisorFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const LocomotionSupervisorDecision& decision) const; | Statement / continuation | Contributes const LocomotionSupervisorDecision& decision) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const LocomotionSupervisorDecision& decision) const; | Statement / continuation | Contributes const LocomotionSupervisorDecision& decision) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6a406520104657"></a>

#### 10.861 Booster_T2/include/booster_t2/locomotion_watchdog.hpp

- Package and format — · cpp · mode depends on caller. 34 lines.
- Role locomotion watchdog — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/src/core/locomotion_watchdog.cpp](part_079.md#f-9999b586cd1b3d), [Booster_T2/tests/test_locomotion_supervisor.cpp](part_083.md#f-7ba9b76bc47d77).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  
    5  namespace booster_t2 {
    6  
    7  struct LocomotionWatchdogState
    8  {
    9      bool command_active = false;
   10  
   11      uint64_t command_start_ms = 0;
   12  
   13      uint32_t timeout_ms = 0;
   14  };
   15  
   16  class LocomotionWatchdog
   17  {
   18  public:
   19      void arm(
   20          uint64_t now_ms,
   21          uint32_t timeout_ms);
   22  
   23      void clear();
   24  
   25      bool expired(
   26          uint64_t now_ms) const;
   27  
   28      const LocomotionWatchdogState& state() const;
   29  
   30  private:
   31      LocomotionWatchdogState state_;
   32  };
   33  
   34  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct LocomotionWatchdogState | Type, namespace or function declaration | Introduces struct LocomotionWatchdogState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool command_active = false; | Assignment / declaration | Sets or initializes state with bool command_active = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | uint64_t command_start_ms = 0; | Assignment / declaration | Sets or initializes state with uint64_t command_start_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | uint32_t timeout_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t timeout_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class LocomotionWatchdog | Type, namespace or function declaration | Introduces class LocomotionWatchdog. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | void arm( | Call, signature or argument list | Uses arm in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | arm |
| 20 | uint64_t now_ms, | Statement / continuation | Contributes uint64_t now_ms, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | uint32_t timeout_ms); | Statement / continuation | Contributes uint32_t timeout_ms); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | bool expired( | Call, signature or argument list | Uses expired in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expired |
| 26 | uint64_t now_ms) const; | Statement / continuation | Contributes uint64_t now_ms) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | const LocomotionWatchdogState& state() const; | Call, signature or argument list | Uses state in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | LocomotionWatchdogState state_; | Statement / continuation | Contributes LocomotionWatchdogState state_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-373314b53ea5f2"></a>

#### 10.862 Booster_T2/include/booster_t2/low_level_state.hpp

- Package and format — · cpp · mode depends on caller. 94 lines.
- Role low level state — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/low_level_state_formatter.hpp](#f-889f2734c8d7c1), [Booster_T2/include/booster_t2/low_level_state_monitor.hpp](#f-26b607650c378e), [Booster_T2/include/booster_t2/low_level_state_service.hpp](#f-d47ce09ac3be64), [Booster_T2/include/booster_t2/low_level_state_source.hpp](#f-553e8cf8ba4dfc), [Booster_T2/include/booster_t2/low_level_state_store.hpp](#f-cee4ca01a17a41), [Booster_T2/src/core/low_level_state.cpp](part_079.md#f-00e9a97bdb0d8e).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <array>
    4  #include <cstdint>
    5  #include <string>
    6  #include <vector>
    7  
    8  namespace booster_t2 {
    9  
   10  enum class LowLevelStateHealth
   11  {
   12      UNKNOWN = 0,
   13      OK,
   14      STALE,
   15      DISCONNECTED,
   16      ERROR
   17  };
   18  
   19  const char* lowLevelStateHealthToString(
   20      LowLevelStateHealth health);
   21  
   22  struct LowLevelImuSample
   23  {
   24      std::array<double, 3> rpy{
   25          0.0, 0.0, 0.0};
   26  
   27      std::array<double, 3> gyro{
   28          0.0, 0.0, 0.0};
   29  
   30      std::array<double, 3> acc{
   31          0.0, 0.0, 0.0};
   32  
   33      bool valid = false;
   34  };
   35  
   36  struct LowLevelMotorSample
   37  {
   38      /*
   39       * Only fields verified in the installed SDK example
   40       * are represented here.
   41       */
   42  
   43      double dq = 0.0;
   44  
   45      double ddq = 0.0;
   46  
   47      double tau_est = 0.0;
   48  
   49      bool valid = false;
   50  };
   51  
   52  struct LowLevelStateSnapshot
   53  {
   54      LowLevelImuSample imu;
   55  
   56      std::vector<LowLevelMotorSample>
   57          serial_motors;
   58  
   59      std::vector<LowLevelMotorSample>
   60          parallel_motors;
   61  
   62      bool valid = false;
   63  
   64      bool connected = false;
   65  
   66      uint64_t timestamp_ns = 0;
   67  
   68      uint64_t sequence = 0;
   69  
   70      std::string source;
   71  
   72      std::string message;
   73  };
   74  
   75  struct LowLevelStateStatus
   76  {
   77      LowLevelStateHealth health =
   78          LowLevelStateHealth::UNKNOWN;
   79  
   80      uint64_t now_ns = 0;
   81  
   82      uint64_t state_timestamp_ns = 0;
   83  
   84      uint64_t age_ns = 0;
   85  
   86      uint64_t stale_threshold_ns =
   87          1000000000ULL;
   88  
   89      bool connected = false;
   90  
   91      bool valid = false;
   92  };
   93  
   94  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;array&gt; | Preprocessor directive | Applies #include &lt;array&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | enum class LowLevelStateHealth | Type, namespace or function declaration | Introduces enum class LowLevelStateHealth. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | OK, | Statement / continuation | Contributes OK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | STALE, | Statement / continuation | Contributes STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | DISCONNECTED, | Statement / continuation | Contributes DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ERROR | Statement / continuation | Contributes ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const char* lowLevelStateHealthToString( | Call, signature or argument list | Uses lowLevelStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lowLevelStateHealthToString |
| 20 | LowLevelStateHealth health); | Statement / continuation | Contributes LowLevelStateHealth health); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | struct LowLevelImuSample | Type, namespace or function declaration | Introduces struct LowLevelImuSample. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | std::array&lt;double, 3&gt; rpy{ | Statement / continuation | Contributes std::array&lt;double, 3&gt; rpy{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | 0.0, 0.0, 0.0}; | Statement / continuation | Contributes 0.0, 0.0, 0.0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | std::array&lt;double, 3&gt; gyro{ | Statement / continuation | Contributes std::array&lt;double, 3&gt; gyro{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | 0.0, 0.0, 0.0}; | Statement / continuation | Contributes 0.0, 0.0, 0.0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | std::array&lt;double, 3&gt; acc{ | Statement / continuation | Contributes std::array&lt;double, 3&gt; acc{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | 0.0, 0.0, 0.0}; | Statement / continuation | Contributes 0.0, 0.0, 0.0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | struct LowLevelMotorSample | Type, namespace or function declaration | Introduces struct LowLevelMotorSample. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | * Only fields verified in the installed SDK example | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | * are represented here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | double dq = 0.0; | Assignment / declaration | Sets or initializes state with double dq = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | double ddq = 0.0; | Assignment / declaration | Sets or initializes state with double ddq = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | double tau_est = 0.0; | Assignment / declaration | Sets or initializes state with double tau_est = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | struct LowLevelStateSnapshot | Type, namespace or function declaration | Introduces struct LowLevelStateSnapshot. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | LowLevelImuSample imu; | Statement / continuation | Contributes LowLevelImuSample imu; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | std::vector&lt;LowLevelMotorSample&gt; | Statement / continuation | Contributes std::vector&lt;LowLevelMotorSample&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | serial_motors; | Statement / continuation | Contributes serial_motors; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | std::vector&lt;LowLevelMotorSample&gt; | Statement / continuation | Contributes std::vector&lt;LowLevelMotorSample&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | parallel_motors; | Statement / continuation | Contributes parallel_motors; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | struct LowLevelStateStatus | Type, namespace or function declaration | Introduces struct LowLevelStateStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | LowLevelStateHealth health = | Statement / continuation | Contributes LowLevelStateHealth health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | LowLevelStateHealth::UNKNOWN; | Statement / continuation | Contributes LowLevelStateHealth::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | uint64_t now_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t now_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | uint64_t state_timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t state_timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | uint64_t age_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t age_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | uint64_t stale_threshold_ns = | Statement / continuation | Contributes uint64_t stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-889f2734c8d7c1"></a>

#### 10.863 Booster_T2/include/booster_t2/low_level_state_formatter.hpp

- Package and format — · cpp · mode depends on caller. 21 lines.
- Role low level state formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/low_level_state.hpp](#f-373314b53ea5f2).
- Referenced by [Booster_T2/src/core/low_level_state_formatter.cpp](part_080.md#f-d1c1ae4a005167), [Booster_T2/tests/test_low_level_state.cpp](part_083.md#f-11e999581bc827), [Booster_T2/tools/booster_low_state.cpp](part_085.md#f-5300ac612b8b3b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/low_level_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class LowLevelStateFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const LowLevelStateSnapshot& state,
   14          const LowLevelStateStatus& status) const;
   15  
   16      std::string toJson(
   17          const LowLevelStateSnapshot& state,
   18          const LowLevelStateStatus& status) const;
   19  };
   20  
   21  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/low_level_state.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class LowLevelStateFormatter | Type, namespace or function declaration | Introduces class LowLevelStateFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const LowLevelStateSnapshot& state, | Statement / continuation | Contributes const LowLevelStateSnapshot& state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | const LowLevelStateStatus& status) const; | Statement / continuation | Contributes const LowLevelStateStatus& status) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 17 | const LowLevelStateSnapshot& state, | Statement / continuation | Contributes const LowLevelStateSnapshot& state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | const LowLevelStateStatus& status) const; | Statement / continuation | Contributes const LowLevelStateStatus& status) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-26b607650c378e"></a>

#### 10.864 Booster_T2/include/booster_t2/low_level_state_monitor.hpp

- Package and format — · cpp · mode depends on caller. 24 lines.
- Role low level state monitor — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/low_level_state.hpp](#f-373314b53ea5f2).
- Referenced by [Booster_T2/src/core/low_level_state_monitor.cpp](part_080.md#f-c2ff7f72a21770), [Booster_T2/tests/test_low_level_state.cpp](part_083.md#f-11e999581bc827), [Booster_T2/tools/booster_low_state.cpp](part_085.md#f-5300ac612b8b3b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  
    5  #include "booster_t2/low_level_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class LowLevelStateMonitor
   10  {
   11  public:
   12      explicit LowLevelStateMonitor(
   13          uint64_t stale_threshold_ns =
   14              1000000000ULL);
   15  
   16      LowLevelStateStatus evaluate(
   17          const LowLevelStateSnapshot& state,
   18          uint64_t now_ns) const;
   19  
   20  private:
   21      uint64_t stale_threshold_ns_;
   22  };
   23  
   24  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/low_level_state.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class LowLevelStateMonitor | Type, namespace or function declaration | Introduces class LowLevelStateMonitor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | explicit LowLevelStateMonitor( | Call, signature or argument list | Uses LowLevelStateMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LowLevelStateMonitor |
| 13 | uint64_t stale_threshold_ns = | Statement / continuation | Contributes uint64_t stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | LowLevelStateStatus evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 17 | const LowLevelStateSnapshot& state, | Statement / continuation | Contributes const LowLevelStateSnapshot& state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | uint64_t now_ns) const; | Statement / continuation | Contributes uint64_t now_ns) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | uint64_t stale_threshold_ns_; | Statement / continuation | Contributes uint64_t stale_threshold_ns_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d47ce09ac3be64"></a>

#### 10.865 Booster_T2/include/booster_t2/low_level_state_service.hpp

- Package and format — · cpp · mode depends on caller. 23 lines.
- Role low level state service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/low_level_state.hpp](#f-373314b53ea5f2), [Booster_T2/include/booster_t2/low_level_state_source.hpp](#f-553e8cf8ba4dfc), [Booster_T2/include/booster_t2/profile.hpp](part_076.md#f-b47343b10b66b1).
- Referenced by [Booster_T2/src/core/low_level_state_service.cpp](part_080.md#f-6d122cf407edc3), [Booster_T2/tests/test_low_level_state.cpp](part_083.md#f-11e999581bc827), [Booster_T2/tools/booster_low_state.cpp](part_085.md#f-5300ac612b8b3b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <memory>
    4  
    5  #include "booster_t2/low_level_state.hpp"
    6  #include "booster_t2/low_level_state_source.hpp"
    7  #include "booster_t2/profile.hpp"
    8  
    9  namespace booster_t2 {
   10  
   11  class LowLevelStateService
   12  {
   13  public:
   14      LowLevelStateSnapshot read(
   15          StartupProfile profile) const;
   16  
   17  private:
   18      std::unique_ptr<LowLevelStateSource>
   19      createSource(
   20          StartupProfile profile) const;
   21  };
   22  
   23  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/low_level_state.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/low_level_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | class LowLevelStateService | Type, namespace or function declaration | Introduces class LowLevelStateService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | LowLevelStateSnapshot read( | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 15 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | std::unique_ptr&lt;LowLevelStateSource&gt; | Statement / continuation | Contributes std::unique_ptr&lt;LowLevelStateSource&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | createSource( | Call, signature or argument list | Uses createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createSource |
| 20 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-553e8cf8ba4dfc"></a>

#### 10.866 Booster_T2/include/booster_t2/low_level_state_source.hpp

- Package and format — · cpp · mode depends on caller. 17 lines.
- Role low level state source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/low_level_state.hpp](#f-373314b53ea5f2).
- Referenced by [Booster_T2/include/booster_t2/low_level_state_service.hpp](#f-d47ce09ac3be64), [Booster_T2/include/booster_t2/mock_low_level_state_source.hpp](#f-a603a55558b738).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/low_level_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class LowLevelStateSource
    8  {
    9  public:
   10      virtual ~LowLevelStateSource() = default;
   11  
   12      virtual LowLevelStateSnapshot read() = 0;
   13  
   14      virtual const char* backendName() const = 0;
   15  };
   16  
   17  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/low_level_state.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class LowLevelStateSource | Type, namespace or function declaration | Introduces class LowLevelStateSource. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~LowLevelStateSource() = default; | Assignment / declaration | Sets or initializes state with virtual ~LowLevelStateSource() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual LowLevelStateSnapshot read() = 0; | Assignment / declaration | Sets or initializes state with virtual LowLevelStateSnapshot read() = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | virtual const char* backendName() const = 0; | Assignment / declaration | Sets or initializes state with virtual const char* backendName() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cee4ca01a17a41"></a>

#### 10.867 Booster_T2/include/booster_t2/low_level_state_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role low level state store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/low_level_state.hpp](#f-373314b53ea5f2).
- Referenced by [Booster_T2/src/core/low_level_state_store.cpp](part_080.md#f-5c1a8db219f518), [Booster_T2/tests/test_low_level_state.cpp](part_083.md#f-11e999581bc827).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/low_level_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class LowLevelStateStore
   10  {
   11  public:
   12      void update(
   13          const LowLevelStateSnapshot& state);
   14  
   15      LowLevelStateSnapshot snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      LowLevelStateSnapshot state_;
   23  };
   24  
   25  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/low_level_state.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class LowLevelStateStore | Type, namespace or function declaration | Introduces class LowLevelStateStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const LowLevelStateSnapshot& state); | Statement / continuation | Contributes const LowLevelStateSnapshot& state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | LowLevelStateSnapshot snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | LowLevelStateSnapshot state_; | Statement / continuation | Contributes LowLevelStateSnapshot state_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5a974703225b92"></a>

#### 10.868 Booster_T2/include/booster_t2/mock_action_sequence_backend.hpp

- Package and format — · cpp · mode depends on caller. 31 lines.
- Role mock action sequence backend — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_sequence_backend.hpp](part_074.md#f-b5b493a471a97c).
- Referenced by [Booster_T2/src/core/mock_action_sequence_backend.cpp](part_080.md#f-c6a64586d24016), [Booster_T2/tests/test_action_sequence.cpp](part_082.md#f-01de8db94422e0), [Booster_T2/tools/booster_action_sequence.cpp](part_085.md#f-98ede6c17422d9).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstddef>
    4  
    5  #include "booster_t2/action_sequence_backend.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class MockActionSequenceBackend :
   10      public ActionSequenceBackend
   11  {
   12  public:
   13      void setFailureStep(
   14          int index);
   15  
   16      void setTimeoutStep(
   17          int index);
   18  
   19      std::size_t callCount() const;
   20  
   21      ActionExecutionResult execute(
   22          const ActionSequenceStep& step) override;
   23  
   24  private:
   25      int failure_step_ = -1;
   26      int timeout_step_ = -1;
   27  
   28      std::size_t call_count_ = 0;
   29  };
   30  
   31  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstddef&gt; | Preprocessor directive | Applies #include &lt;cstddef&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/action_sequence_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class MockActionSequenceBackend : | Type, namespace or function declaration | Introduces class MockActionSequenceBackend :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | public ActionSequenceBackend | Statement / continuation | Contributes public ActionSequenceBackend to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | void setFailureStep( | Call, signature or argument list | Uses setFailureStep in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setFailureStep |
| 14 | int index); | Statement / continuation | Contributes int index); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | void setTimeoutStep( | Call, signature or argument list | Uses setTimeoutStep in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setTimeoutStep |
| 17 | int index); | Statement / continuation | Contributes int index); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | std::size_t callCount() const; | Call, signature or argument list | Uses callCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | callCount |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | ActionExecutionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 22 | const ActionSequenceStep& step) override; | Statement / continuation | Contributes const ActionSequenceStep& step) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | int failure_step_ = -1; | Assignment / declaration | Sets or initializes state with int failure_step_ = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | int timeout_step_ = -1; | Assignment / declaration | Sets or initializes state with int timeout_step_ = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | std::size_t call_count_ = 0; | Assignment / declaration | Sets or initializes state with std::size_t call_count_ = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-52e40df4752307"></a>

#### 10.869 Booster_T2/include/booster_t2/mock_arm_state_source.hpp

- Package and format — · cpp · mode depends on caller. 15 lines.
- Role mock arm state source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/arm_state_source.hpp](part_074.md#f-77c7c07e50887e).
- Referenced by [Booster_T2/src/core/mock_arm_state_source.cpp](part_080.md#f-ec333bb57c2e1f), [Booster_T2/tests/test_arm_state.cpp](part_082.md#f-8f027ab20e323c), [Booster_T2/tools/booster_arm_state.cpp](part_085.md#f-83e2272701c0a8).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/arm_state_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockArmStateSource :
    8      public ArmStateSource
    9  {
   10  public:
   11      bool read(
   12          ArmState& state) override;
   13  };
   14  
   15  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/arm_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockArmStateSource : | Type, namespace or function declaration | Introduces class MockArmStateSource :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public ArmStateSource | Statement / continuation | Contributes public ArmStateSource to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | bool read( | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 12 | ArmState& state) override; | Statement / continuation | Contributes ArmState& state) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-fca04a407e59f9"></a>

#### 10.870 Booster_T2/include/booster_t2/mock_builtin_action_controller.hpp

- Package and format — · cpp · mode depends on caller. 15 lines.
- Role mock builtin action controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/builtin_action_controller.hpp](#f-088d2cd83525d9).
- Referenced by [Booster_T2/src/core/mock_builtin_action_controller.cpp](part_080.md#f-7084fef3269e4a), [Booster_T2/tests/test_builtin_action.cpp](part_082.md#f-b9cfb4de96fa28), [Booster_T2/tools/booster_builtin_action.cpp](part_085.md#f-2071fabbbebfca).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/builtin_action_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockBuiltinActionController :
    8      public BuiltinActionController
    9  {
   10  public:
   11      BuiltinActionResult execute(
   12          const BuiltinActionRequest& request) override;
   13  };
   14  
   15  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/builtin_action_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockBuiltinActionController : | Type, namespace or function declaration | Introduces class MockBuiltinActionController :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public BuiltinActionController | Statement / continuation | Contributes public BuiltinActionController to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | BuiltinActionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 12 | const BuiltinActionRequest& request) override; | Statement / continuation | Contributes const BuiltinActionRequest& request) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-91e8d58bde12ab"></a>

#### 10.871 Booster_T2/include/booster_t2/mock_dexterous_hand_controller.hpp

- Package and format — · cpp · mode depends on caller. 15 lines.
- Role mock dexterous hand controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/dexterous_hand_controller.hpp](#f-49bfabaa65d36f).
- Referenced by [Booster_T2/src/core/mock_dexterous_hand_controller.cpp](part_080.md#f-ec853fd10ee1b1), [Booster_T2/tests/test_dexterous_hand.cpp](part_082.md#f-bbb284064b9f44), [Booster_T2/tools/booster_dexterous_hand.cpp](part_085.md#f-1f068066658173).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/dexterous_hand_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockDexterousHandController :
    8      public DexterousHandController
    9  {
   10  public:
   11      DexterousResult execute(
   12          const DexterousRequest& request) override;
   13  };
   14  
   15  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/dexterous_hand_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockDexterousHandController : | Type, namespace or function declaration | Introduces class MockDexterousHandController :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public DexterousHandController | Statement / continuation | Contributes public DexterousHandController to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | DexterousResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 12 | const DexterousRequest& request) override; | Statement / continuation | Contributes const DexterousRequest& request) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a25b2b593a8a94"></a>

#### 10.872 Booster_T2/include/booster_t2/mock_discovery.hpp

- Package and format — · cpp · mode depends on caller. 17 lines.
- Role mock discovery — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/discovery.hpp](#f-a3c97b8f504bfd).
- Referenced by [Booster_T2/src/core/discovery_service.cpp](part_078.md#f-0c5d36c1e9a90b), [Booster_T2/src/core/mock_discovery.cpp](part_080.md#f-1b7f36109c8d86).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/discovery.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockDiscovery :
    8      public DiscoveryInterface
    9  {
   10  public:
   11      DiscoveryResult discover(
   12          const DiscoveryOptions& options) override;
   13  
   14      const char* backendName() const override;
   15  };
   16  
   17  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockDiscovery : | Type, namespace or function declaration | Introduces class MockDiscovery :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public DiscoveryInterface | Statement / continuation | Contributes public DiscoveryInterface to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | DiscoveryResult discover( | Call, signature or argument list | Uses discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discover |
| 12 | const DiscoveryOptions& options) override; | Statement / continuation | Contributes const DiscoveryOptions& options) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | const char* backendName() const override; | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 15 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5041279cf4097c"></a>

#### 10.873 Booster_T2/include/booster_t2/mock_gripper_controller.hpp

- Package and format — · cpp · mode depends on caller. 15 lines.
- Role mock gripper controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/gripper_controller.hpp](#f-ca838154b7386e).
- Referenced by [Booster_T2/src/core/mock_gripper_controller.cpp](part_080.md#f-c7c4d9b683680c), [Booster_T2/tests/test_gripper_control.cpp](part_083.md#f-b744f83560e4db), [Booster_T2/tools/booster_gripper.cpp](part_085.md#f-06bc28b634f08b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/gripper_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockGripperController :
    8      public GripperController
    9  {
   10  public:
   11      GripperResult execute(
   12          const GripperRequest& request) override;
   13  };
   14  
   15  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gripper_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockGripperController : | Type, namespace or function declaration | Introduces class MockGripperController :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public GripperController | Statement / continuation | Contributes public GripperController to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | GripperResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 12 | const GripperRequest& request) override; | Statement / continuation | Contributes const GripperRequest& request) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2eb002f196484c"></a>

#### 10.874 Booster_T2/include/booster_t2/mock_head_controller.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role mock head controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/head_control.hpp](#f-975c3f9c491996).
- Referenced by [Booster_T2/src/core/head_control_service.cpp](part_079.md#f-b811db52eccda2), [Booster_T2/src/core/mock_head_controller.cpp](part_080.md#f-df0ed54d0a0d0f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/head_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockHeadController
    8  {
    9  public:
   10      HeadCommandResult execute(
   11          const HeadCommandRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/head_control.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockHeadController | Type, namespace or function declaration | Introduces class MockHeadController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | HeadCommandResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 11 | const HeadCommandRequest& request) const; | Statement / continuation | Contributes const HeadCommandRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-727c4b26d2b99e"></a>

#### 10.875 Booster_T2/include/booster_t2/mock_imu_source.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role mock imu source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/imu_source.hpp](#f-891821e82a263d).
- Referenced by [Booster_T2/src/core/imu_service.cpp](part_079.md#f-2ec5af5b566e28), [Booster_T2/src/core/mock_imu_source.cpp](part_080.md#f-016d497959839b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/imu_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockImuSource :
    8      public ImuSource
    9  {
   10  public:
   11      ImuSample read() override;
   12  
   13      const char* backendName() const override;
   14  };
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/imu_source.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockImuSource : | Type, namespace or function declaration | Introduces class MockImuSource :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public ImuSource | Statement / continuation | Contributes public ImuSource to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ImuSample read() override; | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const char* backendName() const override; | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ce32e6818ccace"></a>

#### 10.876 Booster_T2/include/booster_t2/mock_lateral_motion_controller.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role mock lateral motion controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/lateral_motion.hpp](#f-ce4c88dd90eb1e).
- Referenced by [Booster_T2/src/core/lateral_motion_service.cpp](part_079.md#f-4d22b64d13a67c), [Booster_T2/src/core/mock_lateral_motion_controller.cpp](part_080.md#f-5286db521dd20c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/lateral_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockLateralMotionController
    8  {
    9  public:
   10      LateralMotionResult execute(
   11          const LateralMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/lateral_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockLateralMotionController | Type, namespace or function declaration | Introduces class MockLateralMotionController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | LateralMotionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 11 | const LateralMotionRequest& request) const; | Statement / continuation | Contributes const LateralMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-59fddc90554423"></a>

#### 10.877 Booster_T2/include/booster_t2/mock_linear_motion_controller.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role mock linear motion controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/linear_motion.hpp](#f-a3d4104c7451eb).
- Referenced by [Booster_T2/src/core/linear_motion_service.cpp](part_079.md#f-f679f2c40f9e17), [Booster_T2/src/core/mock_linear_motion_controller.cpp](part_080.md#f-80d134829f7abe).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/linear_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockLinearMotionController
    8  {
    9  public:
   10      LinearMotionResult execute(
   11          const LinearMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/linear_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockLinearMotionController | Type, namespace or function declaration | Introduces class MockLinearMotionController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | LinearMotionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 11 | const LinearMotionRequest& request) const; | Statement / continuation | Contributes const LinearMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a603a55558b738"></a>

#### 10.878 Booster_T2/include/booster_t2/mock_low_level_state_source.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role mock low level state source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/low_level_state_source.hpp](#f-553e8cf8ba4dfc).
- Referenced by [Booster_T2/src/core/low_level_state_service.cpp](part_080.md#f-6d122cf407edc3), [Booster_T2/src/core/mock_low_level_state_source.cpp](part_080.md#f-a11ab5a1732179).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/low_level_state_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockLowLevelStateSource :
    8      public LowLevelStateSource
    9  {
   10  public:
   11      LowLevelStateSnapshot read() override;
   12  
   13      const char* backendName() const override;
   14  };
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/low_level_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockLowLevelStateSource : | Type, namespace or function declaration | Introduces class MockLowLevelStateSource :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public LowLevelStateSource | Statement / continuation | Contributes public LowLevelStateSource to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | LowLevelStateSnapshot read() override; | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const char* backendName() const override; | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

