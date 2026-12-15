# Source atlas · Part 76

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_075.md) · [Next part](part_077.md)

<a id="f-68a1e048b333d1"></a>

#### 10.879 Booster_T2/include/booster_t2/mock_mode_status_provider.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role mock mode status provider — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/mode_status_provider.hpp](#f-f68860f0ea329b).
- Referenced by [Booster_T2/src/core/mock_mode_status_provider.cpp](part_080.md#f-a576fc88215c9f), [Booster_T2/src/core/mode_status_service.cpp](part_080.md#f-2519998ce525d5).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/mode_status_provider.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockModeStatusProvider :
    8      public ModeStatusProvider
    9  {
   10  public:
   11      RobotModeStatus query() override;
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
| 3 | #include "booster_t2/mode_status_provider.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_provider.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockModeStatusProvider : | Type, namespace or function declaration | Introduces class MockModeStatusProvider :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public ModeStatusProvider | Statement / continuation | Contributes public ModeStatusProvider to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | RobotModeStatus query() override; | Call, signature or argument list | Uses query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | query |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const char* backendName() const override; | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-fd08337e33358b"></a>

#### 10.880 Booster_T2/include/booster_t2/mock_odometry_source.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role mock odometry source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/odometry_source.hpp](#f-ff8d0526c65e9c).
- Referenced by [Booster_T2/src/core/mock_odometry_source.cpp](part_080.md#f-c9100b6cf8d968), [Booster_T2/src/core/odometry_service.cpp](part_080.md#f-df294c0adff1c9).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/odometry_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockOdometrySource :
    8      public OdometrySource
    9  {
   10  public:
   11      OdometrySample read() override;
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
| 3 | #include "booster_t2/odometry_source.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockOdometrySource : | Type, namespace or function declaration | Introduces class MockOdometrySource :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public OdometrySource | Statement / continuation | Contributes public OdometrySource to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | OdometrySample read() override; | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const char* backendName() const override; | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b59e37944893d5"></a>

#### 10.881 Booster_T2/include/booster_t2/mock_omni_motion_controller.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role mock omni motion controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/omni_motion.hpp](#f-536a243b374f39).
- Referenced by [Booster_T2/src/core/mock_omni_motion_controller.cpp](part_080.md#f-341448b4c17ae3), [Booster_T2/src/core/omni_motion_service.cpp](part_080.md#f-943fbf921f224b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/omni_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockOmniMotionController
    8  {
    9  public:
   10      OmniMotionResult execute(
   11          const OmniMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/omni_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockOmniMotionController | Type, namespace or function declaration | Introduces class MockOmniMotionController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | OmniMotionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 11 | const OmniMotionRequest& request) const; | Statement / continuation | Contributes const OmniMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a7d7472c1731f4"></a>

#### 10.882 Booster_T2/include/booster_t2/mock_posture_controller.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role mock posture controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/posture_control.hpp](#f-839485d12e06cc).
- Referenced by [Booster_T2/src/core/mock_posture_controller.cpp](part_080.md#f-1ae75348318b4a), [Booster_T2/src/core/posture_service.cpp](part_080.md#f-639b98c75e320f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/posture_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockPostureController
    8  {
    9  public:
   10      PostureCommandResult execute(
   11          const PostureCommandRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/posture_control.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockPostureController | Type, namespace or function declaration | Introduces class MockPostureController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | PostureCommandResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 11 | const PostureCommandRequest& request) const; | Statement / continuation | Contributes const PostureCommandRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-96938009bcc5c0"></a>

#### 10.883 Booster_T2/include/booster_t2/mock_remote_controller_source.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role mock remote controller source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/remote_controller_source.hpp](#f-beddb6939b28a8).
- Referenced by [Booster_T2/src/core/mock_remote_controller_source.cpp](part_080.md#f-1d04d0421b46db), [Booster_T2/src/core/remote_controller_service.cpp](part_081.md#f-ff3b8d00cd8489).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/remote_controller_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockRemoteControllerSource :
    8      public RemoteControllerSource
    9  {
   10  public:
   11      RemoteControllerSample read() override;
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
| 3 | #include "booster_t2/remote_controller_source.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockRemoteControllerSource : | Type, namespace or function declaration | Introduces class MockRemoteControllerSource :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | public RemoteControllerSource | Statement / continuation | Contributes public RemoteControllerSource to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | RemoteControllerSample read() override; | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const char* backendName() const override; | Call, signature or argument list | Uses backendName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backendName |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4cd4ad8c36087e"></a>

#### 10.884 Booster_T2/include/booster_t2/mock_robot.hpp

- Package and format — · cpp · mode depends on caller. 35 lines.
- Role mock robot — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/command_interface.hpp](part_075.md#f-f01c51cf8e01af), [Booster_T2/include/booster_t2/robot_interface.hpp](#f-757a27c6213193).
- Referenced by [Booster_T2/src/core/application.cpp](part_077.md#f-dbf8449a6ae943), [Booster_T2/src/core/mock_robot.cpp](part_080.md#f-b081f70531b0f3), [Booster_T2/tests/test_mock_robot.cpp](part_083.md#f-321fdf4d4091f2).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/robot_interface.hpp"
    4  #include "booster_t2/command_interface.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  class MockRobot :
    9      public RobotInterface,
   10      public CommandInterface
   11  {
   12  public:
   13      bool initialize(const RobotConfig& config) override;
   14  
   15      bool isConnected() const override;
   16  
   17      RobotState getState() const override;
   18  
   19      void shutdown() override;
   20  
   21      bool commandsEnabled() const override;
   22  
   23      bool stop() override;
   24  
   25      bool move(
   26          double vx,
   27          double vy,
   28          double vyaw) override;
   29  
   30  private:
   31      RobotConfig config_;
   32      RobotState state_;
   33  };
   34  
   35  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/robot_interface.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_interface.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/command_interface.hpp" | Preprocessor directive | Applies #include "booster_t2/command_interface.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | class MockRobot : | Type, namespace or function declaration | Introduces class MockRobot :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | public RobotInterface, | Statement / continuation | Contributes public RobotInterface, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | public CommandInterface | Statement / continuation | Contributes public CommandInterface to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | bool initialize(const RobotConfig& config) override; | Call, signature or argument list | Uses initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | initialize |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | bool isConnected() const override; | Call, signature or argument list | Uses isConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isConnected |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | RobotState getState() const override; | Call, signature or argument list | Uses getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | getState |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | void shutdown() override; | Call, signature or argument list | Uses shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | shutdown |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | bool commandsEnabled() const override; | Call, signature or argument list | Uses commandsEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | commandsEnabled |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | bool stop() override; | Call, signature or argument list | Uses stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | bool move( | Call, signature or argument list | Uses move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move |
| 26 | double vx, | Statement / continuation | Contributes double vx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | double vy, | Statement / continuation | Contributes double vy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | double vyaw) override; | Statement / continuation | Contributes double vyaw) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | RobotConfig config_; | Statement / continuation | Contributes RobotConfig config_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | RobotState state_; | Statement / continuation | Contributes RobotState state_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-82c21391adc352"></a>

#### 10.885 Booster_T2/include/booster_t2/mock_state_source.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role mock state source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/state_store.hpp](#f-76d7ca1632c363).
- Referenced by [Booster_T2/src/core/mock_state_source.cpp](part_080.md#f-bec95dbeacb4ec), [Booster_T2/tests/test_diagnostics.cpp](part_082.md#f-f930264d5b0e58), [Booster_T2/tests/test_health_monitor.cpp](part_083.md#f-cfa60f0945fc72), [Booster_T2/tests/test_state_store.cpp](part_084.md#f-15002ff6fff87e), [Booster_T2/tools/booster_diagnostics.cpp](part_085.md#f-96a6f25f8bd78c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/state_store.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockStateSource
    8  {
    9  public:
   10      explicit MockStateSource(
   11          StateStore& store);
   12  
   13      void publishTestState();
   14  
   15  private:
   16      StateStore& store_;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockStateSource | Type, namespace or function declaration | Introduces class MockStateSource. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | explicit MockStateSource( | Call, signature or argument list | Uses MockStateSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockStateSource |
| 11 | StateStore& store); | Statement / continuation | Contributes StateStore& store); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | void publishTestState(); | Call, signature or argument list | Uses publishTestState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | publishTestState |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | StateStore& store_; | Statement / continuation | Contributes StateStore& store_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-73d7ed11f6fd4a"></a>

#### 10.886 Booster_T2/include/booster_t2/mock_trained_trajectory_backend.hpp

- Package and format — · cpp · mode depends on caller. 40 lines.
- Role mock trained trajectory backend — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/trained_trajectory_backend.hpp](#f-993d195b502723).
- Referenced by [Booster_T2/src/core/mock_trained_trajectory_backend.cpp](part_080.md#f-a353de67c8d6e1), [Booster_T2/tests/test_trained_trajectory.cpp](part_084.md#f-c8e61350ae109c), [Booster_T2/tools/booster_trained_trajectory.cpp](part_088.md#f-60992e28f9d529).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/trained_trajectory_backend.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class MockTrainedTrajectoryBackend :
   10      public TrainedTrajectoryBackend
   11  {
   12  public:
   13      int load(
   14          const TrainedTrajectoryArtifact& artifact,
   15          std::string& trajectory_id) override;
   16  
   17      int activate(
   18          const std::string& trajectory_id) override;
   19  
   20      int unload(
   21          const std::string& trajectory_id) override;
   22  
   23      TrainedRuntimeStatus getStatus() override;
   24  
   25      std::size_t loadCount() const;
   26      std::size_t activateCount() const;
   27      std::size_t unloadCount() const;
   28  
   29  private:
   30      bool loaded_ = false;
   31      bool running_ = false;
   32  
   33      std::string trajectory_id_;
   34  
   35      std::size_t load_count_ = 0;
   36      std::size_t activate_count_ = 0;
   37      std::size_t unload_count_ = 0;
   38  };
   39  
   40  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/trained_trajectory_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class MockTrainedTrajectoryBackend : | Type, namespace or function declaration | Introduces class MockTrainedTrajectoryBackend :. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | public TrainedTrajectoryBackend | Statement / continuation | Contributes public TrainedTrajectoryBackend to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | int load( | Call, signature or argument list | Uses load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | load |
| 14 | const TrainedTrajectoryArtifact& artifact, | Statement / continuation | Contributes const TrainedTrajectoryArtifact& artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | std::string& trajectory_id) override; | Statement / continuation | Contributes std::string& trajectory_id) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | int activate( | Call, signature or argument list | Uses activate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | activate |
| 18 | const std::string& trajectory_id) override; | Statement / continuation | Contributes const std::string& trajectory_id) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | int unload( | Call, signature or argument list | Uses unload in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | unload |
| 21 | const std::string& trajectory_id) override; | Statement / continuation | Contributes const std::string& trajectory_id) override; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | TrainedRuntimeStatus getStatus() override; | Call, signature or argument list | Uses getStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | getStatus |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | std::size_t loadCount() const; | Call, signature or argument list | Uses loadCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadCount |
| 26 | std::size_t activateCount() const; | Call, signature or argument list | Uses activateCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | activateCount |
| 27 | std::size_t unloadCount() const; | Call, signature or argument list | Uses unloadCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | unloadCount |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | bool loaded_ = false; | Assignment / declaration | Sets or initializes state with bool loaded_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | bool running_ = false; | Assignment / declaration | Sets or initializes state with bool running_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | std::string trajectory_id_; | Statement / continuation | Contributes std::string trajectory_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | std::size_t load_count_ = 0; | Assignment / declaration | Sets or initializes state with std::size_t load_count_ = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | std::size_t activate_count_ = 0; | Assignment / declaration | Sets or initializes state with std::size_t activate_count_ = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | std::size_t unload_count_ = 0; | Assignment / declaration | Sets or initializes state with std::size_t unload_count_ = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-064b641d3534a4"></a>

#### 10.887 Booster_T2/include/booster_t2/mock_turning_motion_controller.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role mock turning motion controller — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/turning_motion.hpp](#f-110e960b625a08).
- Referenced by [Booster_T2/src/core/mock_turning_motion_controller.cpp](part_080.md#f-2586eeab4ebdb2), [Booster_T2/src/core/turning_motion_service.cpp](part_082.md#f-9c7976cff60984).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/turning_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class MockTurningMotionController
    8  {
    9  public:
   10      TurningMotionResult execute(
   11          const TurningMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/turning_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class MockTurningMotionController | Type, namespace or function declaration | Introduces class MockTurningMotionController. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | TurningMotionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 11 | const TurningMotionRequest& request) const; | Statement / continuation | Contributes const TurningMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cf93045ef66ce7"></a>

#### 10.888 Booster_T2/include/booster_t2/mode_status_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role mode status formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/robot_mode_status.hpp](#f-ad176d787fd30d).
- Referenced by [Booster_T2/src/core/mode_status_formatter.cpp](part_080.md#f-c1bb02424f0b31), [Booster_T2/tests/test_mode_status.cpp](part_084.md#f-f34561bfe8d59a), [Booster_T2/tools/booster_mode_status.cpp](part_085.md#f-753d0f225799b0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/robot_mode_status.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ModeStatusFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const RobotModeStatus& status) const;
   14  
   15      std::string toJson(
   16          const RobotModeStatus& status) const;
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
| 5 | #include "booster_t2/robot_mode_status.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_mode_status.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ModeStatusFormatter | Type, namespace or function declaration | Introduces class ModeStatusFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const RobotModeStatus& status) const; | Statement / continuation | Contributes const RobotModeStatus& status) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const RobotModeStatus& status) const; | Statement / continuation | Contributes const RobotModeStatus& status) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f68860f0ea329b"></a>

#### 10.889 Booster_T2/include/booster_t2/mode_status_provider.hpp

- Package and format — · cpp · mode depends on caller. 17 lines.
- Role mode status provider — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/robot_mode_status.hpp](#f-ad176d787fd30d).
- Referenced by [Booster_T2/include/booster_t2/mock_mode_status_provider.hpp](#f-68a1e048b333d1), [Booster_T2/include/booster_t2/mode_status_service.hpp](#f-dfda2c627109fe).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/robot_mode_status.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class ModeStatusProvider
    8  {
    9  public:
   10      virtual ~ModeStatusProvider() = default;
   11  
   12      virtual RobotModeStatus query() = 0;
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
| 3 | #include "booster_t2/robot_mode_status.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_mode_status.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class ModeStatusProvider | Type, namespace or function declaration | Introduces class ModeStatusProvider. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~ModeStatusProvider() = default; | Assignment / declaration | Sets or initializes state with virtual ~ModeStatusProvider() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual RobotModeStatus query() = 0; | Assignment / declaration | Sets or initializes state with virtual RobotModeStatus query() = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | virtual const char* backendName() const = 0; | Assignment / declaration | Sets or initializes state with virtual const char* backendName() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-dfda2c627109fe"></a>

#### 10.890 Booster_T2/include/booster_t2/mode_status_service.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role mode status service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/mode_status_provider.hpp](#f-f68860f0ea329b), [Booster_T2/include/booster_t2/profile.hpp](#f-b47343b10b66b1).
- Referenced by [Booster_T2/src/core/mode_status_service.cpp](part_080.md#f-2519998ce525d5), [Booster_T2/tests/test_mode_status.cpp](part_084.md#f-f34561bfe8d59a), [Booster_T2/tools/booster_mode_status.cpp](part_085.md#f-753d0f225799b0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <memory>
    4  
    5  #include "booster_t2/mode_status_provider.hpp"
    6  #include "booster_t2/profile.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  class ModeStatusService
   11  {
   12  public:
   13      RobotModeStatus query(
   14          StartupProfile profile) const;
   15  
   16  private:
   17      std::unique_ptr<ModeStatusProvider>
   18      createProvider(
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
| 5 | #include "booster_t2/mode_status_provider.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_provider.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class ModeStatusService | Type, namespace or function declaration | Introduces class ModeStatusService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | RobotModeStatus query( | Call, signature or argument list | Uses query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | query |
| 14 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | std::unique_ptr&lt;ModeStatusProvider&gt; | Statement / continuation | Contributes std::unique_ptr&lt;ModeStatusProvider&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | createProvider( | Call, signature or argument list | Uses createProvider in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createProvider |
| 19 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d07188e28d3df2"></a>

#### 10.891 Booster_T2/include/booster_t2/mode_status_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role mode status store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/robot_mode_status.hpp](#f-ad176d787fd30d).
- Referenced by [Booster_T2/src/core/mode_status_store.cpp](part_080.md#f-cd3c8e3e8bbe1c), [Booster_T2/tests/test_mode_status.cpp](part_084.md#f-f34561bfe8d59a).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/robot_mode_status.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ModeStatusStore
   10  {
   11  public:
   12      void update(
   13          const RobotModeStatus& status);
   14  
   15      RobotModeStatus snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      RobotModeStatus status_;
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
| 5 | #include "booster_t2/robot_mode_status.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_mode_status.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ModeStatusStore | Type, namespace or function declaration | Introduces class ModeStatusStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const RobotModeStatus& status); | Statement / continuation | Contributes const RobotModeStatus& status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | RobotModeStatus snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | RobotModeStatus status_; | Statement / continuation | Contributes RobotModeStatus status_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ff569257e63c7c"></a>

#### 10.892 Booster_T2/include/booster_t2/odometry_continuity.hpp

- Package and format — · cpp · mode depends on caller. 38 lines.
- Role odometry continuity — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/odometry_state.hpp](#f-2faa1c4be32c28).
- Referenced by [Booster_T2/src/core/odometry_continuity.cpp](part_080.md#f-3a73d076385a22), [Booster_T2/tests/test_odometry.cpp](part_084.md#f-afbfa41fe9e90a).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/odometry_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct OdometryContinuityLimits
    8  {
    9      /*
   10       * Development-only jump limits.
   11       *
   12       * These should be tuned after measuring the real
   13       * odometry rate and expected robot motion.
   14       */
   15  
   16      double max_position_jump_m =
   17          5.0;
   18  
   19      double max_theta_jump =
   20          3.5;
   21  };
   22  
   23  class OdometryContinuityChecker
   24  {
   25  public:
   26      explicit OdometryContinuityChecker(
   27          const OdometryContinuityLimits& limits =
   28              OdometryContinuityLimits{});
   29  
   30      OdometryDelta compare(
   31          const OdometrySample& previous,
   32          const OdometrySample& current) const;
   33  
   34  private:
   35      OdometryContinuityLimits limits_;
   36  };
   37  
   38  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/odometry_state.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct OdometryContinuityLimits | Type, namespace or function declaration | Introduces struct OdometryContinuityLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * Development-only jump limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * These should be tuned after measuring the real | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * odometry rate and expected robot motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | double max_position_jump_m = | Statement / continuation | Contributes double max_position_jump_m = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | 5.0; | Statement / continuation | Contributes 5.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | double max_theta_jump = | Statement / continuation | Contributes double max_theta_jump = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | 3.5; | Statement / continuation | Contributes 3.5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | class OdometryContinuityChecker | Type, namespace or function declaration | Introduces class OdometryContinuityChecker. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | explicit OdometryContinuityChecker( | Call, signature or argument list | Uses OdometryContinuityChecker in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryContinuityChecker |
| 27 | const OdometryContinuityLimits& limits = | Statement / continuation | Contributes const OdometryContinuityLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | OdometryContinuityLimits{}); | Statement / continuation | Contributes OdometryContinuityLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | OdometryDelta compare( | Call, signature or argument list | Uses compare in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | compare |
| 31 | const OdometrySample& previous, | Statement / continuation | Contributes const OdometrySample& previous, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | const OdometrySample& current) const; | Statement / continuation | Contributes const OdometrySample& current) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | OdometryContinuityLimits limits_; | Statement / continuation | Contributes OdometryContinuityLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4873a47821cf03"></a>

#### 10.893 Booster_T2/include/booster_t2/odometry_formatter.hpp

- Package and format — · cpp · mode depends on caller. 23 lines.
- Role odometry formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/odometry_state.hpp](#f-2faa1c4be32c28).
- Referenced by [Booster_T2/src/core/odometry_formatter.cpp](part_080.md#f-cffea0079bcf04), [Booster_T2/tests/test_odometry.cpp](part_084.md#f-afbfa41fe9e90a), [Booster_T2/tools/booster_odometry.cpp](part_085.md#f-fad558175a93f4).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/odometry_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class OdometryFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const OdometrySample& sample,
   14          const OdometryStatus& status,
   15          const OdometryValidationResult& validation) const;
   16  
   17      std::string toJson(
   18          const OdometrySample& sample,
   19          const OdometryStatus& status,
   20          const OdometryValidationResult& validation) const;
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
| 5 | #include "booster_t2/odometry_state.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class OdometryFormatter | Type, namespace or function declaration | Introduces class OdometryFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const OdometrySample& sample, | Statement / continuation | Contributes const OdometrySample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | const OdometryStatus& status, | Statement / continuation | Contributes const OdometryStatus& status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | const OdometryValidationResult& validation) const; | Statement / continuation | Contributes const OdometryValidationResult& validation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 18 | const OdometrySample& sample, | Statement / continuation | Contributes const OdometrySample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | const OdometryStatus& status, | Statement / continuation | Contributes const OdometryStatus& status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | const OdometryValidationResult& validation) const; | Statement / continuation | Contributes const OdometryValidationResult& validation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d5d90fd44deb3b"></a>

#### 10.894 Booster_T2/include/booster_t2/odometry_monitor.hpp

- Package and format — · cpp · mode depends on caller. 24 lines.
- Role odometry monitor — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/odometry_state.hpp](#f-2faa1c4be32c28).
- Referenced by [Booster_T2/src/core/odometry_monitor.cpp](part_080.md#f-e605092e7b1545), [Booster_T2/tests/test_odometry.cpp](part_084.md#f-afbfa41fe9e90a), [Booster_T2/tools/booster_odometry.cpp](part_085.md#f-fad558175a93f4).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  
    5  #include "booster_t2/odometry_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class OdometryMonitor
   10  {
   11  public:
   12      explicit OdometryMonitor(
   13          uint64_t stale_threshold_ns =
   14              1000000000ULL);
   15  
   16      OdometryStatus evaluate(
   17          const OdometrySample& sample,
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
| 5 | #include "booster_t2/odometry_state.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class OdometryMonitor | Type, namespace or function declaration | Introduces class OdometryMonitor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | explicit OdometryMonitor( | Call, signature or argument list | Uses OdometryMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryMonitor |
| 13 | uint64_t stale_threshold_ns = | Statement / continuation | Contributes uint64_t stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | OdometryStatus evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 17 | const OdometrySample& sample, | Statement / continuation | Contributes const OdometrySample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | uint64_t now_ns) const; | Statement / continuation | Contributes uint64_t now_ns) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | uint64_t stale_threshold_ns_; | Statement / continuation | Contributes uint64_t stale_threshold_ns_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-41e81c2b19ad01"></a>

#### 10.895 Booster_T2/include/booster_t2/odometry_service.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role odometry service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/odometry_source.hpp](#f-ff8d0526c65e9c), [Booster_T2/include/booster_t2/profile.hpp](#f-b47343b10b66b1).
- Referenced by [Booster_T2/src/core/odometry_service.cpp](part_080.md#f-df294c0adff1c9), [Booster_T2/tests/test_odometry.cpp](part_084.md#f-afbfa41fe9e90a), [Booster_T2/tools/booster_odometry.cpp](part_085.md#f-fad558175a93f4).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <memory>
    4  
    5  #include "booster_t2/odometry_source.hpp"
    6  #include "booster_t2/profile.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  class OdometryService
   11  {
   12  public:
   13      OdometrySample read(
   14          StartupProfile profile) const;
   15  
   16  private:
   17      std::unique_ptr<OdometrySource>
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
| 5 | #include "booster_t2/odometry_source.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class OdometryService | Type, namespace or function declaration | Introduces class OdometryService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | OdometrySample read( | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 14 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | std::unique_ptr&lt;OdometrySource&gt; | Statement / continuation | Contributes std::unique_ptr&lt;OdometrySource&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | createSource( | Call, signature or argument list | Uses createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createSource |
| 19 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ff8d0526c65e9c"></a>

#### 10.896 Booster_T2/include/booster_t2/odometry_source.hpp

- Package and format — · cpp · mode depends on caller. 17 lines.
- Role odometry source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/odometry_state.hpp](#f-2faa1c4be32c28).
- Referenced by [Booster_T2/include/booster_t2/mock_odometry_source.hpp](#f-fd08337e33358b), [Booster_T2/include/booster_t2/odometry_service.hpp](#f-41e81c2b19ad01).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/odometry_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class OdometrySource
    8  {
    9  public:
   10      virtual ~OdometrySource() = default;
   11  
   12      virtual OdometrySample read() = 0;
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
| 3 | #include "booster_t2/odometry_state.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class OdometrySource | Type, namespace or function declaration | Introduces class OdometrySource. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~OdometrySource() = default; | Assignment / declaration | Sets or initializes state with virtual ~OdometrySource() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual OdometrySample read() = 0; | Assignment / declaration | Sets or initializes state with virtual OdometrySample read() = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | virtual const char* backendName() const = 0; | Assignment / declaration | Sets or initializes state with virtual const char* backendName() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2faa1c4be32c28"></a>

#### 10.897 Booster_T2/include/booster_t2/odometry_state.hpp

- Package and format — · cpp · mode depends on caller. 89 lines.
- Role odometry state — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/odometry_continuity.hpp](#f-ff569257e63c7c), [Booster_T2/include/booster_t2/odometry_formatter.hpp](#f-4873a47821cf03), [Booster_T2/include/booster_t2/odometry_monitor.hpp](#f-d5d90fd44deb3b), [Booster_T2/include/booster_t2/odometry_source.hpp](#f-ff8d0526c65e9c), [Booster_T2/include/booster_t2/odometry_store.hpp](#f-b912ab53c3a5da), [Booster_T2/include/booster_t2/odometry_validator.hpp](#f-7e56b06e5aca69), [Booster_T2/src/core/odometry_state.cpp](part_080.md#f-d8e2b706f02550).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class OdometryHealth
    9  {
   10      UNKNOWN = 0,
   11      OK,
   12      STALE,
   13      DISCONNECTED,
   14      INVALID,
   15      ERROR
   16  };
   17  
   18  const char* odometryHealthToString(
   19      OdometryHealth health);
   20  
   21  struct OdometrySample
   22  {
   23      double x = 0.0;
   24  
   25      double y = 0.0;
   26  
   27      double theta = 0.0;
   28  
   29      bool valid = false;
   30  
   31      bool connected = false;
   32  
   33      uint64_t timestamp_ns = 0;
   34  
   35      uint64_t sequence = 0;
   36  
   37      std::string source;
   38  
   39      std::string message;
   40  };
   41  
   42  struct OdometryStatus
   43  {
   44      OdometryHealth health =
   45          OdometryHealth::UNKNOWN;
   46  
   47      uint64_t now_ns = 0;
   48  
   49      uint64_t timestamp_ns = 0;
   50  
   51      uint64_t age_ns = 0;
   52  
   53      uint64_t stale_threshold_ns =
   54          1000000000ULL;
   55  
   56      bool connected = false;
   57  
   58      bool valid = false;
   59  };
   60  
   61  struct OdometryValidationResult
   62  {
   63      bool finite = false;
   64  
   65      bool position_plausible = false;
   66  
   67      bool theta_plausible = false;
   68  
   69      bool overall_valid = false;
   70  
   71      std::string message;
   72  };
   73  
   74  struct OdometryDelta
   75  {
   76      double dx = 0.0;
   77  
   78      double dy = 0.0;
   79  
   80      double dtheta = 0.0;
   81  
   82      double distance = 0.0;
   83  
   84      bool valid = false;
   85  
   86      bool jump_detected = false;
   87  };
   88  
   89  }  // namespace booster_t2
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
| 8 | enum class OdometryHealth | Type, namespace or function declaration | Introduces enum class OdometryHealth. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | OK, | Statement / continuation | Contributes OK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | STALE, | Statement / continuation | Contributes STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | DISCONNECTED, | Statement / continuation | Contributes DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | INVALID, | Statement / continuation | Contributes INVALID, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ERROR | Statement / continuation | Contributes ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | const char* odometryHealthToString( | Call, signature or argument list | Uses odometryHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | odometryHealthToString |
| 19 | OdometryHealth health); | Statement / continuation | Contributes OdometryHealth health); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | struct OdometrySample | Type, namespace or function declaration | Introduces struct OdometrySample. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | double x = 0.0; | Assignment / declaration | Sets or initializes state with double x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | double y = 0.0; | Assignment / declaration | Sets or initializes state with double y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | double theta = 0.0; | Assignment / declaration | Sets or initializes state with double theta = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | struct OdometryStatus | Type, namespace or function declaration | Introduces struct OdometryStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | OdometryHealth health = | Statement / continuation | Contributes OdometryHealth health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | OdometryHealth::UNKNOWN; | Statement / continuation | Contributes OdometryHealth::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | uint64_t now_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t now_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | uint64_t age_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t age_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | uint64_t stale_threshold_ns = | Statement / continuation | Contributes uint64_t stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | struct OdometryValidationResult | Type, namespace or function declaration | Introduces struct OdometryValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | bool position_plausible = false; | Assignment / declaration | Sets or initializes state with bool position_plausible = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | bool theta_plausible = false; | Assignment / declaration | Sets or initializes state with bool theta_plausible = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | struct OdometryDelta | Type, namespace or function declaration | Introduces struct OdometryDelta. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | double dx = 0.0; | Assignment / declaration | Sets or initializes state with double dx = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | double dy = 0.0; | Assignment / declaration | Sets or initializes state with double dy = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | double dtheta = 0.0; | Assignment / declaration | Sets or initializes state with double dtheta = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | double distance = 0.0; | Assignment / declaration | Sets or initializes state with double distance = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | bool jump_detected = false; | Assignment / declaration | Sets or initializes state with bool jump_detected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b912ab53c3a5da"></a>

#### 10.898 Booster_T2/include/booster_t2/odometry_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role odometry store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/odometry_state.hpp](#f-2faa1c4be32c28).
- Referenced by [Booster_T2/src/core/odometry_store.cpp](part_080.md#f-13ddcd748c7a9b), [Booster_T2/tests/test_odometry.cpp](part_084.md#f-afbfa41fe9e90a).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/odometry_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class OdometryStore
   10  {
   11  public:
   12      void update(
   13          const OdometrySample& sample);
   14  
   15      OdometrySample snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      OdometrySample sample_;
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
| 5 | #include "booster_t2/odometry_state.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class OdometryStore | Type, namespace or function declaration | Introduces class OdometryStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const OdometrySample& sample); | Statement / continuation | Contributes const OdometrySample& sample); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | OdometrySample snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | OdometrySample sample_; | Statement / continuation | Contributes OdometrySample sample_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7e56b06e5aca69"></a>

#### 10.899 Booster_T2/include/booster_t2/odometry_validator.hpp

- Package and format — · cpp · mode depends on caller. 36 lines.
- Role odometry validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/odometry_state.hpp](#f-2faa1c4be32c28).
- Referenced by [Booster_T2/src/core/odometry_validator.cpp](part_080.md#f-96602ff1c5c9d8), [Booster_T2/tests/test_odometry.cpp](part_084.md#f-afbfa41fe9e90a), [Booster_T2/tools/booster_odometry.cpp](part_085.md#f-fad558175a93f4).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/odometry_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct OdometryValidationLimits
    8  {
    9      /*
   10       * Broad development sanity limits.
   11       *
   12       * These are NOT Booster T2 specifications.
   13       */
   14  
   15      double max_abs_position_m =
   16          100000.0;
   17  
   18      double max_abs_theta =
   19          100000.0;
   20  };
   21  
   22  class OdometryValidator
   23  {
   24  public:
   25      explicit OdometryValidator(
   26          const OdometryValidationLimits& limits =
   27              OdometryValidationLimits{});
   28  
   29      OdometryValidationResult validate(
   30          const OdometrySample& sample) const;
   31  
   32  private:
   33      OdometryValidationLimits limits_;
   34  };
   35  
   36  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/odometry_state.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct OdometryValidationLimits | Type, namespace or function declaration | Introduces struct OdometryValidationLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * Broad development sanity limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * These are NOT Booster T2 specifications. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | double max_abs_position_m = | Statement / continuation | Contributes double max_abs_position_m = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | 100000.0; | Statement / continuation | Contributes 100000.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | double max_abs_theta = | Statement / continuation | Contributes double max_abs_theta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | 100000.0; | Statement / continuation | Contributes 100000.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | class OdometryValidator | Type, namespace or function declaration | Introduces class OdometryValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | explicit OdometryValidator( | Call, signature or argument list | Uses OdometryValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OdometryValidator |
| 26 | const OdometryValidationLimits& limits = | Statement / continuation | Contributes const OdometryValidationLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | OdometryValidationLimits{}); | Statement / continuation | Contributes OdometryValidationLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | OdometryValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 30 | const OdometrySample& sample) const; | Statement / continuation | Contributes const OdometrySample& sample) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | OdometryValidationLimits limits_; | Statement / continuation | Contributes OdometryValidationLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-536a243b374f39"></a>

#### 10.900 Booster_T2/include/booster_t2/omni_motion.hpp

- Package and format — · cpp · mode depends on caller. 63 lines.
- Role omni motion — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/mock_omni_motion_controller.hpp](#f-b59e37944893d5), [Booster_T2/include/booster_t2/omni_motion_formatter.hpp](#f-9b7ac2a5390a54), [Booster_T2/include/booster_t2/omni_motion_gate.hpp](#f-e934d4511f5cad), [Booster_T2/include/booster_t2/omni_motion_service.hpp](#f-9f3586c95366b5), [Booster_T2/include/booster_t2/omni_motion_store.hpp](#f-c8ca714c0f3e03), [Booster_T2/include/booster_t2/omni_motion_validator.hpp](#f-cfc0fe5b6d0681), [Booster_T2/src/core/omni_motion.cpp](part_080.md#f-121e32d50bdc33).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class OmniMotionStatus
    9  {
   10      UNKNOWN = 0,
   11      BLOCKED,
   12      SUCCESS,
   13      INVALID_REQUEST,
   14      SERVICE_UNAVAILABLE,
   15      RPC_ERROR,
   16      HARDWARE_UNAVAILABLE
   17  };
   18  
   19  const char* omniMotionStatusToString(
   20      OmniMotionStatus status);
   21  
   22  struct OmniMotionRequest
   23  {
   24      float vx_mps = 0.0F;
   25      float vy_mps = 0.0F;
   26      float vyaw_rad_s = 0.0F;
   27  
   28      uint32_t duration_ms = 0;
   29  
   30      bool enable_hardware = false;
   31      bool enable_commands = false;
   32      bool explicit_execute = false;
   33  };
   34  
   35  struct OmniMotionResult
   36  {
   37      OmniMotionStatus status =
   38          OmniMotionStatus::UNKNOWN;
   39  
   40      bool command_authorized = false;
   41      bool command_sent = false;
   42      bool stop_sent = false;
   43  
   44      float requested_vx_mps = 0.0F;
   45      float requested_vy_mps = 0.0F;
   46      float requested_vyaw_rad_s = 0.0F;
   47  
   48      float commanded_vx_mps = 0.0F;
   49      float commanded_vy_mps = 0.0F;
   50      float commanded_vyaw_rad_s = 0.0F;
   51  
   52      uint32_t duration_ms = 0;
   53  
   54      int32_t walking_mode_rpc_code = -1;
   55      int32_t move_rpc_code = -1;
   56      int32_t stop_rpc_code = -1;
   57      int32_t prepare_mode_rpc_code = -1;
   58  
   59      std::string backend;
   60      std::string message;
   61  };
   62  
   63  }  // namespace booster_t2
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
| 8 | enum class OmniMotionStatus | Type, namespace or function declaration | Introduces enum class OmniMotionStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | BLOCKED, | Statement / continuation | Contributes BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | SUCCESS, | Statement / continuation | Contributes SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | INVALID_REQUEST, | Statement / continuation | Contributes INVALID_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | RPC_ERROR, | Statement / continuation | Contributes RPC_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | HARDWARE_UNAVAILABLE | Statement / continuation | Contributes HARDWARE_UNAVAILABLE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const char* omniMotionStatusToString( | Call, signature or argument list | Uses omniMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | omniMotionStatusToString |
| 20 | OmniMotionStatus status); | Statement / continuation | Contributes OmniMotionStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | struct OmniMotionRequest | Type, namespace or function declaration | Introduces struct OmniMotionRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | float vx_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float vx_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | float vy_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float vy_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | float vyaw_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with float vyaw_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | struct OmniMotionResult | Type, namespace or function declaration | Introduces struct OmniMotionResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | OmniMotionStatus status = | Statement / continuation | Contributes OmniMotionStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | OmniMotionStatus::UNKNOWN; | Statement / continuation | Contributes OmniMotionStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool command_authorized = false; | Assignment / declaration | Sets or initializes state with bool command_authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | bool command_sent = false; | Assignment / declaration | Sets or initializes state with bool command_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | bool stop_sent = false; | Assignment / declaration | Sets or initializes state with bool stop_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | float requested_vx_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float requested_vx_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | float requested_vy_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float requested_vy_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | float requested_vyaw_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with float requested_vyaw_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | float commanded_vx_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float commanded_vx_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | float commanded_vy_mps = 0.0F; | Assignment / declaration | Sets or initializes state with float commanded_vy_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | float commanded_vyaw_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with float commanded_vyaw_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | int32_t walking_mode_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t walking_mode_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | int32_t move_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t move_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | int32_t stop_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t stop_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | int32_t prepare_mode_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t prepare_mode_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9b7ac2a5390a54"></a>

#### 10.901 Booster_T2/include/booster_t2/omni_motion_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role omni motion formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/omni_motion.hpp](#f-536a243b374f39).
- Referenced by [Booster_T2/src/core/omni_motion_formatter.cpp](part_080.md#f-78fde5070ab685), [Booster_T2/tests/test_omni_motion.cpp](part_084.md#f-8ccb2bb56bb5c1), [Booster_T2/tools/booster_omni_motion.cpp](part_085.md#f-21fab260a8a7aa).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/omni_motion.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class OmniMotionFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const OmniMotionResult& result) const;
   14  
   15      std::string toJson(
   16          const OmniMotionResult& result) const;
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
| 5 | #include "booster_t2/omni_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class OmniMotionFormatter | Type, namespace or function declaration | Introduces class OmniMotionFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const OmniMotionResult& result) const; | Statement / continuation | Contributes const OmniMotionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const OmniMotionResult& result) const; | Statement / continuation | Contributes const OmniMotionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e934d4511f5cad"></a>

#### 10.902 Booster_T2/include/booster_t2/omni_motion_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role omni motion gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/omni_motion.hpp](#f-536a243b374f39).
- Referenced by [Booster_T2/src/core/mock_omni_motion_controller.cpp](part_080.md#f-341448b4c17ae3), [Booster_T2/src/core/omni_motion_gate.cpp](part_080.md#f-4e717c8d4d629d).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/omni_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class OmniMotionGate
    8  {
    9  public:
   10      bool authorized(
   11          const OmniMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/omni_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class OmniMotionGate | Type, namespace or function declaration | Introduces class OmniMotionGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool authorized( | Call, signature or argument list | Uses authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | authorized |
| 11 | const OmniMotionRequest& request) const; | Statement / continuation | Contributes const OmniMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9f3586c95366b5"></a>

#### 10.903 Booster_T2/include/booster_t2/omni_motion_service.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role omni motion service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/omni_motion.hpp](#f-536a243b374f39).
- Referenced by [Booster_T2/src/core/omni_motion_service.cpp](part_080.md#f-943fbf921f224b), [Booster_T2/tests/test_omni_motion.cpp](part_084.md#f-8ccb2bb56bb5c1), [Booster_T2/tools/booster_omni_motion.cpp](part_085.md#f-21fab260a8a7aa).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/omni_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class OmniMotionService
    8  {
    9  public:
   10      OmniMotionResult executeMock(
   11          const OmniMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/omni_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class OmniMotionService | Type, namespace or function declaration | Introduces class OmniMotionService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | OmniMotionResult executeMock( | Call, signature or argument list | Uses executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executeMock |
| 11 | const OmniMotionRequest& request) const; | Statement / continuation | Contributes const OmniMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c8ca714c0f3e03"></a>

#### 10.904 Booster_T2/include/booster_t2/omni_motion_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role omni motion store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/omni_motion.hpp](#f-536a243b374f39).
- Referenced by [Booster_T2/src/core/omni_motion_store.cpp](part_080.md#f-b127d9a53e0889), [Booster_T2/tests/test_omni_motion.cpp](part_084.md#f-8ccb2bb56bb5c1).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/omni_motion.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class OmniMotionStore
   10  {
   11  public:
   12      void update(
   13          const OmniMotionResult& result);
   14  
   15      OmniMotionResult snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      OmniMotionResult result_;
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
| 5 | #include "booster_t2/omni_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class OmniMotionStore | Type, namespace or function declaration | Introduces class OmniMotionStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const OmniMotionResult& result); | Statement / continuation | Contributes const OmniMotionResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | OmniMotionResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | OmniMotionResult result_; | Statement / continuation | Contributes OmniMotionResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cfc0fe5b6d0681"></a>

#### 10.905 Booster_T2/include/booster_t2/omni_motion_validator.hpp

- Package and format — · cpp · mode depends on caller. 50 lines.
- Role omni motion validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/omni_motion.hpp](#f-536a243b374f39).
- Referenced by [Booster_T2/src/core/mock_omni_motion_controller.cpp](part_080.md#f-341448b4c17ae3), [Booster_T2/src/core/omni_motion_validator.cpp](part_080.md#f-996563ead2fd78), [Booster_T2/tests/test_speed_limits.cpp](part_084.md#f-bd28e99dc7b4d1).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/omni_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct OmniMotionValidationLimits
    8  {
    9      /*
   10       * Application development-test limits.
   11       * NOT Booster T2 hardware limits.
   12       */
   13      float max_abs_vx_mps = 1.50F;
   14      float max_abs_vy_mps = 0.50F;
   15      float max_abs_vyaw_rad_s = 1.00F;
   16  
   17      uint32_t max_duration_ms = 3000;
   18  };
   19  
   20  struct OmniMotionValidationResult
   21  {
   22      bool finite = false;
   23      bool nonzero_command = false;
   24  
   25      bool vx_valid = false;
   26      bool vy_valid = false;
   27      bool vyaw_valid = false;
   28  
   29      bool duration_valid = false;
   30  
   31      bool overall_valid = false;
   32  
   33      std::string message;
   34  };
   35  
   36  class OmniMotionValidator
   37  {
   38  public:
   39      explicit OmniMotionValidator(
   40          const OmniMotionValidationLimits& limits =
   41              OmniMotionValidationLimits{});
   42  
   43      OmniMotionValidationResult validate(
   44          const OmniMotionRequest& request) const;
   45  
   46  private:
   47      OmniMotionValidationLimits limits_;
   48  };
   49  
   50  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/omni_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct OmniMotionValidationLimits | Type, namespace or function declaration | Introduces struct OmniMotionValidationLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * Application development-test limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * NOT Booster T2 hardware limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | float max_abs_vx_mps = 1.50F; | Assignment / declaration | Sets or initializes state with float max_abs_vx_mps = 1.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | float max_abs_vy_mps = 0.50F; | Assignment / declaration | Sets or initializes state with float max_abs_vy_mps = 0.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | float max_abs_vyaw_rad_s = 1.00F; | Assignment / declaration | Sets or initializes state with float max_abs_vyaw_rad_s = 1.00F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | uint32_t max_duration_ms = 3000; | Assignment / declaration | Sets or initializes state with uint32_t max_duration_ms = 3000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | struct OmniMotionValidationResult | Type, namespace or function declaration | Introduces struct OmniMotionValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | bool nonzero_command = false; | Assignment / declaration | Sets or initializes state with bool nonzero_command = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | bool vx_valid = false; | Assignment / declaration | Sets or initializes state with bool vx_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | bool vy_valid = false; | Assignment / declaration | Sets or initializes state with bool vy_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | bool vyaw_valid = false; | Assignment / declaration | Sets or initializes state with bool vyaw_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | bool duration_valid = false; | Assignment / declaration | Sets or initializes state with bool duration_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | class OmniMotionValidator | Type, namespace or function declaration | Introduces class OmniMotionValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | explicit OmniMotionValidator( | Call, signature or argument list | Uses OmniMotionValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | OmniMotionValidator |
| 40 | const OmniMotionValidationLimits& limits = | Statement / continuation | Contributes const OmniMotionValidationLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | OmniMotionValidationLimits{}); | Statement / continuation | Contributes OmniMotionValidationLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | OmniMotionValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 44 | const OmniMotionRequest& request) const; | Statement / continuation | Contributes const OmniMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | OmniMotionValidationLimits limits_; | Statement / continuation | Contributes OmniMotionValidationLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-839485d12e06cc"></a>

#### 10.906 Booster_T2/include/booster_t2/posture_control.hpp

- Package and format — · cpp · mode depends on caller. 71 lines.
- Role posture control — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/mock_posture_controller.hpp](#f-a7d7472c1731f4), [Booster_T2/include/booster_t2/posture_formatter.hpp](#f-b4a582a66abb83), [Booster_T2/include/booster_t2/posture_gate.hpp](#f-e5f5c22601e879), [Booster_T2/include/booster_t2/posture_service.hpp](#f-bba6b949726bbb), [Booster_T2/include/booster_t2/posture_store.hpp](#f-f95f0bd127a443), [Booster_T2/src/core/posture_control.cpp](part_080.md#f-a4a05f63902c3b).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class PostureCommand
    9  {
   10      NONE = 0,
   11      ENTER_PREPARE,
   12      GET_UP
   13  };
   14  
   15  enum class PostureCommandStatus
   16  {
   17      UNKNOWN = 0,
   18      READY,
   19      BLOCKED,
   20      SUCCESS,
   21      SERVICE_UNAVAILABLE,
   22      RPC_ERROR,
   23      HARDWARE_UNAVAILABLE
   24  };
   25  
   26  const char* postureCommandToString(
   27      PostureCommand command);
   28  
   29  const char* postureCommandStatusToString(
   30      PostureCommandStatus status);
   31  
   32  struct PostureCommandRequest
   33  {
   34      PostureCommand command =
   35          PostureCommand::NONE;
   36  
   37      bool enable_hardware = false;
   38  
   39      bool enable_commands = false;
   40  
   41      bool explicit_execute = false;
   42  };
   43  
   44  struct PostureCommandResult
   45  {
   46      PostureCommand command =
   47          PostureCommand::NONE;
   48  
   49      PostureCommandStatus status =
   50          PostureCommandStatus::UNKNOWN;
   51  
   52      bool command_authorized = false;
   53  
   54      bool command_sent = false;
   55  
   56      int32_t rpc_code = -1;
   57  
   58      int mode_before = -1;
   59  
   60      int mode_after = -1;
   61  
   62      int body_control_before = -1;
   63  
   64      int body_control_after = -1;
   65  
   66      std::string backend;
   67  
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
| 8 | enum class PostureCommand | Type, namespace or function declaration | Introduces enum class PostureCommand. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | NONE = 0, | Assignment / declaration | Sets or initializes state with NONE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | ENTER_PREPARE, | Statement / continuation | Contributes ENTER_PREPARE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | GET_UP | Statement / continuation | Contributes GET_UP to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | enum class PostureCommandStatus | Type, namespace or function declaration | Introduces enum class PostureCommandStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | READY, | Statement / continuation | Contributes READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | BLOCKED, | Statement / continuation | Contributes BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | SUCCESS, | Statement / continuation | Contributes SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | RPC_ERROR, | Statement / continuation | Contributes RPC_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | HARDWARE_UNAVAILABLE | Statement / continuation | Contributes HARDWARE_UNAVAILABLE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | const char* postureCommandToString( | Call, signature or argument list | Uses postureCommandToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postureCommandToString |
| 27 | PostureCommand command); | Statement / continuation | Contributes PostureCommand command); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | const char* postureCommandStatusToString( | Call, signature or argument list | Uses postureCommandStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postureCommandStatusToString |
| 30 | PostureCommandStatus status); | Statement / continuation | Contributes PostureCommandStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | struct PostureCommandRequest | Type, namespace or function declaration | Introduces struct PostureCommandRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | PostureCommand command = | Statement / continuation | Contributes PostureCommand command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | PostureCommand::NONE; | Statement / continuation | Contributes PostureCommand::NONE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | struct PostureCommandResult | Type, namespace or function declaration | Introduces struct PostureCommandResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | PostureCommand command = | Statement / continuation | Contributes PostureCommand command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | PostureCommand::NONE; | Statement / continuation | Contributes PostureCommand::NONE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | PostureCommandStatus status = | Statement / continuation | Contributes PostureCommandStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | PostureCommandStatus::UNKNOWN; | Statement / continuation | Contributes PostureCommandStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | bool command_authorized = false; | Assignment / declaration | Sets or initializes state with bool command_authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | bool command_sent = false; | Assignment / declaration | Sets or initializes state with bool command_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | int32_t rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | int mode_before = -1; | Assignment / declaration | Sets or initializes state with int mode_before = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | int mode_after = -1; | Assignment / declaration | Sets or initializes state with int mode_after = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | int body_control_before = -1; | Assignment / declaration | Sets or initializes state with int body_control_before = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | int body_control_after = -1; | Assignment / declaration | Sets or initializes state with int body_control_after = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b4a582a66abb83"></a>

#### 10.907 Booster_T2/include/booster_t2/posture_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role posture formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/posture_control.hpp](#f-839485d12e06cc).
- Referenced by [Booster_T2/src/core/posture_formatter.cpp](part_080.md#f-fb6677e4dee942), [Booster_T2/tests/test_posture.cpp](part_084.md#f-e44dc71c5a68ba), [Booster_T2/tools/booster_posture.cpp](part_085.md#f-835e09eabf536f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/posture_control.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class PostureFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const PostureCommandResult& result) const;
   14  
   15      std::string toJson(
   16          const PostureCommandResult& result) const;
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
| 5 | #include "booster_t2/posture_control.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class PostureFormatter | Type, namespace or function declaration | Introduces class PostureFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const PostureCommandResult& result) const; | Statement / continuation | Contributes const PostureCommandResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const PostureCommandResult& result) const; | Statement / continuation | Contributes const PostureCommandResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e5f5c22601e879"></a>

#### 10.908 Booster_T2/include/booster_t2/posture_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role posture gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/posture_control.hpp](#f-839485d12e06cc).
- Referenced by [Booster_T2/src/core/mock_posture_controller.cpp](part_080.md#f-1ae75348318b4a), [Booster_T2/src/core/posture_gate.cpp](part_080.md#f-8940c035697a74).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/posture_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class PostureGate
    8  {
    9  public:
   10      bool authorized(
   11          const PostureCommandRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/posture_control.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class PostureGate | Type, namespace or function declaration | Introduces class PostureGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool authorized( | Call, signature or argument list | Uses authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | authorized |
| 11 | const PostureCommandRequest& request) const; | Statement / continuation | Contributes const PostureCommandRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-bba6b949726bbb"></a>

#### 10.909 Booster_T2/include/booster_t2/posture_service.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role posture service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/posture_control.hpp](#f-839485d12e06cc).
- Referenced by [Booster_T2/src/core/posture_service.cpp](part_080.md#f-639b98c75e320f), [Booster_T2/tests/test_posture.cpp](part_084.md#f-e44dc71c5a68ba), [Booster_T2/tools/booster_posture.cpp](part_085.md#f-835e09eabf536f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/posture_control.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class PostureService
    8  {
    9  public:
   10      PostureCommandResult executeMock(
   11          const PostureCommandRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/posture_control.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class PostureService | Type, namespace or function declaration | Introduces class PostureService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | PostureCommandResult executeMock( | Call, signature or argument list | Uses executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executeMock |
| 11 | const PostureCommandRequest& request) const; | Statement / continuation | Contributes const PostureCommandRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f95f0bd127a443"></a>

#### 10.910 Booster_T2/include/booster_t2/posture_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role posture store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/posture_control.hpp](#f-839485d12e06cc).
- Referenced by [Booster_T2/src/core/posture_store.cpp](part_080.md#f-8dc144a7c20874), [Booster_T2/tests/test_posture.cpp](part_084.md#f-e44dc71c5a68ba).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/posture_control.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class PostureStore
   10  {
   11  public:
   12      void update(
   13          const PostureCommandResult& result);
   14  
   15      PostureCommandResult snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      PostureCommandResult result_;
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
| 5 | #include "booster_t2/posture_control.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class PostureStore | Type, namespace or function declaration | Introduces class PostureStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const PostureCommandResult& result); | Statement / continuation | Contributes const PostureCommandResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | PostureCommandResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | PostureCommandResult result_; | Statement / continuation | Contributes PostureCommandResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b47343b10b66b1"></a>

#### 10.911 Booster_T2/include/booster_t2/profile.hpp

- Package and format — · cpp · mode depends on caller. 30 lines.
- Role profile — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/robot_config.hpp](#f-b2972d5c3ba135).
- Referenced by [Booster_T2/include/booster_t2/application.hpp](part_074.md#f-c5b00b3181e157), [Booster_T2/include/booster_t2/config_loader.hpp](part_075.md#f-5bd36cbef09891), [Booster_T2/include/booster_t2/discovery_service.hpp](part_075.md#f-d832b04501c7c8), [Booster_T2/include/booster_t2/imu_service.hpp](part_075.md#f-70a85e39a78feb), [Booster_T2/include/booster_t2/low_level_state_service.hpp](part_075.md#f-d47ce09ac3be64), [Booster_T2/include/booster_t2/mode_status_service.hpp](#f-dfda2c627109fe), [Booster_T2/include/booster_t2/odometry_service.hpp](#f-41e81c2b19ad01), [Booster_T2/include/booster_t2/remote_controller_service.hpp](#f-9e09f21f89e48f), [Booster_T2/src/core/profile.cpp](part_080.md#f-89731adcc6f858).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/robot_config.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  enum class StartupProfile
   10  {
   11      MOCK = 0,
   12      REAL_READONLY,
   13      REAL_COMMAND,
   14      UNKNOWN
   15  };
   16  
   17  const char* toString(StartupProfile profile);
   18  
   19  StartupProfile profileFromString(
   20      const std::string& value);
   21  
   22  struct ProfileConfig
   23  {
   24      StartupProfile profile =
   25          StartupProfile::UNKNOWN;
   26  
   27      RobotConfig robot;
   28  };
   29  
   30  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/robot_config.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_config.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | enum class StartupProfile | Type, namespace or function declaration | Introduces enum class StartupProfile. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | MOCK = 0, | Assignment / declaration | Sets or initializes state with MOCK = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | REAL_READONLY, | Statement / continuation | Contributes REAL_READONLY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | REAL_COMMAND, | Statement / continuation | Contributes REAL_COMMAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | UNKNOWN | Statement / continuation | Contributes UNKNOWN to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | const char* toString(StartupProfile profile); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | StartupProfile profileFromString( | Call, signature or argument list | Uses profileFromString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | profileFromString |
| 20 | const std::string& value); | Statement / continuation | Contributes const std::string& value); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | struct ProfileConfig | Type, namespace or function declaration | Introduces struct ProfileConfig. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | StartupProfile profile = | Statement / continuation | Contributes StartupProfile profile = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | StartupProfile::UNKNOWN; | Statement / continuation | Contributes StartupProfile::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | RobotConfig robot; | Statement / continuation | Contributes RobotConfig robot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-12cbd10ea6350f"></a>

#### 10.912 Booster_T2/include/booster_t2/remote_controller_formatter.hpp

- Package and format — · cpp · mode depends on caller. 23 lines.
- Role remote controller formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/remote_controller_state.hpp](#f-cfc5ac04271a12).
- Referenced by [Booster_T2/src/core/remote_controller_formatter.cpp](part_081.md#f-c6173f9d776cb5), [Booster_T2/tests/test_remote_controller.cpp](part_084.md#f-c6b6442255fa57), [Booster_T2/tools/booster_remote_controller.cpp](part_088.md#f-3da2a59d5ba3dc).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/remote_controller_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class RemoteControllerFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const RemoteControllerSample& sample,
   14          const RemoteControllerStatus& status,
   15          const RemoteControllerValidationResult& validation) const;
   16  
   17      std::string toJson(
   18          const RemoteControllerSample& sample,
   19          const RemoteControllerStatus& status,
   20          const RemoteControllerValidationResult& validation) const;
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
| 5 | #include "booster_t2/remote_controller_state.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class RemoteControllerFormatter | Type, namespace or function declaration | Introduces class RemoteControllerFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const RemoteControllerSample& sample, | Statement / continuation | Contributes const RemoteControllerSample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | const RemoteControllerStatus& status, | Statement / continuation | Contributes const RemoteControllerStatus& status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | const RemoteControllerValidationResult& validation) const; | Statement / continuation | Contributes const RemoteControllerValidationResult& validation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 18 | const RemoteControllerSample& sample, | Statement / continuation | Contributes const RemoteControllerSample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | const RemoteControllerStatus& status, | Statement / continuation | Contributes const RemoteControllerStatus& status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | const RemoteControllerValidationResult& validation) const; | Statement / continuation | Contributes const RemoteControllerValidationResult& validation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1f43e5aba84256"></a>

#### 10.913 Booster_T2/include/booster_t2/remote_controller_monitor.hpp

- Package and format — · cpp · mode depends on caller. 24 lines.
- Role remote controller monitor — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/remote_controller_state.hpp](#f-cfc5ac04271a12).
- Referenced by [Booster_T2/src/core/remote_controller_monitor.cpp](part_081.md#f-d24f54e3faa61e), [Booster_T2/tests/test_remote_controller.cpp](part_084.md#f-c6b6442255fa57), [Booster_T2/tools/booster_remote_controller.cpp](part_088.md#f-3da2a59d5ba3dc).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  
    5  #include "booster_t2/remote_controller_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class RemoteControllerMonitor
   10  {
   11  public:
   12      explicit RemoteControllerMonitor(
   13          uint64_t stale_threshold_ns =
   14              1000000000ULL);
   15  
   16      RemoteControllerStatus evaluate(
   17          const RemoteControllerSample& sample,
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
| 5 | #include "booster_t2/remote_controller_state.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class RemoteControllerMonitor | Type, namespace or function declaration | Introduces class RemoteControllerMonitor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | explicit RemoteControllerMonitor( | Call, signature or argument list | Uses RemoteControllerMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerMonitor |
| 13 | uint64_t stale_threshold_ns = | Statement / continuation | Contributes uint64_t stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | RemoteControllerStatus evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 17 | const RemoteControllerSample& sample, | Statement / continuation | Contributes const RemoteControllerSample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | uint64_t now_ns) const; | Statement / continuation | Contributes uint64_t now_ns) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | uint64_t stale_threshold_ns_; | Statement / continuation | Contributes uint64_t stale_threshold_ns_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9e09f21f89e48f"></a>

#### 10.914 Booster_T2/include/booster_t2/remote_controller_service.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role remote controller service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/profile.hpp](#f-b47343b10b66b1), [Booster_T2/include/booster_t2/remote_controller_source.hpp](#f-beddb6939b28a8).
- Referenced by [Booster_T2/src/core/remote_controller_service.cpp](part_081.md#f-ff3b8d00cd8489), [Booster_T2/tests/test_remote_controller.cpp](part_084.md#f-c6b6442255fa57), [Booster_T2/tools/booster_remote_controller.cpp](part_088.md#f-3da2a59d5ba3dc).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <memory>
    4  
    5  #include "booster_t2/profile.hpp"
    6  #include "booster_t2/remote_controller_source.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  class RemoteControllerService
   11  {
   12  public:
   13      RemoteControllerSample read(
   14          StartupProfile profile) const;
   15  
   16  private:
   17      std::unique_ptr<RemoteControllerSource>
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
| 5 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/remote_controller_source.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class RemoteControllerService | Type, namespace or function declaration | Introduces class RemoteControllerService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | RemoteControllerSample read( | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 14 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | std::unique_ptr&lt;RemoteControllerSource&gt; | Statement / continuation | Contributes std::unique_ptr&lt;RemoteControllerSource&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | createSource( | Call, signature or argument list | Uses createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createSource |
| 19 | StartupProfile profile) const; | Statement / continuation | Contributes StartupProfile profile) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-beddb6939b28a8"></a>

#### 10.915 Booster_T2/include/booster_t2/remote_controller_source.hpp

- Package and format — · cpp · mode depends on caller. 17 lines.
- Role remote controller source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/remote_controller_state.hpp](#f-cfc5ac04271a12).
- Referenced by [Booster_T2/include/booster_t2/mock_remote_controller_source.hpp](#f-96938009bcc5c0), [Booster_T2/include/booster_t2/remote_controller_service.hpp](#f-9e09f21f89e48f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/remote_controller_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class RemoteControllerSource
    8  {
    9  public:
   10      virtual ~RemoteControllerSource() = default;
   11  
   12      virtual RemoteControllerSample read() = 0;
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
| 3 | #include "booster_t2/remote_controller_state.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class RemoteControllerSource | Type, namespace or function declaration | Introduces class RemoteControllerSource. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~RemoteControllerSource() = default; | Assignment / declaration | Sets or initializes state with virtual ~RemoteControllerSource() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual RemoteControllerSample read() = 0; | Assignment / declaration | Sets or initializes state with virtual RemoteControllerSample read() = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | virtual const char* backendName() const = 0; | Assignment / declaration | Sets or initializes state with virtual const char* backendName() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-cfc5ac04271a12"></a>

#### 10.916 Booster_T2/include/booster_t2/remote_controller_state.hpp

- Package and format — · cpp · mode depends on caller. 104 lines.
- Role remote controller state — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/remote_controller_formatter.hpp](#f-12cbd10ea6350f), [Booster_T2/include/booster_t2/remote_controller_monitor.hpp](#f-1f43e5aba84256), [Booster_T2/include/booster_t2/remote_controller_source.hpp](#f-beddb6939b28a8), [Booster_T2/include/booster_t2/remote_controller_store.hpp](#f-60ff87f556f31f), [Booster_T2/include/booster_t2/remote_controller_validator.hpp](#f-07de86e391abf5), [Booster_T2/src/core/remote_controller_state.cpp](part_081.md#f-6b1973271c8fb3).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class RemoteControllerHealth
    9  {
   10      UNKNOWN = 0,
   11      OK,
   12      STALE,
   13      DISCONNECTED,
   14      INVALID,
   15      ERROR
   16  };
   17  
   18  const char* remoteControllerHealthToString(
   19      RemoteControllerHealth health);
   20  
   21  const char* remoteControllerEventToString(
   22      uint32_t event);
   23  
   24  struct RemoteControllerSample
   25  {
   26      uint32_t event = 0;
   27  
   28      float lx = 0.0F;
   29      float ly = 0.0F;
   30      float rx = 0.0F;
   31      float ry = 0.0F;
   32  
   33      bool a = false;
   34      bool b = false;
   35      bool x = false;
   36      bool y = false;
   37  
   38      bool lb = false;
   39      bool rb = false;
   40      bool lt = false;
   41      bool rt = false;
   42  
   43      bool ls = false;
   44      bool rs = false;
   45  
   46      bool back = false;
   47      bool start = false;
   48  
   49      bool hat_c = false;
   50      bool hat_u = false;
   51      bool hat_d = false;
   52      bool hat_l = false;
   53      bool hat_r = false;
   54  
   55      bool hat_lu = false;
   56      bool hat_ld = false;
   57      bool hat_ru = false;
   58      bool hat_rd = false;
   59  
   60      uint8_t reserved = 0;
   61  
   62      bool connected = false;
   63      bool valid = false;
   64  
   65      uint64_t timestamp_ns = 0;
   66      uint64_t sequence = 0;
   67  
   68      std::string source;
   69      std::string message;
   70  };
   71  
   72  struct RemoteControllerStatus
   73  {
   74      RemoteControllerHealth health =
   75          RemoteControllerHealth::UNKNOWN;
   76  
   77      uint64_t now_ns = 0;
   78      uint64_t timestamp_ns = 0;
   79      uint64_t age_ns = 0;
   80  
   81      uint64_t stale_threshold_ns =
   82          1000000000ULL;
   83  
   84      bool connected = false;
   85      bool valid = false;
   86  };
   87  
   88  struct RemoteControllerValidationResult
   89  {
   90      bool finite = false;
   91  
   92      bool lx_in_range = false;
   93      bool ly_in_range = false;
   94      bool rx_in_range = false;
   95      bool ry_in_range = false;
   96  
   97      bool axes_in_range = false;
   98  
   99      bool overall_valid = false;
  100  
  101      std::string message;
  102  };
  103  
  104  }  // namespace booster_t2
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
| 8 | enum class RemoteControllerHealth | Type, namespace or function declaration | Introduces enum class RemoteControllerHealth. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | OK, | Statement / continuation | Contributes OK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | STALE, | Statement / continuation | Contributes STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | DISCONNECTED, | Statement / continuation | Contributes DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | INVALID, | Statement / continuation | Contributes INVALID, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ERROR | Statement / continuation | Contributes ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | const char* remoteControllerHealthToString( | Call, signature or argument list | Uses remoteControllerHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remoteControllerHealthToString |
| 19 | RemoteControllerHealth health); | Statement / continuation | Contributes RemoteControllerHealth health); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const char* remoteControllerEventToString( | Call, signature or argument list | Uses remoteControllerEventToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remoteControllerEventToString |
| 22 | uint32_t event); | Statement / continuation | Contributes uint32_t event); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | struct RemoteControllerSample | Type, namespace or function declaration | Introduces struct RemoteControllerSample. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | uint32_t event = 0; | Assignment / declaration | Sets or initializes state with uint32_t event = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | float lx = 0.0F; | Assignment / declaration | Sets or initializes state with float lx = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | float ly = 0.0F; | Assignment / declaration | Sets or initializes state with float ly = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | float rx = 0.0F; | Assignment / declaration | Sets or initializes state with float rx = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | float ry = 0.0F; | Assignment / declaration | Sets or initializes state with float ry = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | bool a = false; | Assignment / declaration | Sets or initializes state with bool a = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | bool b = false; | Assignment / declaration | Sets or initializes state with bool b = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | bool x = false; | Assignment / declaration | Sets or initializes state with bool x = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | bool y = false; | Assignment / declaration | Sets or initializes state with bool y = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | bool lb = false; | Assignment / declaration | Sets or initializes state with bool lb = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | bool rb = false; | Assignment / declaration | Sets or initializes state with bool rb = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | bool lt = false; | Assignment / declaration | Sets or initializes state with bool lt = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | bool rt = false; | Assignment / declaration | Sets or initializes state with bool rt = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | bool ls = false; | Assignment / declaration | Sets or initializes state with bool ls = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | bool rs = false; | Assignment / declaration | Sets or initializes state with bool rs = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | bool back = false; | Assignment / declaration | Sets or initializes state with bool back = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | bool start = false; | Assignment / declaration | Sets or initializes state with bool start = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | bool hat_c = false; | Assignment / declaration | Sets or initializes state with bool hat_c = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | bool hat_u = false; | Assignment / declaration | Sets or initializes state with bool hat_u = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | bool hat_d = false; | Assignment / declaration | Sets or initializes state with bool hat_d = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | bool hat_l = false; | Assignment / declaration | Sets or initializes state with bool hat_l = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | bool hat_r = false; | Assignment / declaration | Sets or initializes state with bool hat_r = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | bool hat_lu = false; | Assignment / declaration | Sets or initializes state with bool hat_lu = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | bool hat_ld = false; | Assignment / declaration | Sets or initializes state with bool hat_ld = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | bool hat_ru = false; | Assignment / declaration | Sets or initializes state with bool hat_ru = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | bool hat_rd = false; | Assignment / declaration | Sets or initializes state with bool hat_rd = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | uint8_t reserved = 0; | Assignment / declaration | Sets or initializes state with uint8_t reserved = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | struct RemoteControllerStatus | Type, namespace or function declaration | Introduces struct RemoteControllerStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | RemoteControllerHealth health = | Statement / continuation | Contributes RemoteControllerHealth health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | RemoteControllerHealth::UNKNOWN; | Statement / continuation | Contributes RemoteControllerHealth::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | uint64_t now_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t now_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | uint64_t age_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t age_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | uint64_t stale_threshold_ns = | Statement / continuation | Contributes uint64_t stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | struct RemoteControllerValidationResult | Type, namespace or function declaration | Introduces struct RemoteControllerValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | bool lx_in_range = false; | Assignment / declaration | Sets or initializes state with bool lx_in_range = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 | bool ly_in_range = false; | Assignment / declaration | Sets or initializes state with bool ly_in_range = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | bool rx_in_range = false; | Assignment / declaration | Sets or initializes state with bool rx_in_range = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | bool ry_in_range = false; | Assignment / declaration | Sets or initializes state with bool ry_in_range = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | bool axes_in_range = false; | Assignment / declaration | Sets or initializes state with bool axes_in_range = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-60ff87f556f31f"></a>

#### 10.917 Booster_T2/include/booster_t2/remote_controller_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role remote controller store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/remote_controller_state.hpp](#f-cfc5ac04271a12).
- Referenced by [Booster_T2/src/core/remote_controller_store.cpp](part_081.md#f-d151038dd7d781), [Booster_T2/tests/test_remote_controller.cpp](part_084.md#f-c6b6442255fa57).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/remote_controller_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class RemoteControllerStore
   10  {
   11  public:
   12      void update(
   13          const RemoteControllerSample& sample);
   14  
   15      RemoteControllerSample snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      RemoteControllerSample sample_;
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
| 5 | #include "booster_t2/remote_controller_state.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class RemoteControllerStore | Type, namespace or function declaration | Introduces class RemoteControllerStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const RemoteControllerSample& sample); | Statement / continuation | Contributes const RemoteControllerSample& sample); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | RemoteControllerSample snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | RemoteControllerSample sample_; | Statement / continuation | Contributes RemoteControllerSample sample_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-07de86e391abf5"></a>

#### 10.918 Booster_T2/include/booster_t2/remote_controller_validator.hpp

- Package and format — · cpp · mode depends on caller. 27 lines.
- Role remote controller validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/remote_controller_state.hpp](#f-cfc5ac04271a12).
- Referenced by [Booster_T2/src/core/remote_controller_validator.cpp](part_081.md#f-4847310be9fe47), [Booster_T2/tests/test_remote_controller.cpp](part_084.md#f-c6b6442255fa57), [Booster_T2/tools/booster_remote_controller.cpp](part_088.md#f-3da2a59d5ba3dc).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/remote_controller_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct RemoteControllerValidationLimits
    8  {
    9      float minimum_axis = -1.10F;
   10      float maximum_axis = 1.10F;
   11  };
   12  
   13  class RemoteControllerValidator
   14  {
   15  public:
   16      explicit RemoteControllerValidator(
   17          const RemoteControllerValidationLimits& limits =
   18              RemoteControllerValidationLimits{});
   19  
   20      RemoteControllerValidationResult validate(
   21          const RemoteControllerSample& sample) const;
   22  
   23  private:
   24      RemoteControllerValidationLimits limits_;
   25  };
   26  
   27  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/remote_controller_state.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct RemoteControllerValidationLimits | Type, namespace or function declaration | Introduces struct RemoteControllerValidationLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | float minimum_axis = -1.10F; | Assignment / declaration | Sets or initializes state with float minimum_axis = -1.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | float maximum_axis = 1.10F; | Assignment / declaration | Sets or initializes state with float maximum_axis = 1.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class RemoteControllerValidator | Type, namespace or function declaration | Introduces class RemoteControllerValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | explicit RemoteControllerValidator( | Call, signature or argument list | Uses RemoteControllerValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RemoteControllerValidator |
| 17 | const RemoteControllerValidationLimits& limits = | Statement / continuation | Contributes const RemoteControllerValidationLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | RemoteControllerValidationLimits{}); | Statement / continuation | Contributes RemoteControllerValidationLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | RemoteControllerValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 21 | const RemoteControllerSample& sample) const; | Statement / continuation | Contributes const RemoteControllerSample& sample) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | RemoteControllerValidationLimits limits_; | Statement / continuation | Contributes RemoteControllerValidationLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5caef54e77f72b"></a>

#### 10.919 Booster_T2/include/booster_t2/replay_data.hpp

- Package and format — · cpp · mode depends on caller. 85 lines.
- Role replay data — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/replay_engine.hpp](#f-c8b1ff1acc8aa5), [Booster_T2/include/booster_t2/replay_formatter.hpp](#f-7ba2e92b1dd4f7), [Booster_T2/include/booster_t2/replay_loader.hpp](#f-eef388a89a1254), [Booster_T2/include/booster_t2/replay_validator.hpp](#f-0feb81e168fc16), [Booster_T2/src/core/replay_data.cpp](part_081.md#f-73f6910ad90619), [Booster_T2/tests/test_replay_framework.cpp](part_084.md#f-59431d32b0f419).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  #include <vector>
    6  
    7  namespace booster_t2
    8  {
    9  
   10  enum class ReplayChannel
   11  {
   12      IMU = 0,
   13      ODOMETRY,
   14      LOW_LEVEL_STATE,
   15      REMOTE_CONTROLLER,
   16      POSTURE_STATE,
   17      ARM_STATE,
   18      HEAD_STATE,
   19      BATTERY_STATE,
   20      SYSTEM_HEALTH,
   21      MODE_STATUS,
   22      KEYBOARD_TELEOP,
   23      GAMEPAD_TELEOP,
   24      LOCOMOTION_SUPERVISOR,
   25      ACTION_VALIDATION,
   26      ACTION_SEQUENCE,
   27      TRAINED_TRAJECTORY,
   28      GENERIC
   29  };
   30  
   31  
   32  struct ReplayFrame
   33  {
   34      std::uint64_t sequence = 0;
   35  
   36      std::uint64_t timestamp = 0;
   37  
   38      ReplayChannel channel =
   39          ReplayChannel::GENERIC;
   40  
   41      /*
   42       * Original Section 30 source string is preserved.
   43       */
   44      std::string source;
   45  
   46      /*
   47       * Original Section 30 JSON payload object is preserved.
   48       */
   49      std::string payload;
   50  };
   51  
   52  
   53  struct ReplayArtifact
   54  {
   55      std::string replay_file_path;
   56  
   57      /*
   58       * Optional replay metadata.
   59       * Section 30 JSONL itself does not contain session_id/robot_id.
   60       */
   61      std::string session_id;
   62  
   63      std::string robot_id;
   64  
   65      std::uint64_t timestamp_start = 0;
   66  
   67      std::uint64_t timestamp_end = 0;
   68  
   69      std::uint64_t frame_count = 0;
   70  
   71      std::vector<ReplayChannel> channels;
   72  };
   73  
   74  
   75  const char* ReplayChannelName(
   76      ReplayChannel channel
   77  );
   78  
   79  
   80  ReplayChannel ReplayChannelFromSource(
   81      const std::string& source
   82  );
   83  
   84  
   85  }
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
| 7 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | enum class ReplayChannel | Type, namespace or function declaration | Introduces enum class ReplayChannel. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | IMU = 0, | Assignment / declaration | Sets or initializes state with IMU = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | ODOMETRY, | Statement / continuation | Contributes ODOMETRY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | LOW_LEVEL_STATE, | Statement / continuation | Contributes LOW_LEVEL_STATE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | REMOTE_CONTROLLER, | Statement / continuation | Contributes REMOTE_CONTROLLER, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | POSTURE_STATE, | Statement / continuation | Contributes POSTURE_STATE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ARM_STATE, | Statement / continuation | Contributes ARM_STATE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | HEAD_STATE, | Statement / continuation | Contributes HEAD_STATE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | BATTERY_STATE, | Statement / continuation | Contributes BATTERY_STATE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | SYSTEM_HEALTH, | Statement / continuation | Contributes SYSTEM_HEALTH, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | MODE_STATUS, | Statement / continuation | Contributes MODE_STATUS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | KEYBOARD_TELEOP, | Statement / continuation | Contributes KEYBOARD_TELEOP, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | GAMEPAD_TELEOP, | Statement / continuation | Contributes GAMEPAD_TELEOP, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | LOCOMOTION_SUPERVISOR, | Statement / continuation | Contributes LOCOMOTION_SUPERVISOR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ACTION_VALIDATION, | Statement / continuation | Contributes ACTION_VALIDATION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ACTION_SEQUENCE, | Statement / continuation | Contributes ACTION_SEQUENCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | TRAINED_TRAJECTORY, | Statement / continuation | Contributes TRAINED_TRAJECTORY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | GENERIC | Statement / continuation | Contributes GENERIC to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | struct ReplayFrame | Type, namespace or function declaration | Introduces struct ReplayFrame. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | std::uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | std::uint64_t timestamp = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t timestamp = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | ReplayChannel channel = | Statement / continuation | Contributes ReplayChannel channel = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ReplayChannel::GENERIC; | Statement / continuation | Contributes ReplayChannel::GENERIC; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | * Original Section 30 source string is preserved. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | * Original Section 30 JSON payload object is preserved. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | std::string payload; | Statement / continuation | Contributes std::string payload; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | struct ReplayArtifact | Type, namespace or function declaration | Introduces struct ReplayArtifact. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | std::string replay_file_path; | Statement / continuation | Contributes std::string replay_file_path; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * Optional replay metadata. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | * Section 30 JSONL itself does not contain session_id/robot_id. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | std::string session_id; | Statement / continuation | Contributes std::string session_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | std::string robot_id; | Statement / continuation | Contributes std::string robot_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | std::uint64_t timestamp_start = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t timestamp_start = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | std::uint64_t timestamp_end = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t timestamp_end = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | std::uint64_t frame_count = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t frame_count = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::vector&lt;ReplayChannel&gt; channels; | Statement / continuation | Contributes std::vector&lt;ReplayChannel&gt; channels; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | const char* ReplayChannelName( | Call, signature or argument list | Uses ReplayChannelName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayChannelName |
| 76 | ReplayChannel channel | Statement / continuation | Contributes ReplayChannel channel to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | ReplayChannel ReplayChannelFromSource( | Call, signature or argument list | Uses ReplayChannelFromSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayChannelFromSource |
| 81 | const std::string& source | Statement / continuation | Contributes const std::string& source to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-c8b1ff1acc8aa5"></a>

#### 10.920 Booster_T2/include/booster_t2/replay_engine.hpp

- Package and format — · cpp · mode depends on caller. 61 lines.
- Role replay engine — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/replay_data.hpp](#f-5caef54e77f72b).
- Referenced by [Booster_T2/include/booster_t2/replay_formatter.hpp](#f-7ba2e92b1dd4f7), [Booster_T2/src/core/replay_engine.cpp](part_081.md#f-27e8701c5caa2b), [Booster_T2/tests/test_replay_framework.cpp](part_084.md#f-59431d32b0f419), [Booster_T2/tools/booster_replay.cpp](part_088.md#f-d64717f0d0ed85).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstddef>
    4  #include <vector>
    5  
    6  #include "booster_t2/replay_data.hpp"
    7  
    8  
    9  namespace booster_t2
   10  {
   11  
   12  
   13  enum class ReplayRuntimeState
   14  {
   15      IDLE = 0,
   16      RUNNING,
   17      FINISHED
   18  };
   19  
   20  
   21  class ReplayEngine
   22  {
   23  
   24  public:
   25  
   26      bool Load(
   27          const std::vector<ReplayFrame>& frames
   28      );
   29  
   30  
   31      bool Start();
   32  
   33  
   34      bool Stop();
   35  
   36  
   37      bool Step();
   38  
   39  
   40      const ReplayFrame* CurrentFrame() const;
   41  
   42  
   43      ReplayRuntimeState State() const;
   44  
   45  
   46      size_t CurrentIndex() const;
   47  
   48  
   49  private:
   50  
   51      std::vector<ReplayFrame> frames_;
   52  
   53      size_t current_index_ = 0;
   54  
   55      ReplayRuntimeState state_ =
   56          ReplayRuntimeState::IDLE;
   57  
   58  };
   59  
   60  
   61  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstddef&gt; | Preprocessor directive | Applies #include &lt;cstddef&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/replay_data.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_data.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | enum class ReplayRuntimeState | Type, namespace or function declaration | Introduces enum class ReplayRuntimeState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | IDLE = 0, | Assignment / declaration | Sets or initializes state with IDLE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | RUNNING, | Statement / continuation | Contributes RUNNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | FINISHED | Statement / continuation | Contributes FINISHED to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | class ReplayEngine | Type, namespace or function declaration | Introduces class ReplayEngine. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | bool Load( | Call, signature or argument list | Uses Load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Load |
| 27 | const std::vector&lt;ReplayFrame&gt;& frames | Statement / continuation | Contributes const std::vector&lt;ReplayFrame&gt;& frames to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | bool Start(); | Call, signature or argument list | Uses Start in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Start |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | bool Stop(); | Call, signature or argument list | Uses Stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Stop |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | bool Step(); | Call, signature or argument list | Uses Step in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Step |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | const ReplayFrame* CurrentFrame() const; | Call, signature or argument list | Uses CurrentFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CurrentFrame |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | ReplayRuntimeState State() const; | Call, signature or argument list | Uses State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | State |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | size_t CurrentIndex() const; | Call, signature or argument list | Uses CurrentIndex in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CurrentIndex |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | std::vector&lt;ReplayFrame&gt; frames_; | Statement / continuation | Contributes std::vector&lt;ReplayFrame&gt; frames_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | size_t current_index_ = 0; | Assignment / declaration | Sets or initializes state with size_t current_index_ = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | ReplayRuntimeState state_ = | Statement / continuation | Contributes ReplayRuntimeState state_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ReplayRuntimeState::IDLE; | Statement / continuation | Contributes ReplayRuntimeState::IDLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-7ba2e92b1dd4f7"></a>

#### 10.921 Booster_T2/include/booster_t2/replay_formatter.hpp

- Package and format — · cpp · mode depends on caller. 36 lines.
- Role replay formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/replay_data.hpp](#f-5caef54e77f72b), [Booster_T2/include/booster_t2/replay_engine.hpp](#f-c8b1ff1acc8aa5).
- Referenced by [Booster_T2/src/core/replay_formatter.cpp](part_081.md#f-5fdcd5e7027781), [Booster_T2/tests/test_replay_framework.cpp](part_084.md#f-59431d32b0f419), [Booster_T2/tools/booster_replay.cpp](part_088.md#f-d64717f0d0ed85).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/replay_data.hpp"
    6  #include "booster_t2/replay_engine.hpp"
    7  
    8  
    9  namespace booster_t2
   10  {
   11  
   12  
   13  class ReplayFormatter
   14  {
   15  
   16  public:
   17  
   18      static std::string FormatArtifact(
   19          const ReplayArtifact& artifact
   20      );
   21  
   22  
   23      static std::string FormatFrame(
   24          const ReplayFrame& frame
   25      );
   26  
   27  
   28      static std::string FormatState(
   29          ReplayRuntimeState state
   30      );
   31  
   32  
   33  };
   34  
   35  
   36  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/replay_data.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_data.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/replay_engine.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_engine.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class ReplayFormatter | Type, namespace or function declaration | Introduces class ReplayFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | static std::string FormatArtifact( | Call, signature or argument list | Uses FormatArtifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatArtifact |
| 19 | const ReplayArtifact& artifact | Statement / continuation | Contributes const ReplayArtifact& artifact to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | static std::string FormatFrame( | Call, signature or argument list | Uses FormatFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatFrame |
| 24 | const ReplayFrame& frame | Statement / continuation | Contributes const ReplayFrame& frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | static std::string FormatState( | Call, signature or argument list | Uses FormatState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatState |
| 29 | ReplayRuntimeState state | Statement / continuation | Contributes ReplayRuntimeState state to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-eef388a89a1254"></a>

#### 10.922 Booster_T2/include/booster_t2/replay_loader.hpp

- Package and format — · cpp · mode depends on caller. 45 lines.
- Role replay loader — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/replay_data.hpp](#f-5caef54e77f72b).
- Referenced by [Booster_T2/src/core/replay_loader.cpp](part_081.md#f-424089144ec3d9), [Booster_T2/tests/test_replay_framework.cpp](part_084.md#f-59431d32b0f419), [Booster_T2/tools/booster_replay.cpp](part_088.md#f-d64717f0d0ed85).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  #include <vector>
    5  
    6  #include "booster_t2/replay_data.hpp"
    7  
    8  
    9  namespace booster_t2
   10  {
   11  
   12  
   13  class ReplayLoader
   14  {
   15  
   16  public:
   17  
   18      bool Load(
   19          const std::string& file_path
   20      );
   21  
   22  
   23      bool IsLoaded() const;
   24  
   25  
   26      const ReplayArtifact& Artifact() const;
   27  
   28  
   29      const std::vector<ReplayFrame>& Frames() const;
   30  
   31  
   32  private:
   33  
   34      bool loaded_ = false;
   35  
   36  
   37      ReplayArtifact artifact_;
   38  
   39  
   40      std::vector<ReplayFrame> frames_;
   41  
   42  };
   43  
   44  
   45  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/replay_data.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_data.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class ReplayLoader | Type, namespace or function declaration | Introduces class ReplayLoader. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | bool Load( | Call, signature or argument list | Uses Load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Load |
| 19 | const std::string& file_path | Statement / continuation | Contributes const std::string& file_path to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | bool IsLoaded() const; | Call, signature or argument list | Uses IsLoaded in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IsLoaded |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | const ReplayArtifact& Artifact() const; | Call, signature or argument list | Uses Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Artifact |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | const std::vector&lt;ReplayFrame&gt;& Frames() const; | Call, signature or argument list | Uses Frames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Frames |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | bool loaded_ = false; | Assignment / declaration | Sets or initializes state with bool loaded_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | ReplayArtifact artifact_; | Statement / continuation | Contributes ReplayArtifact artifact_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | std::vector&lt;ReplayFrame&gt; frames_; | Statement / continuation | Contributes std::vector&lt;ReplayFrame&gt; frames_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0feb81e168fc16"></a>

#### 10.923 Booster_T2/include/booster_t2/replay_validator.hpp

- Package and format — · cpp · mode depends on caller. 48 lines.
- Role replay validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/replay_data.hpp](#f-5caef54e77f72b).
- Referenced by [Booster_T2/src/core/replay_validator.cpp](part_081.md#f-9df37be07dc28a), [Booster_T2/tests/test_replay_framework.cpp](part_084.md#f-59431d32b0f419), [Booster_T2/tools/booster_replay.cpp](part_088.md#f-d64717f0d0ed85).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/replay_data.hpp"
    6  
    7  
    8  namespace booster_t2
    9  {
   10  
   11  
   12  struct ReplayValidationResult
   13  {
   14      bool valid = false;
   15  
   16      std::string reason;
   17  };
   18  
   19  
   20  class ReplayValidator
   21  {
   22  
   23  public:
   24  
   25      ReplayValidationResult Validate(
   26          const ReplayArtifact& artifact,
   27          const std::vector<ReplayFrame>& frames
   28      );
   29  
   30  
   31  private:
   32  
   33      bool ValidateArtifact(
   34          const ReplayArtifact& artifact,
   35          std::string& reason
   36      );
   37  
   38  
   39      bool ValidateFrames(
   40          const std::vector<ReplayFrame>& frames,
   41          std::string& reason
   42      );
   43  
   44  
   45  };
   46  
   47  
   48  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/replay_data.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_data.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | struct ReplayValidationResult | Type, namespace or function declaration | Introduces struct ReplayValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | class ReplayValidator | Type, namespace or function declaration | Introduces class ReplayValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | ReplayValidationResult Validate( | Call, signature or argument list | Uses Validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Validate |
| 26 | const ReplayArtifact& artifact, | Statement / continuation | Contributes const ReplayArtifact& artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | const std::vector&lt;ReplayFrame&gt;& frames | Statement / continuation | Contributes const std::vector&lt;ReplayFrame&gt;& frames to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | bool ValidateArtifact( | Call, signature or argument list | Uses ValidateArtifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ValidateArtifact |
| 34 | const ReplayArtifact& artifact, | Statement / continuation | Contributes const ReplayArtifact& artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | bool ValidateFrames( | Call, signature or argument list | Uses ValidateFrames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ValidateFrames |
| 40 | const std::vector&lt;ReplayFrame&gt;& frames, | Statement / continuation | Contributes const std::vector&lt;ReplayFrame&gt;& frames, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b2972d5c3ba135"></a>

#### 10.924 Booster_T2/include/booster_t2/robot_config.hpp

- Package and format — · cpp · mode depends on caller. 18 lines.
- Role robot config — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/profile.hpp](#f-b47343b10b66b1), [Booster_T2/include/booster_t2/robot_interface.hpp](#f-757a27c6213193).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  namespace booster_t2 {
    6  
    7  struct RobotConfig
    8  {
    9      std::string network_interface;
   10      std::string robot_name;
   11  
   12      int domain_id = 0;
   13  
   14      bool enable_hardware = false;
   15      bool enable_commands = false;
   16  };
   17  
   18  }  // namespace booster_t2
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
| 7 | struct RobotConfig | Type, namespace or function declaration | Introduces struct RobotConfig. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | std::string network_interface; | Statement / continuation | Contributes std::string network_interface; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | std::string robot_name; | Statement / continuation | Contributes std::string robot_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | int domain_id = 0; | Assignment / declaration | Sets or initializes state with int domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-757a27c6213193"></a>

#### 10.925 Booster_T2/include/booster_t2/robot_interface.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role robot interface — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/robot_config.hpp](#f-b2972d5c3ba135), [Booster_T2/include/booster_t2/robot_state.hpp](#f-59f754e70455c5).
- Referenced by [Booster_T2/include/booster_t2/application.hpp](part_074.md#f-c5b00b3181e157), [Booster_T2/include/booster_t2/booster_sdk_robot.hpp](part_075.md#f-b37410d3f4cd2b), [Booster_T2/include/booster_t2/mock_robot.hpp](#f-4cd4ad8c36087e).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/robot_config.hpp"
    4  #include "booster_t2/robot_state.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  class RobotInterface
    9  {
   10  public:
   11      virtual ~RobotInterface() = default;
   12  
   13      virtual bool initialize(const RobotConfig& config) = 0;
   14  
   15      virtual bool isConnected() const = 0;
   16  
   17      virtual RobotState getState() const = 0;
   18  
   19      virtual void shutdown() = 0;
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/robot_config.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_config.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/robot_state.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | class RobotInterface | Type, namespace or function declaration | Introduces class RobotInterface. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | virtual ~RobotInterface() = default; | Assignment / declaration | Sets or initializes state with virtual ~RobotInterface() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | virtual bool initialize(const RobotConfig& config) = 0; | Assignment / declaration | Sets or initializes state with virtual bool initialize(const RobotConfig& config) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | virtual bool isConnected() const = 0; | Assignment / declaration | Sets or initializes state with virtual bool isConnected() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | virtual RobotState getState() const = 0; | Assignment / declaration | Sets or initializes state with virtual RobotState getState() const = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | virtual void shutdown() = 0; | Assignment / declaration | Sets or initializes state with virtual void shutdown() = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ad176d787fd30d"></a>

#### 10.926 Booster_T2/include/booster_t2/robot_mode_status.hpp

- Package and format — · cpp · mode depends on caller. 53 lines.
- Role robot mode status — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/mode_status_formatter.hpp](#f-cf93045ef66ce7), [Booster_T2/include/booster_t2/mode_status_provider.hpp](#f-f68860f0ea329b), [Booster_T2/include/booster_t2/mode_status_store.hpp](#f-d07188e28d3df2), [Booster_T2/src/core/robot_mode_status.cpp](part_081.md#f-2c2355056f70e4).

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
    9  enum class ModeStatusQueryState
   10  {
   11      UNKNOWN = 0,
   12      OK,
   13      NOT_CONNECTED,
   14      SERVICE_UNAVAILABLE,
   15      TIMEOUT,
   16      ERROR
   17  };
   18  
   19  const char* modeStatusQueryStateToString(
   20      ModeStatusQueryState state);
   21  
   22  struct RobotModeStatus
   23  {
   24      ModeStatusQueryState query_state =
   25          ModeStatusQueryState::UNKNOWN;
   26  
   27      /*
   28       * Raw SDK numeric values.
   29       *
   30       * We intentionally preserve the raw values so the application
   31       * does not lose information if Booster adds enum values later.
   32       */
   33  
   34      int current_mode = -1;
   35  
   36      int current_body_control = -1;
   37  
   38      std::vector<int> current_actions;
   39  
   40      bool mode_valid = false;
   41  
   42      bool status_valid = false;
   43  
   44      bool connected = false;
   45  
   46      uint64_t timestamp_ns = 0;
   47  
   48      std::string source;
   49  
   50      std::string message;
   51  };
   52  
   53  }  // namespace booster_t2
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
| 9 | enum class ModeStatusQueryState | Type, namespace or function declaration | Introduces enum class ModeStatusQueryState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | OK, | Statement / continuation | Contributes OK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | NOT_CONNECTED, | Statement / continuation | Contributes NOT_CONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | SERVICE_UNAVAILABLE, | Statement / continuation | Contributes SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | TIMEOUT, | Statement / continuation | Contributes TIMEOUT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ERROR | Statement / continuation | Contributes ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const char* modeStatusQueryStateToString( | Call, signature or argument list | Uses modeStatusQueryStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | modeStatusQueryStateToString |
| 20 | ModeStatusQueryState state); | Statement / continuation | Contributes ModeStatusQueryState state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | struct RobotModeStatus | Type, namespace or function declaration | Introduces struct RobotModeStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | ModeStatusQueryState query_state = | Statement / continuation | Contributes ModeStatusQueryState query_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ModeStatusQueryState::UNKNOWN; | Statement / continuation | Contributes ModeStatusQueryState::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * Raw SDK numeric values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | * We intentionally preserve the raw values so the application | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * does not lose information if Booster adds enum values later. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | int current_mode = -1; | Assignment / declaration | Sets or initializes state with int current_mode = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | int current_body_control = -1; | Assignment / declaration | Sets or initializes state with int current_body_control = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | std::vector&lt;int&gt; current_actions; | Statement / continuation | Contributes std::vector&lt;int&gt; current_actions; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool mode_valid = false; | Assignment / declaration | Sets or initializes state with bool mode_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | bool status_valid = false; | Assignment / declaration | Sets or initializes state with bool status_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-59f754e70455c5"></a>

#### 10.927 Booster_T2/include/booster_t2/robot_state.hpp

- Package and format — · cpp · mode depends on caller. 125 lines.
- Role robot state — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/diagnostics.hpp](part_075.md#f-40c10200704f03), [Booster_T2/include/booster_t2/robot_interface.hpp](#f-757a27c6213193), [Booster_T2/include/booster_t2/state_health.hpp](#f-de8a23f8c59e11), [Booster_T2/include/booster_t2/state_store.hpp](#f-76d7ca1632c363).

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
    9  struct ImuState
   10  {
   11      double roll = 0.0;
   12      double pitch = 0.0;
   13      double yaw = 0.0;
   14  
   15      double angular_velocity_x = 0.0;
   16      double angular_velocity_y = 0.0;
   17      double angular_velocity_z = 0.0;
   18  
   19      double linear_acceleration_x = 0.0;
   20      double linear_acceleration_y = 0.0;
   21      double linear_acceleration_z = 0.0;
   22  
   23      uint64_t timestamp_ns = 0;
   24  
   25      bool valid = false;
   26  };
   27  
   28  struct BatteryState
   29  {
   30      double percentage = 0.0;
   31      double voltage = 0.0;
   32      double current = 0.0;
   33  
   34      uint64_t timestamp_ns = 0;
   35  
   36      bool valid = false;
   37  };
   38  
   39  struct OdomState
   40  {
   41      double x = 0.0;
   42      double y = 0.0;
   43      double z = 0.0;
   44  
   45      double roll = 0.0;
   46      double pitch = 0.0;
   47      double yaw = 0.0;
   48  
   49      double vx = 0.0;
   50      double vy = 0.0;
   51      double vz = 0.0;
   52  
   53      double vroll = 0.0;
   54      double vpitch = 0.0;
   55      double vyaw = 0.0;
   56  
   57      uint64_t timestamp_ns = 0;
   58  
   59      bool valid = false;
   60  };
   61  
   62  struct JointState
   63  {
   64      std::string name;
   65  
   66      double position = 0.0;
   67      double velocity = 0.0;
   68      double effort = 0.0;
   69  
   70      double temperature = 0.0;
   71  
   72      bool valid = false;
   73  };
   74  
   75  struct FallState
   76  {
   77      bool fallen = false;
   78  
   79      std::string state = "UNKNOWN";
   80  
   81      uint64_t timestamp_ns = 0;
   82  
   83      bool valid = false;
   84  };
   85  
   86  struct RemoteControllerState
   87  {
   88      double left_x = 0.0;
   89      double left_y = 0.0;
   90  
   91      double right_x = 0.0;
   92      double right_y = 0.0;
   93  
   94      bool button_a = false;
   95      bool button_b = false;
   96      bool button_x = false;
   97      bool button_y = false;
   98  
   99      uint64_t timestamp_ns = 0;
  100  
  101      bool valid = false;
  102  };
  103  
  104  struct RobotState
  105  {
  106      bool connected = false;
  107  
  108      std::string mode = "UNKNOWN";
  109      std::string status = "OFFLINE";
  110  
  111      ImuState imu;
  112      BatteryState battery;
  113      OdomState odom;
  114  
  115      FallState fall;
  116      RemoteControllerState remote_controller;
  117  
  118      std::vector<JointState> joints;
  119  
  120      uint64_t joints_timestamp_ns = 0;
  121  
  122      uint64_t timestamp_ns = 0;
  123  };
  124  
  125  }  // namespace booster_t2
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
| 9 | struct ImuState | Type, namespace or function declaration | Introduces struct ImuState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | double roll = 0.0; | Assignment / declaration | Sets or initializes state with double roll = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | double pitch = 0.0; | Assignment / declaration | Sets or initializes state with double pitch = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | double yaw = 0.0; | Assignment / declaration | Sets or initializes state with double yaw = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | double angular_velocity_x = 0.0; | Assignment / declaration | Sets or initializes state with double angular_velocity_x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | double angular_velocity_y = 0.0; | Assignment / declaration | Sets or initializes state with double angular_velocity_y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | double angular_velocity_z = 0.0; | Assignment / declaration | Sets or initializes state with double angular_velocity_z = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | double linear_acceleration_x = 0.0; | Assignment / declaration | Sets or initializes state with double linear_acceleration_x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | double linear_acceleration_y = 0.0; | Assignment / declaration | Sets or initializes state with double linear_acceleration_y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | double linear_acceleration_z = 0.0; | Assignment / declaration | Sets or initializes state with double linear_acceleration_z = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | struct BatteryState | Type, namespace or function declaration | Introduces struct BatteryState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | double percentage = 0.0; | Assignment / declaration | Sets or initializes state with double percentage = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | double voltage = 0.0; | Assignment / declaration | Sets or initializes state with double voltage = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | double current = 0.0; | Assignment / declaration | Sets or initializes state with double current = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | struct OdomState | Type, namespace or function declaration | Introduces struct OdomState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | double x = 0.0; | Assignment / declaration | Sets or initializes state with double x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | double y = 0.0; | Assignment / declaration | Sets or initializes state with double y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | double z = 0.0; | Assignment / declaration | Sets or initializes state with double z = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | double roll = 0.0; | Assignment / declaration | Sets or initializes state with double roll = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | double pitch = 0.0; | Assignment / declaration | Sets or initializes state with double pitch = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | double yaw = 0.0; | Assignment / declaration | Sets or initializes state with double yaw = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | double vx = 0.0; | Assignment / declaration | Sets or initializes state with double vx = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | double vy = 0.0; | Assignment / declaration | Sets or initializes state with double vy = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | double vz = 0.0; | Assignment / declaration | Sets or initializes state with double vz = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | double vroll = 0.0; | Assignment / declaration | Sets or initializes state with double vroll = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | double vpitch = 0.0; | Assignment / declaration | Sets or initializes state with double vpitch = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | double vyaw = 0.0; | Assignment / declaration | Sets or initializes state with double vyaw = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | struct JointState | Type, namespace or function declaration | Introduces struct JointState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | std::string name; | Statement / continuation | Contributes std::string name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | double position = 0.0; | Assignment / declaration | Sets or initializes state with double position = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | double velocity = 0.0; | Assignment / declaration | Sets or initializes state with double velocity = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | double effort = 0.0; | Assignment / declaration | Sets or initializes state with double effort = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | double temperature = 0.0; | Assignment / declaration | Sets or initializes state with double temperature = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | struct FallState | Type, namespace or function declaration | Introduces struct FallState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | bool fallen = false; | Assignment / declaration | Sets or initializes state with bool fallen = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | std::string state = "UNKNOWN"; | Assignment / declaration | Sets or initializes state with std::string state = "UNKNOWN";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | struct RemoteControllerState | Type, namespace or function declaration | Introduces struct RemoteControllerState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 87 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | double left_x = 0.0; | Assignment / declaration | Sets or initializes state with double left_x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | double left_y = 0.0; | Assignment / declaration | Sets or initializes state with double left_y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | double right_x = 0.0; | Assignment / declaration | Sets or initializes state with double right_x = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | double right_y = 0.0; | Assignment / declaration | Sets or initializes state with double right_y = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | bool button_a = false; | Assignment / declaration | Sets or initializes state with bool button_a = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | bool button_b = false; | Assignment / declaration | Sets or initializes state with bool button_b = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | bool button_x = false; | Assignment / declaration | Sets or initializes state with bool button_x = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | bool button_y = false; | Assignment / declaration | Sets or initializes state with bool button_y = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | struct RobotState | Type, namespace or function declaration | Introduces struct RobotState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 105 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | std::string mode = "UNKNOWN"; | Assignment / declaration | Sets or initializes state with std::string mode = "UNKNOWN";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | std::string status = "OFFLINE"; | Assignment / declaration | Sets or initializes state with std::string status = "OFFLINE";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | ImuState imu; | Statement / continuation | Contributes ImuState imu; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | BatteryState battery; | Statement / continuation | Contributes BatteryState battery; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | OdomState odom; | Statement / continuation | Contributes OdomState odom; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | FallState fall; | Statement / continuation | Contributes FallState fall; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | RemoteControllerState remote_controller; | Statement / continuation | Contributes RemoteControllerState remote_controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | std::vector&lt;JointState&gt; joints; | Statement / continuation | Contributes std::vector&lt;JointState&gt; joints; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | uint64_t joints_timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t joints_timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-de8a23f8c59e11"></a>

#### 10.928 Booster_T2/include/booster_t2/state_health.hpp

- Package and format — · cpp · mode depends on caller. 53 lines.
- Role state health — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/robot_state.hpp](#f-59f754e70455c5).
- Referenced by [Booster_T2/include/booster_t2/diagnostics.hpp](part_075.md#f-40c10200704f03), [Booster_T2/include/booster_t2/health_monitor.hpp](part_075.md#f-5ff034d18536ef).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  #include "booster_t2/robot_state.hpp"
    7  
    8  namespace booster_t2 {
    9  
   10  enum class HealthStatus
   11  {
   12      UNKNOWN = 0,
   13      OK,
   14      STALE,
   15      DISCONNECTED
   16  };
   17  
   18  struct StreamHealth
   19  {
   20      HealthStatus status = HealthStatus::UNKNOWN;
   21  
   22      uint64_t age_ns = 0;
   23  
   24      bool valid = false;
   25  };
   26  
   27  struct RobotHealth
   28  {
   29      HealthStatus overall = HealthStatus::UNKNOWN;
   30  
   31      StreamHealth imu;
   32      StreamHealth battery;
   33      StreamHealth odometry;
   34      StreamHealth fall;
   35      StreamHealth remote_controller;
   36      StreamHealth joints;
   37  
   38      bool connected = false;
   39  };
   40  
   41  struct HealthThresholds
   42  {
   43      uint64_t imu_timeout_ns = 500000000ULL;
   44      uint64_t battery_timeout_ns = 5000000000ULL;
   45      uint64_t odom_timeout_ns = 1000000000ULL;
   46      uint64_t fall_timeout_ns = 1000000000ULL;
   47      uint64_t remote_timeout_ns = 1000000000ULL;
   48      uint64_t joints_timeout_ns = 1000000000ULL;
   49  };
   50  
   51  const char* toString(HealthStatus status);
   52  
   53  }  // namespace booster_t2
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
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | enum class HealthStatus | Type, namespace or function declaration | Introduces enum class HealthStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | OK, | Statement / continuation | Contributes OK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | STALE, | Statement / continuation | Contributes STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | DISCONNECTED | Statement / continuation | Contributes DISCONNECTED to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | struct StreamHealth | Type, namespace or function declaration | Introduces struct StreamHealth. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | HealthStatus status = HealthStatus::UNKNOWN; | Assignment / declaration | Sets or initializes state with HealthStatus status = HealthStatus::UNKNOWN;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | uint64_t age_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t age_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | struct RobotHealth | Type, namespace or function declaration | Introduces struct RobotHealth. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | HealthStatus overall = HealthStatus::UNKNOWN; | Assignment / declaration | Sets or initializes state with HealthStatus overall = HealthStatus::UNKNOWN;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | StreamHealth imu; | Statement / continuation | Contributes StreamHealth imu; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | StreamHealth battery; | Statement / continuation | Contributes StreamHealth battery; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | StreamHealth odometry; | Statement / continuation | Contributes StreamHealth odometry; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | StreamHealth fall; | Statement / continuation | Contributes StreamHealth fall; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | StreamHealth remote_controller; | Statement / continuation | Contributes StreamHealth remote_controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | StreamHealth joints; | Statement / continuation | Contributes StreamHealth joints; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | struct HealthThresholds | Type, namespace or function declaration | Introduces struct HealthThresholds. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | uint64_t imu_timeout_ns = 500000000ULL; | Assignment / declaration | Sets or initializes state with uint64_t imu_timeout_ns = 500000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | uint64_t battery_timeout_ns = 5000000000ULL; | Assignment / declaration | Sets or initializes state with uint64_t battery_timeout_ns = 5000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | uint64_t odom_timeout_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with uint64_t odom_timeout_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | uint64_t fall_timeout_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with uint64_t fall_timeout_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | uint64_t remote_timeout_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with uint64_t remote_timeout_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | uint64_t joints_timeout_ns = 1000000000ULL; | Assignment / declaration | Sets or initializes state with uint64_t joints_timeout_ns = 1000000000ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | const char* toString(HealthStatus status); | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-76d7ca1632c363"></a>

#### 10.929 Booster_T2/include/booster_t2/state_store.hpp

- Package and format — · cpp · mode depends on caller. 43 lines.
- Role state store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/robot_state.hpp](#f-59f754e70455c5).
- Referenced by [Booster_T2/include/booster_t2/mock_state_source.hpp](#f-82c21391adc352), [Booster_T2/src/core/state_store.cpp](part_081.md#f-10ac9316bac824), [Booster_T2/tests/test_diagnostics.cpp](part_082.md#f-f930264d5b0e58), [Booster_T2/tests/test_health_monitor.cpp](part_083.md#f-cfa60f0945fc72), [Booster_T2/tests/test_state_store.cpp](part_084.md#f-15002ff6fff87e), [Booster_T2/tools/booster_diagnostics.cpp](part_085.md#f-96a6f25f8bd78c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/robot_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class StateStore
   10  {
   11  public:
   12      void reset();
   13  
   14      void setConnected(bool connected);
   15  
   16      void setMode(const std::string& mode);
   17  
   18      void setStatus(const std::string& status);
   19  
   20      void updateImu(const ImuState& state);
   21  
   22      void updateBattery(const BatteryState& state);
   23  
   24      void updateOdometry(const OdomState& state);
   25  
   26      void updateFallState(const FallState& state);
   27  
   28      void updateRemoteController(
   29          const RemoteControllerState& state);
   30  
   31      void updateJoints(
   32          const std::vector<JointState>& joints,
   33          uint64_t timestamp_ns = 0);
   34  
   35      RobotState snapshot() const;
   36  
   37  private:
   38      mutable std::mutex mutex_;
   39  
   40      RobotState state_;
   41  };
   42  
   43  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/robot_state.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class StateStore | Type, namespace or function declaration | Introduces class StateStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void reset(); | Call, signature or argument list | Uses reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reset |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | void setConnected(bool connected); | Call, signature or argument list | Uses setConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setConnected |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | void setMode(const std::string& mode); | Call, signature or argument list | Uses setMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setMode |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | void setStatus(const std::string& status); | Call, signature or argument list | Uses setStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setStatus |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | void updateImu(const ImuState& state); | Call, signature or argument list | Uses updateImu in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | updateImu |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | void updateBattery(const BatteryState& state); | Call, signature or argument list | Uses updateBattery in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | updateBattery |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | void updateOdometry(const OdomState& state); | Call, signature or argument list | Uses updateOdometry in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | updateOdometry |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | void updateFallState(const FallState& state); | Call, signature or argument list | Uses updateFallState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | updateFallState |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | void updateRemoteController( | Call, signature or argument list | Uses updateRemoteController in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | updateRemoteController |
| 29 | const RemoteControllerState& state); | Statement / continuation | Contributes const RemoteControllerState& state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | void updateJoints( | Call, signature or argument list | Uses updateJoints in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | updateJoints |
| 32 | const std::vector&lt;JointState&gt;& joints, | Statement / continuation | Contributes const std::vector&lt;JointState&gt;& joints, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | uint64_t timestamp_ns = 0); | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | RobotState snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | RobotState state_; | Statement / continuation | Contributes RobotState state_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5aaa2cc21ecbb3"></a>

#### 10.930 Booster_T2/include/booster_t2/t2_arm_joint_map.hpp

- Package and format — · cpp · mode depends on caller. 37 lines.
- Role t2 arm joint map — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/src/core/arm_state_validator.cpp](part_077.md#f-b5e2a6b8a59aba), [Booster_T2/src/core/mock_arm_state_source.cpp](part_080.md#f-ec333bb57c2e1f).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <array>
    4  #include <cstddef>
    5  #include <string>
    6  
    7  namespace booster_t2 {
    8  
    9  struct T2ArmJointDescriptor
   10  {
   11      std::size_t index;
   12      const char* name;
   13  };
   14  
   15  constexpr std::array<T2ArmJointDescriptor, 7>
   16  kT2LeftArmJointMap{{
   17      {2, "LeftShoulderPitch"},
   18      {3, "LeftShoulderRoll"},
   19      {4, "LeftElbowPitch"},
   20      {5, "LeftElbowYaw"},
   21      {6, "LeftWristPitch"},
   22      {7, "LeftWristYaw"},
   23      {8, "LeftHandRoll"}
   24  }};
   25  
   26  constexpr std::array<T2ArmJointDescriptor, 7>
   27  kT2RightArmJointMap{{
   28      {9,  "RightShoulderPitch"},
   29      {10, "RightShoulderRoll"},
   30      {11, "RightElbowPitch"},
   31      {12, "RightElbowYaw"},
   32      {13, "RightWristPitch"},
   33      {14, "RightWristYaw"},
   34      {15, "RightHandRoll"}
   35  }};
   36  
   37  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;array&gt; | Preprocessor directive | Applies #include &lt;array&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cstddef&gt; | Preprocessor directive | Applies #include &lt;cstddef&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | struct T2ArmJointDescriptor | Type, namespace or function declaration | Introduces struct T2ArmJointDescriptor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::size_t index; | Statement / continuation | Contributes std::size_t index; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | const char* name; | Statement / continuation | Contributes const char* name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | constexpr std::array&lt;T2ArmJointDescriptor, 7&gt; | Statement / continuation | Contributes constexpr std::array&lt;T2ArmJointDescriptor, 7&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | kT2LeftArmJointMap{{ | Statement / continuation | Contributes kT2LeftArmJointMap{{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | {2, "LeftShoulderPitch"}, | Statement / continuation | Contributes {2, "LeftShoulderPitch"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | {3, "LeftShoulderRoll"}, | Statement / continuation | Contributes {3, "LeftShoulderRoll"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | {4, "LeftElbowPitch"}, | Statement / continuation | Contributes {4, "LeftElbowPitch"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | {5, "LeftElbowYaw"}, | Statement / continuation | Contributes {5, "LeftElbowYaw"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | {6, "LeftWristPitch"}, | Statement / continuation | Contributes {6, "LeftWristPitch"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | {7, "LeftWristYaw"}, | Statement / continuation | Contributes {7, "LeftWristYaw"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | {8, "LeftHandRoll"} | Statement / continuation | Contributes {8, "LeftHandRoll"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | }}; | Statement / continuation | Contributes }}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | constexpr std::array&lt;T2ArmJointDescriptor, 7&gt; | Statement / continuation | Contributes constexpr std::array&lt;T2ArmJointDescriptor, 7&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | kT2RightArmJointMap{{ | Statement / continuation | Contributes kT2RightArmJointMap{{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | {9,  "RightShoulderPitch"}, | Statement / continuation | Contributes {9, "RightShoulderPitch"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | {10, "RightShoulderRoll"}, | Statement / continuation | Contributes {10, "RightShoulderRoll"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | {11, "RightElbowPitch"}, | Statement / continuation | Contributes {11, "RightElbowPitch"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | {12, "RightElbowYaw"}, | Statement / continuation | Contributes {12, "RightElbowYaw"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | {13, "RightWristPitch"}, | Statement / continuation | Contributes {13, "RightWristPitch"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | {14, "RightWristYaw"}, | Statement / continuation | Contributes {14, "RightWristYaw"}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | {15, "RightHandRoll"} | Statement / continuation | Contributes {15, "RightHandRoll"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | }}; | Statement / continuation | Contributes }}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6fe3bc6d4eab7e"></a>

#### 10.931 Booster_T2/include/booster_t2/t2_end_effector_capabilities.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role t2 end effector capabilities — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/end_effector_capability.hpp](part_075.md#f-ec08e15863e7b3).
- Referenced by [Booster_T2/src/core/end_effector_guard.cpp](part_078.md#f-72edbfea280a05), [Booster_T2/src/core/end_effector_service.cpp](part_078.md#f-96230dfc125d72), [Booster_T2/src/core/t2_end_effector_capabilities.cpp](part_081.md#f-15ece45a19d630).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/end_effector_capability.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class T2EndEffectorCapabilities
    8  {
    9  public:
   10      EndEffectorCapability query(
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
| 7 | class T2EndEffectorCapabilities | Type, namespace or function declaration | Introduces class T2EndEffectorCapabilities. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | EndEffectorCapability query( | Call, signature or argument list | Uses query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | query |
| 11 | EndEffectorOperation operation) const; | Statement / continuation | Contributes EndEffectorOperation operation) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-fe7c642f2cbcea"></a>

#### 10.932 Booster_T2/include/booster_t2/telemetry_formatter.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role telemetry formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/telemetry_record.hpp](#f-1b2669498d6e62).
- Referenced by [Booster_T2/include/booster_t2/telemetry_logger.hpp](#f-df5a156069d95c), [Booster_T2/src/core/telemetry_formatter.cpp](part_081.md#f-b3fca72c3775c1), [Booster_T2/tests/test_telemetry_logger.cpp](part_084.md#f-f57e444d603878), [Booster_T2/tools/booster_telemetry_logger.cpp](part_088.md#f-9fac7081f876fe).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/telemetry_record.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class TelemetryFormatter
   10  {
   11  public:
   12      std::string recordToJson(
   13          const TelemetryRecord& record) const;
   14  
   15      std::string resultToJson(
   16          const TelemetryWriteResult& result) const;
   17  
   18      static std::string escapeJsonString(
   19          const std::string& input);
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/telemetry_record.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_record.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class TelemetryFormatter | Type, namespace or function declaration | Introduces class TelemetryFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string recordToJson( | Call, signature or argument list | Uses recordToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordToJson |
| 13 | const TelemetryRecord& record) const; | Statement / continuation | Contributes const TelemetryRecord& record) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string resultToJson( | Call, signature or argument list | Uses resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | resultToJson |
| 16 | const TelemetryWriteResult& result) const; | Statement / continuation | Contributes const TelemetryWriteResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | static std::string escapeJsonString( | Call, signature or argument list | Uses escapeJsonString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | escapeJsonString |
| 19 | const std::string& input); | Statement / continuation | Contributes const std::string& input); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-df5a156069d95c"></a>

#### 10.933 Booster_T2/include/booster_t2/telemetry_logger.hpp

- Package and format — · cpp · mode depends on caller. 70 lines.
- Role telemetry logger — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/telemetry_formatter.hpp](#f-fe7c642f2cbcea), [Booster_T2/include/booster_t2/telemetry_record.hpp](#f-1b2669498d6e62), [Booster_T2/include/booster_t2/telemetry_validator.hpp](#f-59705d929c9a77).
- Referenced by [Booster_T2/src/core/telemetry_logger.cpp](part_081.md#f-4c71eb1f6dbf78), [Booster_T2/tests/test_telemetry_logger.cpp](part_084.md#f-f57e444d603878), [Booster_T2/tools/booster_telemetry_logger.cpp](part_088.md#f-9fac7081f876fe).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <filesystem>
    5  #include <mutex>
    6  #include <string>
    7  
    8  #include "booster_t2/telemetry_formatter.hpp"
    9  #include "booster_t2/telemetry_record.hpp"
   10  #include "booster_t2/telemetry_validator.hpp"
   11  
   12  namespace booster_t2 {
   13  
   14  struct TelemetryLoggerConfig
   15  {
   16      std::filesystem::path path =
   17          "logs/telemetry/telemetry.jsonl";
   18  
   19      /*
   20       * 10 MiB default active file.
   21       */
   22      std::uintmax_t max_file_bytes =
   23          10ULL * 1024ULL * 1024ULL;
   24  
   25      bool flush_each_write = true;
   26  
   27      bool create_parent_directories = true;
   28  
   29      /*
   30       * Recover the highest Section 30 sequence from the active
   31       * file and the deterministic .1 rotated file.
   32       */
   33      bool continue_sequence = true;
   34  };
   35  
   36  class TelemetryLogger
   37  {
   38  public:
   39      explicit TelemetryLogger(
   40          TelemetryLoggerConfig config);
   41  
   42      TelemetryWriteResult write(
   43          const TelemetryRecordInput& input);
   44  
   45      std::uint64_t nextSequence() const;
   46  
   47  private:
   48      std::uint64_t recoverHighestSequence(
   49          const std::filesystem::path& path) const;
   50  
   51      bool ensureParentDirectory(
   52          std::string& reason) const;
   53  
   54      bool rotateIfNeeded(
   55          std::uintmax_t incoming_bytes,
   56          bool& rotated,
   57          TelemetryWriteStatus& status,
   58          std::string& reason);
   59  
   60      TelemetryLoggerConfig config_;
   61  
   62      TelemetryValidator validator_;
   63      TelemetryFormatter formatter_;
   64  
   65      mutable std::mutex mutex_;
   66  
   67      std::uint64_t next_sequence_ = 1;
   68  };
   69  
   70  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;filesystem&gt; | Preprocessor directive | Applies #include &lt;filesystem&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | #include "booster_t2/telemetry_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/telemetry_record.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_record.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "booster_t2/telemetry_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | struct TelemetryLoggerConfig | Type, namespace or function declaration | Introduces struct TelemetryLoggerConfig. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::filesystem::path path = | Statement / continuation | Contributes std::filesystem::path path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | "logs/telemetry/telemetry.jsonl"; | Statement / continuation | Contributes "logs/telemetry/telemetry.jsonl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | * 10 MiB default active file. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | std::uintmax_t max_file_bytes = | Statement / continuation | Contributes std::uintmax_t max_file_bytes = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | 10ULL * 1024ULL * 1024ULL; | Statement / continuation | Contributes 10ULL * 1024ULL * 1024ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | bool flush_each_write = true; | Assignment / declaration | Sets or initializes state with bool flush_each_write = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | bool create_parent_directories = true; | Assignment / declaration | Sets or initializes state with bool create_parent_directories = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | * Recover the highest Section 30 sequence from the active | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * file and the deterministic .1 rotated file. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | bool continue_sequence = true; | Assignment / declaration | Sets or initializes state with bool continue_sequence = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | class TelemetryLogger | Type, namespace or function declaration | Introduces class TelemetryLogger. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | explicit TelemetryLogger( | Call, signature or argument list | Uses TelemetryLogger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TelemetryLogger |
| 40 | TelemetryLoggerConfig config); | Statement / continuation | Contributes TelemetryLoggerConfig config); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | TelemetryWriteResult write( | Call, signature or argument list | Uses write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | write |
| 43 | const TelemetryRecordInput& input); | Statement / continuation | Contributes const TelemetryRecordInput& input); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | std::uint64_t nextSequence() const; | Call, signature or argument list | Uses nextSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | nextSequence |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | std::uint64_t recoverHighestSequence( | Call, signature or argument list | Uses recoverHighestSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recoverHighestSequence |
| 49 | const std::filesystem::path& path) const; | Statement / continuation | Contributes const std::filesystem::path& path) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | bool ensureParentDirectory( | Call, signature or argument list | Uses ensureParentDirectory in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ensureParentDirectory |
| 52 | std::string& reason) const; | Statement / continuation | Contributes std::string& reason) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | bool rotateIfNeeded( | Call, signature or argument list | Uses rotateIfNeeded in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rotateIfNeeded |
| 55 | std::uintmax_t incoming_bytes, | Statement / continuation | Contributes std::uintmax_t incoming_bytes, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | bool& rotated, | Statement / continuation | Contributes bool& rotated, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | TelemetryWriteStatus& status, | Statement / continuation | Contributes TelemetryWriteStatus& status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | std::string& reason); | Statement / continuation | Contributes std::string& reason); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | TelemetryLoggerConfig config_; | Statement / continuation | Contributes TelemetryLoggerConfig config_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | TelemetryValidator validator_; | Statement / continuation | Contributes TelemetryValidator validator_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | TelemetryFormatter formatter_; | Statement / continuation | Contributes TelemetryFormatter formatter_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | std::uint64_t next_sequence_ = 1; | Assignment / declaration | Sets or initializes state with std::uint64_t next_sequence_ = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1b2669498d6e62"></a>

#### 10.934 Booster_T2/include/booster_t2/telemetry_record.hpp

- Package and format — · cpp · mode depends on caller. 64 lines.
- Role telemetry record — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/telemetry_formatter.hpp](#f-fe7c642f2cbcea), [Booster_T2/include/booster_t2/telemetry_logger.hpp](#f-df5a156069d95c), [Booster_T2/include/booster_t2/telemetry_validator.hpp](#f-59705d929c9a77), [Booster_T2/src/core/telemetry_record.cpp](part_081.md#f-9deb0ebd450f22).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class TelemetryWriteStatus
    9  {
   10      SUCCESS = 0,
   11      INVALID_TIMESTAMP,
   12      EMPTY_SOURCE,
   13      INVALID_SOURCE,
   14      INVALID_PAYLOAD,
   15      RECORD_TOO_LARGE,
   16      DIRECTORY_ERROR,
   17      SIZE_QUERY_ERROR,
   18      ROTATION_ERROR,
   19      OPEN_ERROR,
   20      WRITE_ERROR
   21  };
   22  
   23  const char* telemetryWriteStatusToString(
   24      TelemetryWriteStatus status);
   25  
   26  struct TelemetryRecordInput
   27  {
   28      std::uint64_t timestamp_ns = 0;
   29  
   30      std::string source;
   31  
   32      /*
   33       * Existing source formatter JSON.
   34       *
   35       * Section 30 preserves the source schema instead of
   36       * flattening every telemetry type into one giant struct.
   37       */
   38      std::string payload_json;
   39  };
   40  
   41  struct TelemetryRecord
   42  {
   43      std::uint64_t timestamp_ns = 0;
   44      std::uint64_t sequence = 0;
   45  
   46      std::string source;
   47      std::string payload_json;
   48  };
   49  
   50  struct TelemetryWriteResult
   51  {
   52      TelemetryWriteStatus status =
   53          TelemetryWriteStatus::WRITE_ERROR;
   54  
   55      bool written = false;
   56      bool rotated = false;
   57  
   58      std::uint64_t sequence = 0;
   59  
   60      std::string path;
   61      std::string reason;
   62  };
   63  
   64  }  // namespace booster_t2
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
| 8 | enum class TelemetryWriteStatus | Type, namespace or function declaration | Introduces enum class TelemetryWriteStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | SUCCESS = 0, | Assignment / declaration | Sets or initializes state with SUCCESS = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | INVALID_TIMESTAMP, | Statement / continuation | Contributes INVALID_TIMESTAMP, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | EMPTY_SOURCE, | Statement / continuation | Contributes EMPTY_SOURCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | INVALID_SOURCE, | Statement / continuation | Contributes INVALID_SOURCE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | INVALID_PAYLOAD, | Statement / continuation | Contributes INVALID_PAYLOAD, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | RECORD_TOO_LARGE, | Statement / continuation | Contributes RECORD_TOO_LARGE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | DIRECTORY_ERROR, | Statement / continuation | Contributes DIRECTORY_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | SIZE_QUERY_ERROR, | Statement / continuation | Contributes SIZE_QUERY_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ROTATION_ERROR, | Statement / continuation | Contributes ROTATION_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | OPEN_ERROR, | Statement / continuation | Contributes OPEN_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | WRITE_ERROR | Statement / continuation | Contributes WRITE_ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const char* telemetryWriteStatusToString( | Call, signature or argument list | Uses telemetryWriteStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | telemetryWriteStatusToString |
| 24 | TelemetryWriteStatus status); | Statement / continuation | Contributes TelemetryWriteStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | struct TelemetryRecordInput | Type, namespace or function declaration | Introduces struct TelemetryRecordInput. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | std::uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | * Existing source formatter JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | * Section 30 preserves the source schema instead of | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * flattening every telemetry type into one giant struct. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | std::string payload_json; | Statement / continuation | Contributes std::string payload_json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | struct TelemetryRecord | Type, namespace or function declaration | Introduces struct TelemetryRecord. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | std::uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | std::uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | std::string payload_json; | Statement / continuation | Contributes std::string payload_json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | struct TelemetryWriteResult | Type, namespace or function declaration | Introduces struct TelemetryWriteResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 51 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | TelemetryWriteStatus status = | Statement / continuation | Contributes TelemetryWriteStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | TelemetryWriteStatus::WRITE_ERROR; | Statement / continuation | Contributes TelemetryWriteStatus::WRITE_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | bool written = false; | Assignment / declaration | Sets or initializes state with bool written = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | bool rotated = false; | Assignment / declaration | Sets or initializes state with bool rotated = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | std::uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | std::string path; | Statement / continuation | Contributes std::string path; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-59705d929c9a77"></a>

#### 10.935 Booster_T2/include/booster_t2/telemetry_validator.hpp

- Package and format — · cpp · mode depends on caller. 23 lines.
- Role telemetry validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/telemetry_record.hpp](#f-1b2669498d6e62).
- Referenced by [Booster_T2/include/booster_t2/telemetry_logger.hpp](#f-df5a156069d95c), [Booster_T2/src/core/telemetry_validator.cpp](part_081.md#f-cf11614b57a0bd).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/telemetry_record.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class TelemetryValidator
   10  {
   11  public:
   12      TelemetryWriteStatus validate(
   13          const TelemetryRecordInput& input,
   14          std::string& reason) const;
   15  
   16      static bool isValidSource(
   17          const std::string& source);
   18  
   19      static bool isJsonObject(
   20          const std::string& text);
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
| 5 | #include "booster_t2/telemetry_record.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_record.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class TelemetryValidator | Type, namespace or function declaration | Introduces class TelemetryValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | TelemetryWriteStatus validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 13 | const TelemetryRecordInput& input, | Statement / continuation | Contributes const TelemetryRecordInput& input, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | std::string& reason) const; | Statement / continuation | Contributes std::string& reason) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | static bool isValidSource( | Call, signature or argument list | Uses isValidSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isValidSource |
| 17 | const std::string& source); | Statement / continuation | Contributes const std::string& source); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | static bool isJsonObject( | Call, signature or argument list | Uses isJsonObject in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isJsonObject |
| 20 | const std::string& text); | Statement / continuation | Contributes const std::string& text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-0e12aed4a2de30"></a>

#### 10.936 Booster_T2/include/booster_t2/trained_trajectory.hpp

- Package and format — · cpp · mode depends on caller. 116 lines.
- Role trained trajectory — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/trained_trajectory_backend.hpp](#f-993d195b502723), [Booster_T2/include/booster_t2/trained_trajectory_formatter.hpp](#f-63948c141759c3), [Booster_T2/include/booster_t2/trained_trajectory_service.hpp](#f-f32a8154722a2a), [Booster_T2/include/booster_t2/trained_trajectory_validator.hpp](#f-58997e3fa1a7c3), [Booster_T2/src/core/trained_trajectory.cpp](part_081.md#f-421b142ab9c9e4).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  #include <vector>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class TrainedJointOrder
    9  {
   10      MUJOCO = 0,
   11      ISAAC_LAB = 1
   12  };
   13  
   14  struct TrainedModelParameterSet
   15  {
   16      std::vector<double> action_scale;
   17      std::vector<double> kp;
   18      std::vector<double> kd;
   19  };
   20  
   21  struct TrainedTrajectoryArtifact
   22  {
   23      std::string trajectory_file_path;
   24      std::string model_file_path;
   25  
   26      std::vector<TrainedModelParameterSet> params;
   27  
   28      TrainedJointOrder joint_order =
   29          TrainedJointOrder::MUJOCO;
   30  };
   31  
   32  enum class TrainedArtifactValidationStatus
   33  {
   34      VALID = 0,
   35  
   36      EMPTY_TRAJECTORY_PATH,
   37      EMPTY_MODEL_PATH,
   38      EMPTY_PARAMETER_SETS,
   39      EMPTY_PARAMETER_VECTOR,
   40      PARAMETER_VECTOR_SIZE_MISMATCH
   41  };
   42  
   43  struct TrainedArtifactValidationResult
   44  {
   45      TrainedArtifactValidationStatus status =
   46          TrainedArtifactValidationStatus::VALID;
   47  
   48      bool valid = true;
   49  
   50      std::string reason;
   51  };
   52  
   53  enum class TrainedRuntimeState
   54  {
   55      IDLE = 0,
   56      RUNNING,
   57      UNKNOWN
   58  };
   59  
   60  struct TrainedRuntimeStatus
   61  {
   62      bool success = false;
   63  
   64      TrainedRuntimeState state =
   65          TrainedRuntimeState::UNKNOWN;
   66  
   67      std::string trajectory_id;
   68  
   69      int rpc_code = 0;
   70  
   71      std::string reason;
   72  };
   73  
   74  enum class TrainedLifecycleStatus
   75  {
   76      SUCCESS = 0,
   77  
   78      BLOCKED_ARTIFACT,
   79      BLOCKED_ACTION_VALIDATION,
   80  
   81      BACKEND_LOAD_FAILED,
   82      BACKEND_ACTIVATE_FAILED,
   83      BACKEND_UNLOAD_FAILED,
   84      BACKEND_STATUS_FAILED
   85  };
   86  
   87  struct TrainedLifecycleResult
   88  {
   89      TrainedLifecycleStatus status =
   90          TrainedLifecycleStatus::SUCCESS;
   91  
   92      bool success = false;
   93  
   94      std::string trajectory_id;
   95  
   96      TrainedRuntimeState runtime_state =
   97          TrainedRuntimeState::UNKNOWN;
   98  
   99      int rpc_code = 0;
  100  
  101      std::string reason;
  102  };
  103  
  104  const char* trainedJointOrderToString(
  105      TrainedJointOrder order);
  106  
  107  const char* trainedArtifactValidationStatusToString(
  108      TrainedArtifactValidationStatus status);
  109  
  110  const char* trainedRuntimeStateToString(
  111      TrainedRuntimeState state);
  112  
  113  const char* trainedLifecycleStatusToString(
  114      TrainedLifecycleStatus status);
  115  
  116  }  // namespace booster_t2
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
| 8 | enum class TrainedJointOrder | Type, namespace or function declaration | Introduces enum class TrainedJointOrder. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | MUJOCO = 0, | Assignment / declaration | Sets or initializes state with MUJOCO = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | ISAAC_LAB = 1 | Assignment / declaration | Sets or initializes state with ISAAC_LAB = 1. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | struct TrainedModelParameterSet | Type, namespace or function declaration | Introduces struct TrainedModelParameterSet. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::vector&lt;double&gt; action_scale; | Statement / continuation | Contributes std::vector&lt;double&gt; action_scale; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | std::vector&lt;double&gt; kp; | Statement / continuation | Contributes std::vector&lt;double&gt; kp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | std::vector&lt;double&gt; kd; | Statement / continuation | Contributes std::vector&lt;double&gt; kd; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | struct TrainedTrajectoryArtifact | Type, namespace or function declaration | Introduces struct TrainedTrajectoryArtifact. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::string trajectory_file_path; | Statement / continuation | Contributes std::string trajectory_file_path; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | std::string model_file_path; | Statement / continuation | Contributes std::string model_file_path; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::vector&lt;TrainedModelParameterSet&gt; params; | Statement / continuation | Contributes std::vector&lt;TrainedModelParameterSet&gt; params; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | TrainedJointOrder joint_order = | Statement / continuation | Contributes TrainedJointOrder joint_order = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | TrainedJointOrder::MUJOCO; | Statement / continuation | Contributes TrainedJointOrder::MUJOCO; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | enum class TrainedArtifactValidationStatus | Type, namespace or function declaration | Introduces enum class TrainedArtifactValidationStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | VALID = 0, | Assignment / declaration | Sets or initializes state with VALID = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | EMPTY_TRAJECTORY_PATH, | Statement / continuation | Contributes EMPTY_TRAJECTORY_PATH, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | EMPTY_MODEL_PATH, | Statement / continuation | Contributes EMPTY_MODEL_PATH, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | EMPTY_PARAMETER_SETS, | Statement / continuation | Contributes EMPTY_PARAMETER_SETS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | EMPTY_PARAMETER_VECTOR, | Statement / continuation | Contributes EMPTY_PARAMETER_VECTOR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | PARAMETER_VECTOR_SIZE_MISMATCH | Statement / continuation | Contributes PARAMETER_VECTOR_SIZE_MISMATCH to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | struct TrainedArtifactValidationResult | Type, namespace or function declaration | Introduces struct TrainedArtifactValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | TrainedArtifactValidationStatus status = | Statement / continuation | Contributes TrainedArtifactValidationStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | TrainedArtifactValidationStatus::VALID; | Statement / continuation | Contributes TrainedArtifactValidationStatus::VALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | bool valid = true; | Assignment / declaration | Sets or initializes state with bool valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | enum class TrainedRuntimeState | Type, namespace or function declaration | Introduces enum class TrainedRuntimeState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | IDLE = 0, | Assignment / declaration | Sets or initializes state with IDLE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | RUNNING, | Statement / continuation | Contributes RUNNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | UNKNOWN | Statement / continuation | Contributes UNKNOWN to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | struct TrainedRuntimeStatus | Type, namespace or function declaration | Introduces struct TrainedRuntimeStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | bool success = false; | Assignment / declaration | Sets or initializes state with bool success = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | TrainedRuntimeState state = | Statement / continuation | Contributes TrainedRuntimeState state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | TrainedRuntimeState::UNKNOWN; | Statement / continuation | Contributes TrainedRuntimeState::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | std::string trajectory_id; | Statement / continuation | Contributes std::string trajectory_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | int rpc_code = 0; | Assignment / declaration | Sets or initializes state with int rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | enum class TrainedLifecycleStatus | Type, namespace or function declaration | Introduces enum class TrainedLifecycleStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | SUCCESS = 0, | Assignment / declaration | Sets or initializes state with SUCCESS = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | BLOCKED_ARTIFACT, | Statement / continuation | Contributes BLOCKED_ARTIFACT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | BLOCKED_ACTION_VALIDATION, | Statement / continuation | Contributes BLOCKED_ACTION_VALIDATION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | BACKEND_LOAD_FAILED, | Statement / continuation | Contributes BACKEND_LOAD_FAILED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | BACKEND_ACTIVATE_FAILED, | Statement / continuation | Contributes BACKEND_ACTIVATE_FAILED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | BACKEND_UNLOAD_FAILED, | Statement / continuation | Contributes BACKEND_UNLOAD_FAILED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | BACKEND_STATUS_FAILED | Statement / continuation | Contributes BACKEND_STATUS_FAILED to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | struct TrainedLifecycleResult | Type, namespace or function declaration | Introduces struct TrainedLifecycleResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | TrainedLifecycleStatus status = | Statement / continuation | Contributes TrainedLifecycleStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | TrainedLifecycleStatus::SUCCESS; | Statement / continuation | Contributes TrainedLifecycleStatus::SUCCESS; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | bool success = false; | Assignment / declaration | Sets or initializes state with bool success = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | std::string trajectory_id; | Statement / continuation | Contributes std::string trajectory_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | TrainedRuntimeState runtime_state = | Statement / continuation | Contributes TrainedRuntimeState runtime_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | TrainedRuntimeState::UNKNOWN; | Statement / continuation | Contributes TrainedRuntimeState::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | int rpc_code = 0; | Assignment / declaration | Sets or initializes state with int rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | const char* trainedJointOrderToString( | Call, signature or argument list | Uses trainedJointOrderToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedJointOrderToString |
| 105 | TrainedJointOrder order); | Statement / continuation | Contributes TrainedJointOrder order); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | const char* trainedArtifactValidationStatusToString( | Call, signature or argument list | Uses trainedArtifactValidationStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedArtifactValidationStatusToString |
| 108 | TrainedArtifactValidationStatus status); | Statement / continuation | Contributes TrainedArtifactValidationStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | const char* trainedRuntimeStateToString( | Call, signature or argument list | Uses trainedRuntimeStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedRuntimeStateToString |
| 111 | TrainedRuntimeState state); | Statement / continuation | Contributes TrainedRuntimeState state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | const char* trainedLifecycleStatusToString( | Call, signature or argument list | Uses trainedLifecycleStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | trainedLifecycleStatusToString |
| 114 | TrainedLifecycleStatus status); | Statement / continuation | Contributes TrainedLifecycleStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-993d195b502723"></a>

#### 10.937 Booster_T2/include/booster_t2/trained_trajectory_backend.hpp

- Package and format — · cpp · mode depends on caller. 27 lines.
- Role trained trajectory backend — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/trained_trajectory.hpp](#f-0e12aed4a2de30).
- Referenced by [Booster_T2/include/booster_t2/mock_trained_trajectory_backend.hpp](#f-73d7ed11f6fd4a), [Booster_T2/include/booster_t2/trained_trajectory_service.hpp](#f-f32a8154722a2a).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/trained_trajectory.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class TrainedTrajectoryBackend
   10  {
   11  public:
   12      virtual ~TrainedTrajectoryBackend() = default;
   13  
   14      virtual int load(
   15          const TrainedTrajectoryArtifact& artifact,
   16          std::string& trajectory_id) = 0;
   17  
   18      virtual int activate(
   19          const std::string& trajectory_id) = 0;
   20  
   21      virtual int unload(
   22          const std::string& trajectory_id) = 0;
   23  
   24      virtual TrainedRuntimeStatus getStatus() = 0;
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
| 5 | #include "booster_t2/trained_trajectory.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class TrainedTrajectoryBackend | Type, namespace or function declaration | Introduces class TrainedTrajectoryBackend. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | virtual ~TrainedTrajectoryBackend() = default; | Assignment / declaration | Sets or initializes state with virtual ~TrainedTrajectoryBackend() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | virtual int load( | Call, signature or argument list | Uses load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | load |
| 15 | const TrainedTrajectoryArtifact& artifact, | Statement / continuation | Contributes const TrainedTrajectoryArtifact& artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | std::string& trajectory_id) = 0; | Assignment / declaration | Sets or initializes state with std::string& trajectory_id) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | virtual int activate( | Call, signature or argument list | Uses activate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | activate |
| 19 | const std::string& trajectory_id) = 0; | Assignment / declaration | Sets or initializes state with const std::string& trajectory_id) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | virtual int unload( | Call, signature or argument list | Uses unload in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | unload |
| 22 | const std::string& trajectory_id) = 0; | Assignment / declaration | Sets or initializes state with const std::string& trajectory_id) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | virtual TrainedRuntimeStatus getStatus() = 0; | Assignment / declaration | Sets or initializes state with virtual TrainedRuntimeStatus getStatus() = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-63948c141759c3"></a>

#### 10.938 Booster_T2/include/booster_t2/trained_trajectory_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role trained trajectory formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/trained_trajectory.hpp](#f-0e12aed4a2de30).
- Referenced by [Booster_T2/src/core/trained_trajectory_formatter.cpp](part_081.md#f-c156b5d6f5afdb), [Booster_T2/tests/test_trained_trajectory.cpp](part_084.md#f-c8e61350ae109c), [Booster_T2/tools/booster_trained_trajectory.cpp](part_088.md#f-60992e28f9d529).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/trained_trajectory.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class TrainedTrajectoryFormatter
   10  {
   11  public:
   12      std::string artifactToJson(
   13          const TrainedTrajectoryArtifact& artifact) const;
   14  
   15      std::string resultToJson(
   16          const TrainedLifecycleResult& result) const;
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
| 5 | #include "booster_t2/trained_trajectory.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class TrainedTrajectoryFormatter | Type, namespace or function declaration | Introduces class TrainedTrajectoryFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string artifactToJson( | Call, signature or argument list | Uses artifactToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | artifactToJson |
| 13 | const TrainedTrajectoryArtifact& artifact) const; | Statement / continuation | Contributes const TrainedTrajectoryArtifact& artifact) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string resultToJson( | Call, signature or argument list | Uses resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | resultToJson |
| 16 | const TrainedLifecycleResult& result) const; | Statement / continuation | Contributes const TrainedLifecycleResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f32a8154722a2a"></a>

#### 10.939 Booster_T2/include/booster_t2/trained_trajectory_service.hpp

- Package and format — · cpp · mode depends on caller. 33 lines.
- Role trained trajectory service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_validation.hpp](part_074.md#f-722ed5f88799e0), [Booster_T2/include/booster_t2/trained_trajectory.hpp](#f-0e12aed4a2de30), [Booster_T2/include/booster_t2/trained_trajectory_backend.hpp](#f-993d195b502723).
- Referenced by [Booster_T2/src/core/trained_trajectory_service.cpp](part_081.md#f-f261731a0d9d13), [Booster_T2/tests/test_trained_trajectory.cpp](part_084.md#f-c8e61350ae109c), [Booster_T2/tools/booster_trained_trajectory.cpp](part_088.md#f-60992e28f9d529).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/action_validation.hpp"
    6  #include "booster_t2/trained_trajectory.hpp"
    7  #include "booster_t2/trained_trajectory_backend.hpp"
    8  
    9  namespace booster_t2 {
   10  
   11  class TrainedTrajectoryService
   12  {
   13  public:
   14      TrainedLifecycleResult load(
   15          const TrainedTrajectoryArtifact& artifact,
   16          const ActionValidationRequest& base_request,
   17          TrainedTrajectoryBackend& backend) const;
   18  
   19      TrainedLifecycleResult activate(
   20          const std::string& trajectory_id,
   21          const ActionValidationRequest& base_request,
   22          TrainedTrajectoryBackend& backend) const;
   23  
   24      TrainedLifecycleResult unload(
   25          const std::string& trajectory_id,
   26          const ActionValidationRequest& base_request,
   27          TrainedTrajectoryBackend& backend) const;
   28  
   29      TrainedLifecycleResult status(
   30          TrainedTrajectoryBackend& backend) const;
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
| 5 | #include "booster_t2/action_validation.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/trained_trajectory.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/trained_trajectory_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | class TrainedTrajectoryService | Type, namespace or function declaration | Introduces class TrainedTrajectoryService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | TrainedLifecycleResult load( | Call, signature or argument list | Uses load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | load |
| 15 | const TrainedTrajectoryArtifact& artifact, | Statement / continuation | Contributes const TrainedTrajectoryArtifact& artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | const ActionValidationRequest& base_request, | Statement / continuation | Contributes const ActionValidationRequest& base_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | TrainedTrajectoryBackend& backend) const; | Statement / continuation | Contributes TrainedTrajectoryBackend& backend) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | TrainedLifecycleResult activate( | Call, signature or argument list | Uses activate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | activate |
| 20 | const std::string& trajectory_id, | Statement / continuation | Contributes const std::string& trajectory_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | const ActionValidationRequest& base_request, | Statement / continuation | Contributes const ActionValidationRequest& base_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | TrainedTrajectoryBackend& backend) const; | Statement / continuation | Contributes TrainedTrajectoryBackend& backend) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | TrainedLifecycleResult unload( | Call, signature or argument list | Uses unload in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | unload |
| 25 | const std::string& trajectory_id, | Statement / continuation | Contributes const std::string& trajectory_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | const ActionValidationRequest& base_request, | Statement / continuation | Contributes const ActionValidationRequest& base_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | TrainedTrajectoryBackend& backend) const; | Statement / continuation | Contributes TrainedTrajectoryBackend& backend) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | TrainedLifecycleResult status( | Call, signature or argument list | Uses status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status |
| 30 | TrainedTrajectoryBackend& backend) const; | Statement / continuation | Contributes TrainedTrajectoryBackend& backend) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-58997e3fa1a7c3"></a>

#### 10.940 Booster_T2/include/booster_t2/trained_trajectory_validator.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role trained trajectory validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/trained_trajectory.hpp](#f-0e12aed4a2de30).
- Referenced by [Booster_T2/src/core/trained_trajectory_service.cpp](part_081.md#f-f261731a0d9d13), [Booster_T2/src/core/trained_trajectory_validator.cpp](part_081.md#f-c091e9e181454a), [Booster_T2/tests/test_trained_trajectory.cpp](part_084.md#f-c8e61350ae109c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/trained_trajectory.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class TrainedTrajectoryValidator
    8  {
    9  public:
   10      TrainedArtifactValidationResult validate(
   11          const TrainedTrajectoryArtifact& artifact) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/trained_trajectory.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class TrainedTrajectoryValidator | Type, namespace or function declaration | Introduces class TrainedTrajectoryValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | TrainedArtifactValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 11 | const TrainedTrajectoryArtifact& artifact) const; | Statement / continuation | Contributes const TrainedTrajectoryArtifact& artifact) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-110e960b625a08"></a>

#### 10.941 Booster_T2/include/booster_t2/turning_motion.hpp

- Package and format — · cpp · mode depends on caller. 72 lines.
- Role turning motion — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/mock_turning_motion_controller.hpp](#f-064b641d3534a4), [Booster_T2/include/booster_t2/turning_motion_formatter.hpp](#f-32c94ebe3360d3), [Booster_T2/include/booster_t2/turning_motion_gate.hpp](#f-7d86f5cc113118), [Booster_T2/include/booster_t2/turning_motion_service.hpp](#f-da2fdfcdf496f0), [Booster_T2/include/booster_t2/turning_motion_store.hpp](#f-d68e8180013dfb), [Booster_T2/include/booster_t2/turning_motion_validator.hpp](#f-d48d51a1c1b7e2), [Booster_T2/src/core/turning_motion.cpp](part_081.md#f-980318b6caa6b6).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  
    6  namespace booster_t2 {
    7  
    8  enum class TurningDirection
    9  {
   10      STOP = 0,
   11      LEFT,
   12      RIGHT
   13  };
   14  
   15  enum class TurningMotionStatus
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
   26  const char* turningDirectionToString(
   27      TurningDirection direction);
   28  
   29  const char* turningMotionStatusToString(
   30      TurningMotionStatus status);
   31  
   32  struct TurningMotionRequest
   33  {
   34      TurningDirection direction =
   35          TurningDirection::STOP;
   36  
   37      float yaw_rate_rad_s = 0.0F;
   38  
   39      uint32_t duration_ms = 0;
   40  
   41      bool enable_hardware = false;
   42      bool enable_commands = false;
   43      bool explicit_execute = false;
   44  };
   45  
   46  struct TurningMotionResult
   47  {
   48      TurningDirection direction =
   49          TurningDirection::STOP;
   50  
   51      TurningMotionStatus status =
   52          TurningMotionStatus::UNKNOWN;
   53  
   54      bool command_authorized = false;
   55      bool command_sent = false;
   56      bool stop_sent = false;
   57  
   58      float requested_yaw_rate_rad_s = 0.0F;
   59      float commanded_vyaw_rad_s = 0.0F;
   60  
   61      uint32_t duration_ms = 0;
   62  
   63      int32_t walking_mode_rpc_code = -1;
   64      int32_t move_rpc_code = -1;
   65      int32_t stop_rpc_code = -1;
   66      int32_t prepare_mode_rpc_code = -1;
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
| 8 | enum class TurningDirection | Type, namespace or function declaration | Introduces enum class TurningDirection. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | STOP = 0, | Assignment / declaration | Sets or initializes state with STOP = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | LEFT, | Statement / continuation | Contributes LEFT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | RIGHT | Statement / continuation | Contributes RIGHT to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | enum class TurningMotionStatus | Type, namespace or function declaration | Introduces enum class TurningMotionStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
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
| 26 | const char* turningDirectionToString( | Call, signature or argument list | Uses turningDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | turningDirectionToString |
| 27 | TurningDirection direction); | Statement / continuation | Contributes TurningDirection direction); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | const char* turningMotionStatusToString( | Call, signature or argument list | Uses turningMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | turningMotionStatusToString |
| 30 | TurningMotionStatus status); | Statement / continuation | Contributes TurningMotionStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | struct TurningMotionRequest | Type, namespace or function declaration | Introduces struct TurningMotionRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | TurningDirection direction = | Statement / continuation | Contributes TurningDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | TurningDirection::STOP; | Statement / continuation | Contributes TurningDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | float yaw_rate_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with float yaw_rate_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | bool enable_hardware = false; | Assignment / declaration | Sets or initializes state with bool enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | bool enable_commands = false; | Assignment / declaration | Sets or initializes state with bool enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | struct TurningMotionResult | Type, namespace or function declaration | Introduces struct TurningMotionResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | TurningDirection direction = | Statement / continuation | Contributes TurningDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | TurningDirection::STOP; | Statement / continuation | Contributes TurningDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | TurningMotionStatus status = | Statement / continuation | Contributes TurningMotionStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | TurningMotionStatus::UNKNOWN; | Statement / continuation | Contributes TurningMotionStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | bool command_authorized = false; | Assignment / declaration | Sets or initializes state with bool command_authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | bool command_sent = false; | Assignment / declaration | Sets or initializes state with bool command_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | bool stop_sent = false; | Assignment / declaration | Sets or initializes state with bool stop_sent = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | float requested_yaw_rate_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with float requested_yaw_rate_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | float commanded_vyaw_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with float commanded_vyaw_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | uint32_t duration_ms = 0; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | int32_t walking_mode_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t walking_mode_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | int32_t move_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t move_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | int32_t stop_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t stop_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | int32_t prepare_mode_rpc_code = -1; | Assignment / declaration | Sets or initializes state with int32_t prepare_mode_rpc_code = -1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::string backend; | Statement / continuation | Contributes std::string backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-32c94ebe3360d3"></a>

#### 10.942 Booster_T2/include/booster_t2/turning_motion_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role turning motion formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/turning_motion.hpp](#f-110e960b625a08).
- Referenced by [Booster_T2/src/core/turning_motion_formatter.cpp](part_082.md#f-2925cb2398052c), [Booster_T2/tests/test_turning_motion.cpp](part_084.md#f-e272997bbda49a), [Booster_T2/tools/booster_turning_motion.cpp](part_088.md#f-b5379cd1fb4b91).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/turning_motion.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class TurningMotionFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const TurningMotionResult& result) const;
   14  
   15      std::string toJson(
   16          const TurningMotionResult& result) const;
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
| 5 | #include "booster_t2/turning_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class TurningMotionFormatter | Type, namespace or function declaration | Introduces class TurningMotionFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const TurningMotionResult& result) const; | Statement / continuation | Contributes const TurningMotionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const TurningMotionResult& result) const; | Statement / continuation | Contributes const TurningMotionResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7d86f5cc113118"></a>

#### 10.943 Booster_T2/include/booster_t2/turning_motion_gate.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role turning motion gate — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/turning_motion.hpp](#f-110e960b625a08).
- Referenced by [Booster_T2/src/core/mock_turning_motion_controller.cpp](part_080.md#f-2586eeab4ebdb2), [Booster_T2/src/core/turning_motion_gate.cpp](part_082.md#f-78089ce2e64656).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/turning_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class TurningMotionGate
    8  {
    9  public:
   10      bool authorized(
   11          const TurningMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/turning_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class TurningMotionGate | Type, namespace or function declaration | Introduces class TurningMotionGate. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | bool authorized( | Call, signature or argument list | Uses authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | authorized |
| 11 | const TurningMotionRequest& request) const; | Statement / continuation | Contributes const TurningMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-da2fdfcdf496f0"></a>

#### 10.944 Booster_T2/include/booster_t2/turning_motion_service.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role turning motion service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/turning_motion.hpp](#f-110e960b625a08).
- Referenced by [Booster_T2/src/core/turning_motion_service.cpp](part_082.md#f-9c7976cff60984), [Booster_T2/tests/test_turning_motion.cpp](part_084.md#f-e272997bbda49a), [Booster_T2/tools/booster_turning_motion.cpp](part_088.md#f-b5379cd1fb4b91).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/turning_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class TurningMotionService
    8  {
    9  public:
   10      TurningMotionResult executeMock(
   11          const TurningMotionRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/turning_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class TurningMotionService | Type, namespace or function declaration | Introduces class TurningMotionService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | TurningMotionResult executeMock( | Call, signature or argument list | Uses executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executeMock |
| 11 | const TurningMotionRequest& request) const; | Statement / continuation | Contributes const TurningMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d68e8180013dfb"></a>

#### 10.945 Booster_T2/include/booster_t2/turning_motion_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role turning motion store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/turning_motion.hpp](#f-110e960b625a08).
- Referenced by [Booster_T2/src/core/turning_motion_store.cpp](part_082.md#f-244e748974eb8a), [Booster_T2/tests/test_turning_motion.cpp](part_084.md#f-e272997bbda49a).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/turning_motion.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class TurningMotionStore
   10  {
   11  public:
   12      void update(
   13          const TurningMotionResult& result);
   14  
   15      TurningMotionResult snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      TurningMotionResult result_;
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
| 5 | #include "booster_t2/turning_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class TurningMotionStore | Type, namespace or function declaration | Introduces class TurningMotionStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const TurningMotionResult& result); | Statement / continuation | Contributes const TurningMotionResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | TurningMotionResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | TurningMotionResult result_; | Statement / continuation | Contributes TurningMotionResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d48d51a1c1b7e2"></a>

#### 10.946 Booster_T2/include/booster_t2/turning_motion_validator.hpp

- Package and format — · cpp · mode depends on caller. 43 lines.
- Role turning motion validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/turning_motion.hpp](#f-110e960b625a08).
- Referenced by [Booster_T2/src/core/mock_turning_motion_controller.cpp](part_080.md#f-2586eeab4ebdb2), [Booster_T2/src/core/turning_motion_validator.cpp](part_082.md#f-bbce9f6c44dec1), [Booster_T2/tests/test_speed_limits.cpp](part_084.md#f-bd28e99dc7b4d1).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/turning_motion.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  struct TurningMotionValidationLimits
    8  {
    9      /*
   10       * Development-test values only.
   11       * NOT Booster T2 physical limits.
   12       */
   13      float max_test_yaw_rate_rad_s = 1.00F;
   14  
   15      uint32_t max_test_duration_ms = 3000;
   16  };
   17  
   18  struct TurningMotionValidationResult
   19  {
   20      bool direction_valid = false;
   21      bool yaw_rate_valid = false;
   22      bool duration_valid = false;
   23  
   24      bool overall_valid = false;
   25  
   26      std::string message;
   27  };
   28  
   29  class TurningMotionValidator
   30  {
   31  public:
   32      explicit TurningMotionValidator(
   33          const TurningMotionValidationLimits& limits =
   34              TurningMotionValidationLimits{});
   35  
   36      TurningMotionValidationResult validate(
   37          const TurningMotionRequest& request) const;
   38  
   39  private:
   40      TurningMotionValidationLimits limits_;
   41  };
   42  
   43  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/turning_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | struct TurningMotionValidationLimits | Type, namespace or function declaration | Introduces struct TurningMotionValidationLimits. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * Development-test values only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * NOT Booster T2 physical limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | float max_test_yaw_rate_rad_s = 1.00F; | Assignment / declaration | Sets or initializes state with float max_test_yaw_rate_rad_s = 1.00F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | uint32_t max_test_duration_ms = 3000; | Assignment / declaration | Sets or initializes state with uint32_t max_test_duration_ms = 3000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | struct TurningMotionValidationResult | Type, namespace or function declaration | Introduces struct TurningMotionValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | bool direction_valid = false; | Assignment / declaration | Sets or initializes state with bool direction_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | bool yaw_rate_valid = false; | Assignment / declaration | Sets or initializes state with bool yaw_rate_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | bool duration_valid = false; | Assignment / declaration | Sets or initializes state with bool duration_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | bool overall_valid = false; | Assignment / declaration | Sets or initializes state with bool overall_valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | class TurningMotionValidator | Type, namespace or function declaration | Introduces class TurningMotionValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | explicit TurningMotionValidator( | Call, signature or argument list | Uses TurningMotionValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionValidator |
| 33 | const TurningMotionValidationLimits& limits = | Statement / continuation | Contributes const TurningMotionValidationLimits& limits = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | TurningMotionValidationLimits{}); | Statement / continuation | Contributes TurningMotionValidationLimits{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | TurningMotionValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 37 | const TurningMotionRequest& request) const; | Statement / continuation | Contributes const TurningMotionRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | TurningMotionValidationLimits limits_; | Statement / continuation | Contributes TurningMotionValidationLimits limits_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |


### Source group logs

<a id="f-1df79e6cb3e206"></a>

#### 10.947 Booster_T2/logs/.gitkeep

- Package and format — · text · mode depends on caller. 0 lines.
- Role .gitkeep — project input, artifact or reference.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |


### Source group python

<a id="f-ad7f854e0d4992"></a>

#### 10.948 Booster_T2/python/booster_t2_actions/__init__.py

- Package and format — · python · mode depends on caller. 72 lines.
- Role Booster T2 application-level action interface (Stage 17)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/python/booster_t2_actions/backends.py](#f-e4a0b962cdc94f), [Booster_T2/python/booster_t2_actions/catalog.py](#f-a59af477ce8769), [Booster_T2/python/booster_t2_actions/lifecycle.py](#f-1865fd5ba0c67d), [Booster_T2/python/booster_t2_actions/port.py](part_077.md#f-646a5ce40e335d), [Booster_T2/python/booster_t2_actions/rpc_backend.py](part_077.md#f-7157800e38d463).
- Referenced by No incoming static filename match.
- Definitions create_port L47.

**Original source with line numbers**

```python
    1  """Booster T2 application-level action interface (Stage 17).
    2  
    3  The one authority through which software may request the robot's EXISTING
    4  built-in high-level actions (``BoosterActionPort``): an allowlist of approved
    5  actions (``catalog``), a deterministic simulation backend, an unavailable
    6  backend, and the hardware backend for the robot's own locomotion RPC service.
    7  No gait, balance, joint or motor control exists here.
    8  
    9  Importing this package imports neither ROS 2 nor any Booster SDK module.
   10  """
   11  
   12  from __future__ import annotations
   13  
   14  from typing import Callable, Optional
   15  
   16  from booster_t2_actions.backends import (
   17      ActionBackend,
   18      BackendUnavailable,
   19      BackendUpdate,
   20      MockActionBackend,
   21      Scenario,
   22      UnavailableBackend,
   23  )
   24  from booster_t2_actions.catalog import APPROVED, ActionSpec, Hazard
   25  from booster_t2_actions.lifecycle import TERMINAL, TRANSITIONS, ActionState, InvalidTransition, check_transition
   26  from booster_t2_actions.port import (
   27      ActionBusy,
   28      ActionEvent,
   29      ActionInterfaceUnavailable,
   30      ActionNotApproved,
   31      ActionPortError,
   32      ActionProtected,
   33      ActionRecord,
   34      BoosterActionPort,
   35      CancelNotSupported,
   36      PhysicalExecutionDisabled,
   37      PortFacts,
   38      RequestIdConflict,
   39  )
   40  from booster_t2_actions.rpc_backend import RosRpcActionBackend, RpcCall
   41  
   42  HARDWARE_NOT_CONFIGURED = (
   43      "no Booster RPC service is configured for this process"
   44  )
   45  
   46  
   47  def create_port(
   48      *,
   49      simulation: Optional[ActionBackend] = None,
   50      rpc_call: Optional[RpcCall] = None,
   51      clock: Optional[Callable[[], float]] = None,
   52      physical_enabled: bool = False,
   53  ) -> BoosterActionPort:
   54      """The port as a host process uses it: simulation available, the hardware
   55      adapter installed but unconfigured unless ``rpc_call`` is given, and
   56      physical execution enabled only with an explicit switch and an RPC transport."""
   57      kwargs = {} if clock is None else {"clock": clock}
   58      return BoosterActionPort(
   59          simulation=simulation if simulation is not None else MockActionBackend(),
   60          hardware=RosRpcActionBackend(rpc_call, unavailable=HARDWARE_NOT_CONFIGURED),
   61          physical_enabled=physical_enabled and rpc_call is not None,
   62          **kwargs,
   63      )
   64  
   65  
   66  __all__ = [
   67      "APPROVED", "TERMINAL", "TRANSITIONS", "ActionBackend", "ActionBusy", "ActionEvent", "ActionInterfaceUnavailable",
   68      "ActionNotApproved", "ActionPortError", "ActionProtected", "ActionRecord", "ActionSpec", "ActionState",
   69      "BackendUnavailable", "BackendUpdate", "BoosterActionPort", "CancelNotSupported", "Hazard", "InvalidTransition",
   70      "MockActionBackend", "PhysicalExecutionDisabled", "PortFacts", "RequestIdConflict", "RosRpcActionBackend",
   71      "RpcCall", "Scenario", "UnavailableBackend", "check_transition", "create_port",
   72  ]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 application-level action interface (Stage 17). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The one authority through which software may request the robot's EXISTING | Statement / continuation | Contributes The one authority through which software may request the robot's EXISTING to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | built-in high-level actions (``BoosterActionPort``): an allowlist of approved | Statement / continuation | Contributes built-in high-level actions (``BoosterActionPort``): an allowlist of approved to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | actions (``catalog``), a deterministic simulation backend, an unavailable | Statement / continuation | Contributes actions (``catalog``), a deterministic simulation backend, an unavailable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | backend, and the hardware backend for the robot's own locomotion RPC service. | Statement / continuation | Contributes backend, and the hardware backend for the robot's own locomotion RPC service. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | No gait, balance, joint or motor control exists here. | Statement / continuation | Contributes No gait, balance, joint or motor control exists here. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | Importing this package imports neither ROS 2 nor any Booster SDK module. | Statement / continuation | Contributes Importing this package imports neither ROS 2 nor any Booster SDK module. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from typing import Callable, Optional | Python import | from typing import Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from booster_t2_actions.backends import ( | Python import | from booster_t2_actions.backends import ActionBackend, BackendUnavailable, BackendUpdate, MockActionBackend, Scenario, UnavailableBackend | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | ActionBackend, | Statement / continuation | Contributes ActionBackend, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | BackendUnavailable, | Statement / continuation | Contributes BackendUnavailable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | BackendUpdate, | Statement / continuation | Contributes BackendUpdate, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | MockActionBackend, | Statement / continuation | Contributes MockActionBackend, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | Scenario, | Statement / continuation | Contributes Scenario, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | UnavailableBackend, | Statement / continuation | Contributes UnavailableBackend, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | from booster_t2_actions.catalog import APPROVED, ActionSpec, Hazard | Python import | from booster_t2_actions.catalog import APPROVED, ActionSpec, Hazard | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from booster_t2_actions.lifecycle import TERMINAL, TRANSITIONS, ActionState, InvalidTransition, check_transition | Python import | from booster_t2_actions.lifecycle import TERMINAL, TRANSITIONS, ActionState, InvalidTransition, check_transition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from booster_t2_actions.port import ( | Python import | from booster_t2_actions.port import ActionBusy, ActionEvent, ActionInterfaceUnavailable, ActionNotApproved, ActionPortError, ActionProtected, ActionRecord, BoosterActionPort,… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | ActionBusy, | Statement / continuation | Contributes ActionBusy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ActionEvent, | Statement / continuation | Contributes ActionEvent, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ActionInterfaceUnavailable, | Statement / continuation | Contributes ActionInterfaceUnavailable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ActionNotApproved, | Statement / continuation | Contributes ActionNotApproved, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ActionPortError, | Statement / continuation | Contributes ActionPortError, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ActionProtected, | Statement / continuation | Contributes ActionProtected, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ActionRecord, | Statement / continuation | Contributes ActionRecord, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | BoosterActionPort, | Statement / continuation | Contributes BoosterActionPort, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | CancelNotSupported, | Statement / continuation | Contributes CancelNotSupported, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | PhysicalExecutionDisabled, | Statement / continuation | Contributes PhysicalExecutionDisabled, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | PortFacts, | Statement / continuation | Contributes PortFacts, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | RequestIdConflict, | Statement / continuation | Contributes RequestIdConflict, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | from booster_t2_actions.rpc_backend import RosRpcActionBackend, RpcCall | Python import | from booster_t2_actions.rpc_backend import RosRpcActionBackend, RpcCall | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | HARDWARE_NOT_CONFIGURED = ( | Assignment / annotation | Updates HARDWARE_NOT_CONFIGURED from 'no Booster RPC service is configured for this process'. | Evaluated in module / file scope; state changes may affect later calls. | HARDWARE_NOT_CONFIGURED |
| 43 | "no Booster RPC service is configured for this process" | Statement / continuation | Contributes "no Booster RPC service is configured for this process" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | def create_port( | Function definition | Binds create_port with arguments *, simulation: Optional[ActionBackend]=None, rpc_call: Optional[RpcCall]=None, clock: Optional[Callable[[], float]]=None, physica… . | Defines the callable during module or class initialization; body runs on invocation. | create_port |
| 48 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 49 | simulation: Optional[ActionBackend] = None, | Statement / continuation | Contributes simulation: Optional[ActionBackend] = None, to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 50 | rpc_call: Optional[RpcCall] = None, | Statement / continuation | Contributes rpc_call: Optional[RpcCall] = None, to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 51 | clock: Optional[Callable[[], float]] = None, | Statement / continuation | Contributes clock: Optional[Callable[[], float]] = None, to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 52 | physical_enabled: bool = False, | Statement / continuation | Contributes physical_enabled: bool = False, to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 53 | ) -&gt; BoosterActionPort: | Statement / continuation | Contributes ) -&gt; BoosterActionPort: to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 54 | """The port as a host process uses it: simulation available, the hardware | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 55 | adapter installed but unconfigured unless ``rpc_call`` is given, and | Statement / continuation | Contributes adapter installed but unconfigured unless ``rpc_call`` is given, and to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 56 | physical execution enabled only with an explicit switch and an RPC transport.""" | Statement / continuation | Contributes physical execution enabled only with an explicit switch and an RPC transport.""" to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 57 | kwargs = {} if clock is None else {"clock": clock} | Assignment / annotation | Updates kwargs from {} if clock is None else {'clock': clock}. | Evaluated in create_port; state changes may affect later calls. | kwargs |
| 58 | return BoosterActionPort( | Return | Exits with BoosterActionPort(simulation=simulation if simulation is not None else MockActionBackend(), hardware=RosRpcActionBackend(rpc_call, unavailable=H…. | Control and any result return to the caller. | Caller |
| 59 | simulation=simulation if simulation is not None else MockActionBackend(), | Function or method call | Applies MockActionBackend to the configured arguments. | Runs when create_port reaches the expression. | MockActionBackend |
| 60 | hardware=RosRpcActionBackend(rpc_call, unavailable=HARDWARE_NOT_CONFIGURED), | Function or method call | Applies RosRpcActionBackend to rpc_call. | Runs when create_port reaches the expression. | RosRpcActionBackend |
| 61 | physical_enabled=physical_enabled and rpc_call is not None, | Statement / continuation | Contributes physical_enabled=physical_enabled and rpc_call is not None, to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 62 | **kwargs, | Statement / continuation | Contributes **kwargs, to the surrounding expression, declaration or configuration. | Interpreted in create_port; effects depend on adjacent lines. | Enclosing construct |
| 63 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | __all__ = [ | Assignment / annotation | Updates __all__ from ['APPROVED', 'TERMINAL', 'TRANSITIONS', 'ActionBackend', 'ActionBusy', 'ActionEvent', 'ActionInterfaceUnavailable', 'ActionNotApproved', 'ActionPortError', 'Ac…. | Evaluated in module / file scope; state changes may affect later calls. | __all__ |
| 67 | "APPROVED", "TERMINAL", "TRANSITIONS", "ActionBackend", "ActionBusy", "ActionEvent", "ActionInterfaceUnavailable", | Statement / continuation | Contributes "APPROVED", "TERMINAL", "TRANSITIONS", "ActionBackend", "ActionBusy", "ActionEvent", "ActionInterfaceUnavailable", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "ActionNotApproved", "ActionPortError", "ActionProtected", "ActionRecord", "ActionSpec", "ActionState", | Statement / continuation | Contributes "ActionNotApproved", "ActionPortError", "ActionProtected", "ActionRecord", "ActionSpec", "ActionState", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "BackendUnavailable", "BackendUpdate", "BoosterActionPort", "CancelNotSupported", "Hazard", "InvalidTransition", | Statement / continuation | Contributes "BackendUnavailable", "BackendUpdate", "BoosterActionPort", "CancelNotSupported", "Hazard", "InvalidTransition", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | "MockActionBackend", "PhysicalExecutionDisabled", "PortFacts", "RequestIdConflict", "RosRpcActionBackend", | Statement / continuation | Contributes "MockActionBackend", "PhysicalExecutionDisabled", "PortFacts", "RequestIdConflict", "RosRpcActionBackend", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | "RpcCall", "Scenario", "UnavailableBackend", "check_transition", "create_port", | Statement / continuation | Contributes "RpcCall", "Scenario", "UnavailableBackend", "check_transition", "create_port", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e4a0b962cdc94f"></a>

#### 10.949 Booster_T2/python/booster_t2_actions/backends.py

- Package and format — · python · mode depends on caller. 170 lines.
- Role Action backends behind the Booster action port (Stage 17)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/python/booster_t2_actions/catalog.py](#f-a59af477ce8769), [Booster_T2/python/booster_t2_actions/lifecycle.py](#f-1865fd5ba0c67d).
- Referenced by [Booster_T2/python/booster_t2_actions/__init__.py](#f-ad7f854e0d4992), [Booster_T2/python/booster_t2_actions/port.py](part_077.md#f-646a5ce40e335d), [Booster_T2/python/booster_t2_actions/rpc_backend.py](part_077.md#f-7157800e38d463).
- Definitions BackendUpdate L26, BackendUnavailable L33, ActionBackend L37, UnavailableBackend L50, Scenario L68, _Run L101, MockActionBackend L107, unavailable_reason L41, start L45, drain L47, __init__ L55, unavailable_reason L58, start L61, drain L64, __init__ L117, unavailable_reason L128, inject L133, start L138, drain L167.

**Original source with line numbers**

```python
    1  """Action backends behind the Booster action port (Stage 17).
    2  
    3  A backend turns one approved action into backend reports. It is the only
    4  part that would touch the robot, and the hardware one does so only through
    5  the robot's own high-level RPC service (``rpc_backend.py``).
    6  
    7      start(request_id, spec, now) -> BackendUpdate          first report (or BackendUnavailable)
    8      drain(now) -> [(request_id, BackendUpdate, at)]         later reports with their time, in order
    9  
   10  ``MockActionBackend`` simulates the lifecycle deterministically: reports are
   11  scheduled on the caller's clock and released by ``drain(now)``; nothing
   12  sleeps and nothing runs in the background.
   13  """
   14  
   15  from __future__ import annotations
   16  
   17  from dataclasses import dataclass, field
   18  from enum import Enum
   19  from typing import Optional, Protocol, Union
   20  
   21  from booster_t2_actions.catalog import ActionSpec
   22  from booster_t2_actions.lifecycle import ActionState
   23  
   24  
   25  @dataclass(frozen=True)
   26  class BackendUpdate:
   27      state: ActionState
   28      reason: str
   29      # Robot RPC status code, when the report comes from the robot.
   30      code: Optional[int] = None
   31  
   32  
   33  class BackendUnavailable(RuntimeError):
   34      """The backend cannot take a request now; nothing was sent."""
   35  
   36  
   37  class ActionBackend(Protocol):
   38      # "simulation" | "hardware" | "none"
   39      kind: str
   40  
   41      def unavailable_reason(self) -> Optional[str]:
   42          """Why the backend cannot take requests now, or None."""
   43          ...
   44  
   45      def start(self, request_id: str, spec: ActionSpec, now: float) -> BackendUpdate: ...
   46  
   47      def drain(self, now: float) -> list[tuple[str, BackendUpdate, float]]: ...
   48  
   49  
   50  class UnavailableBackend:
   51      """No backend bound: every request is refused before anything is sent."""
   52  
   53      kind = "none"
   54  
   55      def __init__(self, reason: str) -> None:
   56          self._reason = reason
   57  
   58      def unavailable_reason(self) -> Optional[str]:
   59          return self._reason
   60  
   61      def start(self, request_id: str, spec: ActionSpec, now: float) -> BackendUpdate:
   62          raise BackendUnavailable(self._reason)
   63  
   64      def drain(self, now: float) -> list[tuple[str, BackendUpdate, float]]:
   65          return []
   66  
   67  
   68  class Scenario(str, Enum):
   69      """Simulated behaviour of one request."""
   70  
   71      # RUNNING, then COMPLETED after the action's simulated duration.
   72      SUCCESS = "success"
   73      # COMPLETED at once.
   74      IMMEDIATE = "immediate"
   75      # REJECTED by the robot (state transition failed, RPC 502).
   76      REJECT = "reject"
   77      # RUNNING, then FAILED after the simulated duration.
   78      FAIL = "fail"
   79      # RUNNING and never reports again (the port's execution timeout applies).
   80      HANG = "hang"
   81      # No response to the request: outcome unknown (RPC timeout, 100).
   82      NO_RESPONSE = "no_response"
   83      # RUNNING, then contact is lost half way: outcome unknown.
   84      CONTACT_LOST = "contact_lost"
   85      # The backend cannot take requests (nothing sent).
   86      UNAVAILABLE = "unavailable"
   87      # The backend raises an unexpected error while starting.
   88      ERROR = "error"
   89      # RUNNING, then an impossible report (back to ACCEPTED).
   90      MALFORMED = "malformed"
   91      # RUNNING, then COMPLETED reported twice.
   92      DUPLICATE_RESULT = "duplicate_result"
   93      # RUNNING, then COMPLETED only after the execution timeout.
   94      LATE_RESULT = "late_result"
   95  
   96  
   97  ScenarioChoice = Union[Scenario, str]
   98  
   99  
  100  @dataclass
  101  class _Run:
  102      spec: ActionSpec
  103      scenario: Scenario
  104      events: list[tuple[float, str, BackendUpdate]] = field(default_factory=list)
  105  
  106  
  107  class MockActionBackend:
  108      """Deterministic simulation of the Booster action service.
  109  
  110      ``scenario`` applies to every action unless ``per_action`` names one.
  111      ``starts`` records every request that reached the backend (to prove that
  112      duplicates and refused requests never do).
  113      """
  114  
  115      kind = "simulation"
  116  
  117      def __init__(
  118          self,
  119          scenario: ScenarioChoice = Scenario.SUCCESS,
  120          per_action: Optional[dict[str, ScenarioChoice]] = None,
  121      ) -> None:
  122          self.scenario = Scenario(scenario)
  123          self.per_action = {k: Scenario(v) for k, v in (per_action or {}).items()}
  124          self.starts: list[tuple[str, str]] = []
  125          self._events: list[tuple[float, int, str, BackendUpdate]] = []
  126          self._order = 0
  127  
  128      def unavailable_reason(self) -> Optional[str]:
  129          if self.scenario == Scenario.UNAVAILABLE:
  130              return "simulated action service unavailable"
  131          return None
  132  
  133      def inject(self, request_id: str, at: float, update: BackendUpdate) -> None:
  134          """Schedule an arbitrary report (stale or foreign responses in tests)."""
  135          self._order += 1
  136          self._events.append((at, self._order, request_id, update))
  137  
  138      def start(self, request_id: str, spec: ActionSpec, now: float) -> BackendUpdate:
  139          scenario = self.per_action.get(spec.action_id, self.scenario)
  140          if scenario == Scenario.UNAVAILABLE:
  141              raise BackendUnavailable("simulated action service unavailable")
  142          self.starts.append((request_id, spec.action_id))
  143          if scenario == Scenario.ERROR:
  144              raise RuntimeError("simulated backend error")
  145          d = spec.simulated_duration_s
  146          running = BackendUpdate(ActionState.RUNNING, f"simulated {spec.label} running")
  147          done = BackendUpdate(ActionState.COMPLETED, f"simulated {spec.label} completed")
  148          if scenario == Scenario.IMMEDIATE:
  149              return done
  150          if scenario == Scenario.REJECT:
  151              return BackendUpdate(ActionState.REJECTED, "robot refused: StateTransitionFailed (502)", 502)
  152          if scenario == Scenario.NO_RESPONSE:
  153              return BackendUpdate(ActionState.UNCONFIRMED, "no response from the action service: outcome unknown", 100)
  154          later: list[tuple[float, BackendUpdate]] = {
  155              Scenario.SUCCESS: [(now + d, done)],
  156              Scenario.FAIL: [(now + d, BackendUpdate(ActionState.FAILED, f"simulated {spec.label} failed"))],
  157              Scenario.HANG: [],
  158              Scenario.CONTACT_LOST: [(now + d / 2, BackendUpdate(ActionState.UNCONFIRMED, "contact lost: outcome unknown"))],
  159              Scenario.MALFORMED: [(now + d, BackendUpdate(ActionState.ACCEPTED, "malformed report"))],
  160              Scenario.DUPLICATE_RESULT: [(now + d, done), (now + d, done)],
  161              Scenario.LATE_RESULT: [(now + spec.timeout_s + 1.0, done)],
  162          }[scenario]
  163          for at, update in later:
  164              self.inject(request_id, at, update)
  165          return running
  166  
  167      def drain(self, now: float) -> list[tuple[str, BackendUpdate, float]]:
  168          due = sorted((e for e in self._events if e[0] <= now), key=lambda e: (e[0], e[1]))
  169          self._events = [e for e in self._events if e[0] > now]
  170          return [(request_id, update, at) for at, _, request_id, update in due]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Action backends behind the Booster action port (Stage 17). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | A backend turns one approved action into backend reports. It is the only | Statement / continuation | Contributes A backend turns one approved action into backend reports. It is the only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | part that would touch the robot, and the hardware one does so only through | Statement / continuation | Contributes part that would touch the robot, and the hardware one does so only through to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | the robot's own high-level RPC service (``rpc_backend.py``). | Statement / continuation | Contributes the robot's own high-level RPC service (``rpc_backend.py``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | start(request_id, spec, now) -&gt; BackendUpdate          first report (or BackendUnavailable) | Statement / continuation | Contributes start(request_id, spec, now) -&gt; BackendUpdate first report (or BackendUnavailable) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | drain(now) -&gt; [(request_id, BackendUpdate, at)]         later reports with their time, in order | Statement / continuation | Contributes drain(now) -&gt; [(request_id, BackendUpdate, at)] later reports with their time, in order to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | ``MockActionBackend`` simulates the lifecycle deterministically: reports are | Statement / continuation | Contributes ``MockActionBackend`` simulates the lifecycle deterministically: reports are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | scheduled on the caller's clock and released by ``drain(now)``; nothing | Statement / continuation | Contributes scheduled on the caller's clock and released by ``drain(now)``; nothing to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | sleeps and nothing runs in the background. | Statement / continuation | Contributes sleeps and nothing runs in the background. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from typing import Optional, Protocol, Union | Python import | from typing import Optional, Protocol, Union | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from booster_t2_actions.catalog import ActionSpec | Python import | from booster_t2_actions.catalog import ActionSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from booster_t2_actions.lifecycle import ActionState | Python import | from booster_t2_actions.lifecycle import ActionState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 26 | class BackendUpdate: | Class definition | Binds BackendUpdate with bases object. | Class body is evaluated when the definition is reached. | BackendUpdate |
| 27 | state: ActionState | Assignment / annotation | Updates state from (annotation only). | Evaluated in BackendUpdate; state changes may affect later calls. | state |
| 28 | reason: str | Assignment / annotation | Updates reason from (annotation only). | Evaluated in BackendUpdate; state changes may affect later calls. | reason |
| 29 | # Robot RPC status code, when the report comes from the robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | code: Optional[int] = None | Assignment / annotation | Updates code from None. | Evaluated in BackendUpdate; state changes may affect later calls. | code |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | class BackendUnavailable(RuntimeError): | Class definition | Binds BackendUnavailable with bases RuntimeError. | Class body is evaluated when the definition is reached. | BackendUnavailable |
| 34 | """The backend cannot take a request now; nothing was sent.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | class ActionBackend(Protocol): | Class definition | Binds ActionBackend with bases Protocol. | Class body is evaluated when the definition is reached. | ActionBackend |
| 38 | # "simulation" \| "hardware" \| "none" | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | kind: str | Assignment / annotation | Updates kind from (annotation only). | Evaluated in ActionBackend; state changes may affect later calls. | kind |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def unavailable_reason(self) -&gt; Optional[str]: | Function definition | Binds unavailable_reason with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | unavailable_reason |
| 42 | """Why the backend cannot take requests now, or None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 43 | ... | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def start(self, request_id: str, spec: ActionSpec, now: float) -&gt; BackendUpdate: ... | Function definition | Binds start with arguments self, request_id: str, spec: ActionSpec, now: float . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | def drain(self, now: float) -&gt; list[tuple[str, BackendUpdate, float]]: ... | Function definition | Binds drain with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | drain |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | class UnavailableBackend: | Class definition | Binds UnavailableBackend with bases object. | Class body is evaluated when the definition is reached. | UnavailableBackend |
| 51 | """No backend bound: every request is refused before anything is sent.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | kind = "none" | Assignment / annotation | Updates kind from 'none'. | Evaluated in UnavailableBackend; state changes may affect later calls. | kind |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | def __init__(self, reason: str) -&gt; None: | Function definition | Binds __init__ with arguments self, reason: str . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 56 | self._reason = reason | Assignment / annotation | Updates self._reason from reason. | Evaluated in UnavailableBackend.__init__; state changes may affect later calls. | self._reason |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def unavailable_reason(self) -&gt; Optional[str]: | Function definition | Binds unavailable_reason with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | unavailable_reason |
| 59 | return self._reason | Return | Exits with self._reason. | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def start(self, request_id: str, spec: ActionSpec, now: float) -&gt; BackendUpdate: | Function definition | Binds start with arguments self, request_id: str, spec: ActionSpec, now: float . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 62 | raise BackendUnavailable(self._reason) | Exception | Raises BackendUnavailable(self._reason). | Unwinds until a compatible handler catches it. | Exception handlers |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def drain(self, now: float) -&gt; list[tuple[str, BackendUpdate, float]]: | Function definition | Binds drain with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | drain |
| 65 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | class Scenario(str, Enum): | Class definition | Binds Scenario with bases str, Enum. | Class body is evaluated when the definition is reached. | Scenario |
| 69 | """Simulated behaviour of one request.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # RUNNING, then COMPLETED after the action's simulated duration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | SUCCESS = "success" | Assignment / annotation | Updates SUCCESS from 'success'. | Evaluated in Scenario; state changes may affect later calls. | SUCCESS |
| 73 | # COMPLETED at once. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | IMMEDIATE = "immediate" | Assignment / annotation | Updates IMMEDIATE from 'immediate'. | Evaluated in Scenario; state changes may affect later calls. | IMMEDIATE |
| 75 | # REJECTED by the robot (state transition failed, RPC 502). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | REJECT = "reject" | Assignment / annotation | Updates REJECT from 'reject'. | Evaluated in Scenario; state changes may affect later calls. | REJECT |
| 77 | # RUNNING, then FAILED after the simulated duration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | FAIL = "fail" | Assignment / annotation | Updates FAIL from 'fail'. | Evaluated in Scenario; state changes may affect later calls. | FAIL |
| 79 | # RUNNING and never reports again (the port's execution timeout applies). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | HANG = "hang" | Assignment / annotation | Updates HANG from 'hang'. | Evaluated in Scenario; state changes may affect later calls. | HANG |
| 81 | # No response to the request: outcome unknown (RPC timeout, 100). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | NO_RESPONSE = "no_response" | Assignment / annotation | Updates NO_RESPONSE from 'no_response'. | Evaluated in Scenario; state changes may affect later calls. | NO_RESPONSE |
| 83 | # RUNNING, then contact is lost half way: outcome unknown. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | CONTACT_LOST = "contact_lost" | Assignment / annotation | Updates CONTACT_LOST from 'contact_lost'. | Evaluated in Scenario; state changes may affect later calls. | CONTACT_LOST |
| 85 | # The backend cannot take requests (nothing sent). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | UNAVAILABLE = "unavailable" | Assignment / annotation | Updates UNAVAILABLE from 'unavailable'. | Evaluated in Scenario; state changes may affect later calls. | UNAVAILABLE |
| 87 | # The backend raises an unexpected error while starting. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | ERROR = "error" | Assignment / annotation | Updates ERROR from 'error'. | Evaluated in Scenario; state changes may affect later calls. | ERROR |
| 89 | # RUNNING, then an impossible report (back to ACCEPTED). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | MALFORMED = "malformed" | Assignment / annotation | Updates MALFORMED from 'malformed'. | Evaluated in Scenario; state changes may affect later calls. | MALFORMED |
| 91 | # RUNNING, then COMPLETED reported twice. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | DUPLICATE_RESULT = "duplicate_result" | Assignment / annotation | Updates DUPLICATE_RESULT from 'duplicate_result'. | Evaluated in Scenario; state changes may affect later calls. | DUPLICATE_RESULT |
| 93 | # RUNNING, then COMPLETED only after the execution timeout. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | LATE_RESULT = "late_result" | Assignment / annotation | Updates LATE_RESULT from 'late_result'. | Evaluated in Scenario; state changes may affect later calls. | LATE_RESULT |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | ScenarioChoice = Union[Scenario, str] | Assignment / annotation | Updates ScenarioChoice from Union[Scenario, str]. | Evaluated in module / file scope; state changes may affect later calls. | ScenarioChoice |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | class _Run: | Class definition | Binds _Run with bases object. | Class body is evaluated when the definition is reached. | _Run |
| 102 | spec: ActionSpec | Assignment / annotation | Updates spec from (annotation only). | Evaluated in _Run; state changes may affect later calls. | spec |
| 103 | scenario: Scenario | Assignment / annotation | Updates scenario from (annotation only). | Evaluated in _Run; state changes may affect later calls. | scenario |
| 104 | events: list[tuple[float, str, BackendUpdate]] = field(default_factory=list) | Assignment / annotation | Updates events from field(default_factory=list). | Evaluated in _Run; state changes may affect later calls. | events |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | class MockActionBackend: | Class definition | Binds MockActionBackend with bases object. | Class body is evaluated when the definition is reached. | MockActionBackend |
| 108 | """Deterministic simulation of the Booster action service. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | ``scenario`` applies to every action unless ``per_action`` names one. | Statement / continuation | Contributes ``scenario`` applies to every action unless ``per_action`` names one. to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend; effects depend on adjacent lines. | Enclosing construct |
| 111 | ``starts`` records every request that reached the backend (to prove that | Statement / continuation | Contributes ``starts`` records every request that reached the backend (to prove that to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend; effects depend on adjacent lines. | Enclosing construct |
| 112 | duplicates and refused requests never do). | Statement / continuation | Contributes duplicates and refused requests never do). to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend; effects depend on adjacent lines. | Enclosing construct |
| 113 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | kind = "simulation" | Assignment / annotation | Updates kind from 'simulation'. | Evaluated in MockActionBackend; state changes may affect later calls. | kind |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | def __init__( | Function definition | Binds __init__ with arguments self, scenario: ScenarioChoice=Scenario.SUCCESS, per_action: Optional[dict[str, ScenarioChoice]]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 118 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.__init__; effects depend on adjacent lines. | Enclosing construct |
| 119 | scenario: ScenarioChoice = Scenario.SUCCESS, | Statement / continuation | Contributes scenario: ScenarioChoice = Scenario.SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.__init__; effects depend on adjacent lines. | Enclosing construct |
| 120 | per_action: Optional[dict[str, ScenarioChoice]] = None, | Statement / continuation | Contributes per_action: Optional[dict[str, ScenarioChoice]] = None, to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.__init__; effects depend on adjacent lines. | Enclosing construct |
| 121 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.__init__; effects depend on adjacent lines. | Enclosing construct |
| 122 | self.scenario = Scenario(scenario) | Assignment / annotation | Updates self.scenario from Scenario(scenario). | Evaluated in MockActionBackend.__init__; state changes may affect later calls. | self.scenario |
| 123 | self.per_action = {k: Scenario(v) for k, v in (per_action or {}).items()} | Assignment / annotation | Updates self.per_action from {k: Scenario(v) for k, v in (per_action or {}).items()}. | Evaluated in MockActionBackend.__init__; state changes may affect later calls. | self.per_action |
| 124 | self.starts: list[tuple[str, str]] = [] | Assignment / annotation | Updates self.starts from []. | Evaluated in MockActionBackend.__init__; state changes may affect later calls. | self.starts |
| 125 | self._events: list[tuple[float, int, str, BackendUpdate]] = [] | Assignment / annotation | Updates self._events from []. | Evaluated in MockActionBackend.__init__; state changes may affect later calls. | self._events |
| 126 | self._order = 0 | Assignment / annotation | Updates self._order from 0. | Evaluated in MockActionBackend.__init__; state changes may affect later calls. | self._order |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | def unavailable_reason(self) -&gt; Optional[str]: | Function definition | Binds unavailable_reason with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | unavailable_reason |
| 129 | if self.scenario == Scenario.UNAVAILABLE: | Conditional | Checks self.scenario == Scenario.UNAVAILABLE. | Only the matching branch executes in MockActionBackend.unavailable_reason. | Branch body |
| 130 | return "simulated action service unavailable" | Return | Exits with 'simulated action service unavailable'. | Control and any result return to the caller. | Caller |
| 131 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def inject(self, request_id: str, at: float, update: BackendUpdate) -&gt; None: | Function definition | Binds inject with arguments self, request_id: str, at: float, update: BackendUpdate . | Defines the callable during module or class initialization; body runs on invocation. | inject |
| 134 | """Schedule an arbitrary report (stale or foreign responses in tests).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 135 | self._order += 1 | Assignment / annotation | Updates self._order from 1. | Evaluated in MockActionBackend.inject; state changes may affect later calls. | self._order |
| 136 | self._events.append((at, self._order, request_id, update)) | Function or method call | Applies self._events.append to (at, self._order, request_id, update). | Runs when MockActionBackend.inject reaches the expression. | self._events.append |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def start(self, request_id: str, spec: ActionSpec, now: float) -&gt; BackendUpdate: | Function definition | Binds start with arguments self, request_id: str, spec: ActionSpec, now: float . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 139 | scenario = self.per_action.get(spec.action_id, self.scenario) | Assignment / annotation | Updates scenario from self.per_action.get(spec.action_id, self.scenario). | Evaluated in MockActionBackend.start; state changes may affect later calls. | scenario |
| 140 | if scenario == Scenario.UNAVAILABLE: | Conditional | Checks scenario == Scenario.UNAVAILABLE. | Only the matching branch executes in MockActionBackend.start. | Branch body |
| 141 | raise BackendUnavailable("simulated action service unavailable") | Exception | Raises BackendUnavailable('simulated action service unavailable'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 142 | self.starts.append((request_id, spec.action_id)) | Function or method call | Applies self.starts.append to (request_id, spec.action_id). | Runs when MockActionBackend.start reaches the expression. | self.starts.append |
| 143 | if scenario == Scenario.ERROR: | Conditional | Checks scenario == Scenario.ERROR. | Only the matching branch executes in MockActionBackend.start. | Branch body |
| 144 | raise RuntimeError("simulated backend error") | Exception | Raises RuntimeError('simulated backend error'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 145 | d = spec.simulated_duration_s | Assignment / annotation | Updates d from spec.simulated_duration_s. | Evaluated in MockActionBackend.start; state changes may affect later calls. | d |
| 146 | running = BackendUpdate(ActionState.RUNNING, f"simulated {spec.label} running") | Assignment / annotation | Updates running from BackendUpdate(ActionState.RUNNING, f'simulated {spec.label} running'). | Evaluated in MockActionBackend.start; state changes may affect later calls. | running |
| 147 | done = BackendUpdate(ActionState.COMPLETED, f"simulated {spec.label} completed") | Assignment / annotation | Updates done from BackendUpdate(ActionState.COMPLETED, f'simulated {spec.label} completed'). | Evaluated in MockActionBackend.start; state changes may affect later calls. | done |
| 148 | if scenario == Scenario.IMMEDIATE: | Conditional | Checks scenario == Scenario.IMMEDIATE. | Only the matching branch executes in MockActionBackend.start. | Branch body |
| 149 | return done | Return | Exits with done. | Control and any result return to the caller. | Caller |
| 150 | if scenario == Scenario.REJECT: | Conditional | Checks scenario == Scenario.REJECT. | Only the matching branch executes in MockActionBackend.start. | Branch body |
| 151 | return BackendUpdate(ActionState.REJECTED, "robot refused: StateTransitionFailed (502)", 502) | Return | Exits with BackendUpdate(ActionState.REJECTED, 'robot refused: StateTransitionFailed (502)', 502). | Control and any result return to the caller. | Caller |
| 152 | if scenario == Scenario.NO_RESPONSE: | Conditional | Checks scenario == Scenario.NO_RESPONSE. | Only the matching branch executes in MockActionBackend.start. | Branch body |
| 153 | return BackendUpdate(ActionState.UNCONFIRMED, "no response from the action service: outcome unknown", 100) | Return | Exits with BackendUpdate(ActionState.UNCONFIRMED, 'no response from the action service: outcome unknown', 100). | Control and any result return to the caller. | Caller |
| 154 | later: list[tuple[float, BackendUpdate]] = { | Assignment / annotation | Updates later from {Scenario.SUCCESS: [(now + d, done)], Scenario.FAIL: [(now + d, BackendUpdate(ActionState.FAILED, f'simulated {spec.label} failed'))], Scenario.HANG: [], Scena…. | Evaluated in MockActionBackend.start; state changes may affect later calls. | later |
| 155 | Scenario.SUCCESS: [(now + d, done)], | Statement / continuation | Contributes Scenario.SUCCESS: [(now + d, done)], to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.start; effects depend on adjacent lines. | Enclosing construct |
| 156 | Scenario.FAIL: [(now + d, BackendUpdate(ActionState.FAILED, f"simulated {spec.label} failed"))], | Function or method call | Applies BackendUpdate to ActionState.FAILED, f'simulated {spec.label} failed'. | Runs when MockActionBackend.start reaches the expression. | BackendUpdate |
| 157 | Scenario.HANG: [], | Statement / continuation | Contributes Scenario.HANG: [], to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.start; effects depend on adjacent lines. | Enclosing construct |
| 158 | Scenario.CONTACT_LOST: [(now + d / 2, BackendUpdate(ActionState.UNCONFIRMED, "contact lost: outcome unknown"))], | Function or method call | Applies BackendUpdate to ActionState.UNCONFIRMED, 'contact lost: outcome unknown'. | Runs when MockActionBackend.start reaches the expression. | BackendUpdate |
| 159 | Scenario.MALFORMED: [(now + d, BackendUpdate(ActionState.ACCEPTED, "malformed report"))], | Function or method call | Applies BackendUpdate to ActionState.ACCEPTED, 'malformed report'. | Runs when MockActionBackend.start reaches the expression. | BackendUpdate |
| 160 | Scenario.DUPLICATE_RESULT: [(now + d, done), (now + d, done)], | Statement / continuation | Contributes Scenario.DUPLICATE_RESULT: [(now + d, done), (now + d, done)], to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.start; effects depend on adjacent lines. | Enclosing construct |
| 161 | Scenario.LATE_RESULT: [(now + spec.timeout_s + 1.0, done)], | Statement / continuation | Contributes Scenario.LATE_RESULT: [(now + spec.timeout_s + 1.0, done)], to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.start; effects depend on adjacent lines. | Enclosing construct |
| 162 | }[scenario] | Statement / continuation | Contributes }[scenario] to the surrounding expression, declaration or configuration. | Interpreted in MockActionBackend.start; effects depend on adjacent lines. | Enclosing construct |
| 163 | for at, update in later: | Iteration | Binds (at, update) for members of later. | Repeats the enclosed operations in MockActionBackend.start. | Loop body |
| 164 | self.inject(request_id, at, update) | Function or method call | Applies self.inject to request_id, at, update. | Runs when MockActionBackend.start reaches the expression. | self.inject |
| 165 | return running | Return | Exits with running. | Control and any result return to the caller. | Caller |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | def drain(self, now: float) -&gt; list[tuple[str, BackendUpdate, float]]: | Function definition | Binds drain with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | drain |
| 168 | due = sorted((e for e in self._events if e[0] &lt;= now), key=lambda e: (e[0], e[1])) | Assignment / annotation | Updates due from sorted((e for e in self._events if e[0] &lt;= now), key=lambda e: (e[0], e[1])). | Evaluated in MockActionBackend.drain; state changes may affect later calls. | due |
| 169 | self._events = [e for e in self._events if e[0] &gt; now] | Assignment / annotation | Updates self._events from [e for e in self._events if e[0] &gt; now]. | Evaluated in MockActionBackend.drain; state changes may affect later calls. | self._events |
| 170 | return [(request_id, update, at) for at, _, request_id, update in due] | Return | Exits with [(request_id, update, at) for at, _, request_id, update in due]. | Control and any result return to the caller. | Caller |

<a id="f-a59af477ce8769"></a>

#### 10.950 Booster_T2/python/booster_t2_actions/catalog.py

- Package and format — · python · mode depends on caller. 129 lines.
- Role Approved Booster T2 high-level actions (Stage 17 allowlist)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/tests/test_booster_sdk_motion_wiring.py](part_045.md#f-1eac67a6508c79), [Booster_T2/python/booster_t2_actions/__init__.py](#f-ad7f854e0d4992), [Booster_T2/python/booster_t2_actions/backends.py](#f-e4a0b962cdc94f), [Booster_T2/python/booster_t2_actions/port.py](part_077.md#f-646a5ce40e335d), [Booster_T2/python/booster_t2_actions/rpc_backend.py](part_077.md#f-7157800e38d463), [Booster_T2/python/tests/test_architecture.py](part_077.md#f-f7992d0989b6d5), [Booster_T2/python/tests/test_sdk_contract.py](part_077.md#f-2021e1e0364539).
- Definitions Hazard L23, ActionSpec L71, _spec L87, api_id L83.

**Original source with line numbers**

```python
    1  """Approved Booster T2 high-level actions (Stage 17 allowlist).
    2  
    3  Each entry is one EXISTING built-in action of the Booster locomotion service,
    4  named by its ``LocoApiId`` and the JSON body its ``*Parameter::ToJson()``
    5  produces (``sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp``;
    6  python/tests/test_sdk_contract.py checks both against that header). Requests
    7  name an action id; nothing outside this table can be sent, and no caller can
    8  name an SDK method, an API id or a body.
    9  
   10  Grippers and Inspire dexterous hands use fixed vendor-scale profiles. Custom
   11  trajectories require configured artifacts; unsupported/model-dependent APIs
   12  and locomotion velocity (owned by teleop) remain outside this table.
   13  """
   14  
   15  from __future__ import annotations
   16  
   17  from dataclasses import dataclass
   18  from enum import Enum
   19  from types import MappingProxyType
   20  from typing import Any, Mapping
   21  
   22  
   23  class Hazard(str, Enum):
   24      # Upper-body gesture or head motion.
   25      NONE = "none"
   26      # Whole-body or posture motion: clear space around the robot.
   27      MOTION = "motion"
   28      # May drop the robot (motors limp, lying down). Not executable until the
   29      # operator protection policy exists (Stage 43); dry run only.
   30      PROTECTED = "protected"
   31  
   32  
   33  # LocoApiId values used here (b1_loco_api.hpp, enum class LocoApiId).
   34  LOCO_API_IDS: Mapping[str, int] = MappingProxyType({
   35      "ControlGripper": 2010,
   36      "ControlDexterousHand": 2013,
   37      "GetTrainedTrajStatus": 2047,
   38      "ChangeMode": 2000,
   39      "RotateHead": 2004,
   40      "WaveHand": 2005,
   41      "LieDown": 2007,
   42      "GetUp": 2008,
   43      "Handshake": 2015,
   44      "GetUpWithMode": 2025,
   45      "WholeBodyDance": 2029,
   46      "HandOnChestGreeting": 2050,
   47  })
   48  
   49  # RPC status codes (sdk/.../rpc/error.hpp).
   50  RPC_STATUS: Mapping[int, str] = MappingProxyType({
   51      -1: "Invalid",
   52      0: "Success",
   53      100: "Timeout",
   54      400: "BadRequest",
   55      409: "Conflict",
   56      429: "RequestTooFrequent",
   57      500: "InternalServerError",
   58      501: "ServerRefused",
   59      502: "StateTransitionFailed",
   60  })
   61  
   62  # Enum values used in bodies (robot_shared.hpp, b1_api_const.hpp, b1_loco_api.hpp).
   63  ROBOT_MODE = MappingProxyType({"kDamping": 0, "kPrepare": 1, "kWalking": 2})
   64  HAND_INDEX_RIGHT = 1  # HandIndex::kRightHand
   65  HAND_ACTION_OPEN = 0  # HandAction::kHandOpen (start)
   66  GET_UP_V1 = 0  # GetUpVersion::kV1
   67  WHOLE_BODY_DANCE = MappingProxyType({"kBowAndArrow": 10, "kCharlestonDance": 11})
   68  
   69  
   70  @dataclass(frozen=True)
   71  class ActionSpec:
   72      action_id: str
   73      label: str
   74      api: str
   75      body: Mapping[str, Any]
   76      hazard: Hazard
   77      # Simulation only: how long the simulated action runs.
   78      simulated_duration_s: float
   79      # Execution timeout for a request that reports RUNNING.
   80      timeout_s: float
   81  
   82      @property
   83      def api_id(self) -> int:
   84          return LOCO_API_IDS[self.api]
   85  
   86  
   87  def _spec(action_id: str, label: str, api: str, body: dict[str, Any], hazard: Hazard, duration: float) -> ActionSpec:
   88      return ActionSpec(action_id, label, api, MappingProxyType(dict(body)), hazard, duration, duration * 3 + 5.0)
   89  
   90  
   91  _HEAD = 0.30  # rad, the dashboard catalog's head presets
   92  
   93  APPROVED: Mapping[str, ActionSpec] = MappingProxyType({
   94      s.action_id: s
   95      for s in (
   96          _spec("mode_prepare", "Prepare (Stand)", "ChangeMode", {"mode": ROBOT_MODE["kPrepare"]}, Hazard.MOTION, 3.0),
   97          _spec("mode_walking", "Walking Mode", "ChangeMode", {"mode": ROBOT_MODE["kWalking"]}, Hazard.MOTION, 2.0),
   98          _spec("mode_damping", "Damping", "ChangeMode", {"mode": ROBOT_MODE["kDamping"]}, Hazard.PROTECTED, 1.0),
   99          _spec("get_up", "Get Up", "GetUp", {"version": GET_UP_V1}, Hazard.MOTION, 8.0),
  100          _spec("get_up_walking", "Get Up → Walking", "GetUpWithMode",
  101                {"mode": ROBOT_MODE["kWalking"], "version": GET_UP_V1}, Hazard.MOTION, 8.0),
  102          _spec("lie_down", "Lie Down", "LieDown", {}, Hazard.PROTECTED, 6.0),
  103          _spec("wave_hand", "Wave Hand", "WaveHand",
  104                {"hand_index": HAND_INDEX_RIGHT, "hand_action": HAND_ACTION_OPEN}, Hazard.NONE, 4.0),
  105          _spec("handshake", "Handshake", "Handshake", {"hand_action": HAND_ACTION_OPEN}, Hazard.NONE, 5.0),
  106          _spec("hand_on_chest", "Hand on Chest Greeting", "HandOnChestGreeting", {"up": True}, Hazard.NONE, 3.0),
  107          _spec("dance_bow_and_arrow", "Bow and Arrow", "WholeBodyDance",
  108                {"dance_id": WHOLE_BODY_DANCE["kBowAndArrow"]}, Hazard.MOTION, 10.0),
  109          _spec("dance_charleston", "Charleston", "WholeBodyDance",
  110                {"dance_id": WHOLE_BODY_DANCE["kCharlestonDance"]}, Hazard.MOTION, 12.0),
  111          _spec("traj_status", "Trajectory Status", "GetTrainedTrajStatus", {}, Hazard.NONE, 1.0),
  112          *(_spec(f"gripper_{verb}_{side}", f"{verb} {side} gripper", "ControlGripper",
  113                  {"hand_index": index, "mode": 0,
  114                   "motion_param": {"position": position, "force": 100, "speed": 200}}, Hazard.NONE, 1.0)
  115            for side, index in (("left", 0), ("right", 1))
  116            for verb, position in (("open", 1000), ("close", 0))),
  117          *(_spec(f"hand_{verb}_{side}", f"{verb} {side} hand", "ControlDexterousHand",
  118                  {"hand_index": index, "hand_type": 0,
  119                   "finger_params": [{"seq": seq, "angle": angle, "force": 400, "speed": 800} for seq in range(6)]},
  120                  Hazard.NONE, 1.0)
  121            for side, index in (("left", 0), ("right", 1))
  122            for verb, angle in (("open", 1000), ("close", 350), ("grasp", 350))),
  123          _spec("head_center", "Center", "RotateHead", {"pitch": 0.0, "yaw": 0.0}, Hazard.NONE, 1.0),
  124          _spec("head_yaw_pos", "Yaw +0.30", "RotateHead", {"pitch": 0.0, "yaw": _HEAD}, Hazard.NONE, 1.0),
  125          _spec("head_yaw_neg", "Yaw −0.30", "RotateHead", {"pitch": 0.0, "yaw": -_HEAD}, Hazard.NONE, 1.0),
  126          _spec("head_pitch_pos", "Pitch +0.30", "RotateHead", {"pitch": _HEAD, "yaw": 0.0}, Hazard.NONE, 1.0),
  127          _spec("head_pitch_neg", "Pitch −0.30", "RotateHead", {"pitch": -_HEAD, "yaw": 0.0}, Hazard.NONE, 1.0),
  128      )
  129  })
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Approved Booster T2 high-level actions (Stage 17 allowlist). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Each entry is one EXISTING built-in action of the Booster locomotion service, | Statement / continuation | Contributes Each entry is one EXISTING built-in action of the Booster locomotion service, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | named by its ``LocoApiId`` and the JSON body its ``*Parameter::ToJson()`` | Statement / continuation | Contributes named by its ``LocoApiId`` and the JSON body its ``*Parameter::ToJson()`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | produces (``sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp``; | Statement / continuation | Contributes produces (``sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp``; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | python/tests/test_sdk_contract.py checks both against that header). Requests | Statement / continuation | Contributes python/tests/test_sdk_contract.py checks both against that header). Requests to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | name an action id; nothing outside this table can be sent, and no caller can | Statement / continuation | Contributes name an action id; nothing outside this table can be sent, and no caller can to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | name an SDK method, an API id or a body. | Statement / continuation | Contributes name an SDK method, an API id or a body. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | Grippers and Inspire dexterous hands use fixed vendor-scale profiles. Custom | Statement / continuation | Contributes Grippers and Inspire dexterous hands use fixed vendor-scale profiles. Custom to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | trajectories require configured artifacts; unsupported/model-dependent APIs | Statement / continuation | Contributes trajectories require configured artifacts; unsupported/model-dependent APIs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | and locomotion velocity (owned by teleop) remain outside this table. | Statement / continuation | Contributes and locomotion velocity (owned by teleop) remain outside this table. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from types import MappingProxyType | Python import | from types import MappingProxyType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from typing import Any, Mapping | Python import | from typing import Any, Mapping | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | class Hazard(str, Enum): | Class definition | Binds Hazard with bases str, Enum. | Class body is evaluated when the definition is reached. | Hazard |
| 24 | # Upper-body gesture or head motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | NONE = "none" | Assignment / annotation | Updates NONE from 'none'. | Evaluated in Hazard; state changes may affect later calls. | NONE |
| 26 | # Whole-body or posture motion: clear space around the robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | MOTION = "motion" | Assignment / annotation | Updates MOTION from 'motion'. | Evaluated in Hazard; state changes may affect later calls. | MOTION |
| 28 | # May drop the robot (motors limp, lying down). Not executable until the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | # operator protection policy exists (Stage 43); dry run only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | PROTECTED = "protected" | Assignment / annotation | Updates PROTECTED from 'protected'. | Evaluated in Hazard; state changes may affect later calls. | PROTECTED |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | # LocoApiId values used here (b1_loco_api.hpp, enum class LocoApiId). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | LOCO_API_IDS: Mapping[str, int] = MappingProxyType({ | Assignment / annotation | Updates LOCO_API_IDS from MappingProxyType({'ControlGripper': 2010, 'ControlDexterousHand': 2013, 'GetTrainedTrajStatus': 2047, 'ChangeMode': 2000, 'RotateHead': 2004, 'WaveHand': 2005,…. | Evaluated in module / file scope; state changes may affect later calls. | LOCO_API_IDS |
| 35 | "ControlGripper": 2010, | Statement / continuation | Contributes "ControlGripper": 2010, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | "ControlDexterousHand": 2013, | Statement / continuation | Contributes "ControlDexterousHand": 2013, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | "GetTrainedTrajStatus": 2047, | Statement / continuation | Contributes "GetTrainedTrajStatus": 2047, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "ChangeMode": 2000, | Statement / continuation | Contributes "ChangeMode": 2000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "RotateHead": 2004, | Statement / continuation | Contributes "RotateHead": 2004, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "WaveHand": 2005, | Statement / continuation | Contributes "WaveHand": 2005, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | "LieDown": 2007, | Statement / continuation | Contributes "LieDown": 2007, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "GetUp": 2008, | Statement / continuation | Contributes "GetUp": 2008, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "Handshake": 2015, | Statement / continuation | Contributes "Handshake": 2015, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "GetUpWithMode": 2025, | Statement / continuation | Contributes "GetUpWithMode": 2025, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "WholeBodyDance": 2029, | Statement / continuation | Contributes "WholeBodyDance": 2029, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "HandOnChestGreeting": 2050, | Statement / continuation | Contributes "HandOnChestGreeting": 2050, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | # RPC status codes (sdk/.../rpc/error.hpp). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | RPC_STATUS: Mapping[int, str] = MappingProxyType({ | Assignment / annotation | Updates RPC_STATUS from MappingProxyType({-1: 'Invalid', 0: 'Success', 100: 'Timeout', 400: 'BadRequest', 409: 'Conflict', 429: 'RequestTooFrequent', 500: 'InternalServerError', 501: …. | Evaluated in module / file scope; state changes may affect later calls. | RPC_STATUS |
| 51 | -1: "Invalid", | Statement / continuation | Contributes -1: "Invalid", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | 0: "Success", | Statement / continuation | Contributes 0: "Success", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | 100: "Timeout", | Statement / continuation | Contributes 100: "Timeout", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | 400: "BadRequest", | Statement / continuation | Contributes 400: "BadRequest", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | 409: "Conflict", | Statement / continuation | Contributes 409: "Conflict", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | 429: "RequestTooFrequent", | Statement / continuation | Contributes 429: "RequestTooFrequent", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | 500: "InternalServerError", | Statement / continuation | Contributes 500: "InternalServerError", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | 501: "ServerRefused", | Statement / continuation | Contributes 501: "ServerRefused", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | 502: "StateTransitionFailed", | Statement / continuation | Contributes 502: "StateTransitionFailed", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | # Enum values used in bodies (robot_shared.hpp, b1_api_const.hpp, b1_loco_api.hpp). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | ROBOT_MODE = MappingProxyType({"kDamping": 0, "kPrepare": 1, "kWalking": 2}) | Assignment / annotation | Updates ROBOT_MODE from MappingProxyType({'kDamping': 0, 'kPrepare': 1, 'kWalking': 2}). | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_MODE |
| 64 | HAND_INDEX_RIGHT = 1  # HandIndex::kRightHand | Assignment / annotation | Updates HAND_INDEX_RIGHT from 1. | Evaluated in module / file scope; state changes may affect later calls. | HAND_INDEX_RIGHT |
| 65 | HAND_ACTION_OPEN = 0  # HandAction::kHandOpen (start) | Assignment / annotation | Updates HAND_ACTION_OPEN from 0. | Evaluated in module / file scope; state changes may affect later calls. | HAND_ACTION_OPEN |
| 66 | GET_UP_V1 = 0  # GetUpVersion::kV1 | Assignment / annotation | Updates GET_UP_V1 from 0. | Evaluated in module / file scope; state changes may affect later calls. | GET_UP_V1 |
| 67 | WHOLE_BODY_DANCE = MappingProxyType({"kBowAndArrow": 10, "kCharlestonDance": 11}) | Assignment / annotation | Updates WHOLE_BODY_DANCE from MappingProxyType({'kBowAndArrow': 10, 'kCharlestonDance': 11}). | Evaluated in module / file scope; state changes may affect later calls. | WHOLE_BODY_DANCE |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 71 | class ActionSpec: | Class definition | Binds ActionSpec with bases object. | Class body is evaluated when the definition is reached. | ActionSpec |
| 72 | action_id: str | Assignment / annotation | Updates action_id from (annotation only). | Evaluated in ActionSpec; state changes may affect later calls. | action_id |
| 73 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in ActionSpec; state changes may affect later calls. | label |
| 74 | api: str | Assignment / annotation | Updates api from (annotation only). | Evaluated in ActionSpec; state changes may affect later calls. | api |
| 75 | body: Mapping[str, Any] | Assignment / annotation | Updates body from (annotation only). | Evaluated in ActionSpec; state changes may affect later calls. | body |
| 76 | hazard: Hazard | Assignment / annotation | Updates hazard from (annotation only). | Evaluated in ActionSpec; state changes may affect later calls. | hazard |
| 77 | # Simulation only: how long the simulated action runs. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | simulated_duration_s: float | Assignment / annotation | Updates simulated_duration_s from (annotation only). | Evaluated in ActionSpec; state changes may affect later calls. | simulated_duration_s |
| 79 | # Execution timeout for a request that reports RUNNING. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | timeout_s: float | Assignment / annotation | Updates timeout_s from (annotation only). | Evaluated in ActionSpec; state changes may affect later calls. | timeout_s |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in ActionSpec; effects depend on adjacent lines. | Enclosing construct |
| 83 | def api_id(self) -&gt; int: | Function definition | Binds api_id with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | api_id |
| 84 | return LOCO_API_IDS[self.api] | Return | Exits with LOCO_API_IDS[self.api]. | Control and any result return to the caller. | Caller |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def _spec(action_id: str, label: str, api: str, body: dict[str, Any], hazard: Hazard, duration: float) -&gt; ActionSpec: | Function definition | Binds _spec with arguments action_id: str, label: str, api: str, body: dict[str, Any], hazard: Hazard, duration: float . | Defines the callable during module or class initialization; body runs on invocation. | _spec |
| 88 | return ActionSpec(action_id, label, api, MappingProxyType(dict(body)), hazard, duration, duration * 3 + 5.0) | Return | Exits with ActionSpec(action_id, label, api, MappingProxyType(dict(body)), hazard, duration, duration * 3 + 5.0). | Control and any result return to the caller. | Caller |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | _HEAD = 0.30  # rad, the dashboard catalog's head presets | Assignment / annotation | Updates _HEAD from 0.3. | Evaluated in module / file scope; state changes may affect later calls. | _HEAD |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | APPROVED: Mapping[str, ActionSpec] = MappingProxyType({ | Assignment / annotation | Updates APPROVED from MappingProxyType({s.action_id: s for s in (_spec('mode_prepare', 'Prepare (Stand)', 'ChangeMode', {'mode': ROBOT_MODE['kPrepare']}, Hazard.MOTION, 3.0), _spec(…. | Evaluated in module / file scope; state changes may affect later calls. | APPROVED |
| 94 | s.action_id: s | Statement / continuation | Contributes s.action_id: s to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | for s in ( | Statement / continuation | Contributes for s in ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | _spec("mode_prepare", "Prepare (Stand)", "ChangeMode", {"mode": ROBOT_MODE["kPrepare"]}, Hazard.MOTION, 3.0), | Function or method call | Applies _spec to 'mode_prepare', 'Prepare (Stand)', 'ChangeMode', {'mode': ROBOT_MODE['kPrepare']}, Hazard.MOTION, 3.0. | Runs when module / file scope reaches the expression. | _spec |
| 97 | _spec("mode_walking", "Walking Mode", "ChangeMode", {"mode": ROBOT_MODE["kWalking"]}, Hazard.MOTION, 2.0), | Function or method call | Applies _spec to 'mode_walking', 'Walking Mode', 'ChangeMode', {'mode': ROBOT_MODE['kWalking']}, Hazard.MOTION, 2.0. | Runs when module / file scope reaches the expression. | _spec |
| 98 | _spec("mode_damping", "Damping", "ChangeMode", {"mode": ROBOT_MODE["kDamping"]}, Hazard.PROTECTED, 1.0), | Function or method call | Applies _spec to 'mode_damping', 'Damping', 'ChangeMode', {'mode': ROBOT_MODE['kDamping']}, Hazard.PROTECTED, 1.0. | Runs when module / file scope reaches the expression. | _spec |
| 99 | _spec("get_up", "Get Up", "GetUp", {"version": GET_UP_V1}, Hazard.MOTION, 8.0), | Function or method call | Applies _spec to 'get_up', 'Get Up', 'GetUp', {'version': GET_UP_V1}, Hazard.MOTION, 8.0. | Runs when module / file scope reaches the expression. | _spec |
| 100 | _spec("get_up_walking", "Get Up → Walking", "GetUpWithMode", | Function or method call | Applies _spec to 'get_up_walking', 'Get Up → Walking', 'GetUpWithMode', {'mode': ROBOT_MODE['kWalking'], 'version': GET_UP_V1}, Hazard.MOTION, 8.0. | Runs when module / file scope reaches the expression. | _spec |
| 101 | {"mode": ROBOT_MODE["kWalking"], "version": GET_UP_V1}, Hazard.MOTION, 8.0), | Statement / continuation | Contributes {"mode": ROBOT_MODE["kWalking"], "version": GET_UP_V1}, Hazard.MOTION, 8.0), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | _spec("lie_down", "Lie Down", "LieDown", {}, Hazard.PROTECTED, 6.0), | Function or method call | Applies _spec to 'lie_down', 'Lie Down', 'LieDown', {}, Hazard.PROTECTED, 6.0. | Runs when module / file scope reaches the expression. | _spec |
| 103 | _spec("wave_hand", "Wave Hand", "WaveHand", | Function or method call | Applies _spec to 'wave_hand', 'Wave Hand', 'WaveHand', {'hand_index': HAND_INDEX_RIGHT, 'hand_action': HAND_ACTION_OPEN}, Hazard.NONE, 4.0. | Runs when module / file scope reaches the expression. | _spec |
| 104 | {"hand_index": HAND_INDEX_RIGHT, "hand_action": HAND_ACTION_OPEN}, Hazard.NONE, 4.0), | Statement / continuation | Contributes {"hand_index": HAND_INDEX_RIGHT, "hand_action": HAND_ACTION_OPEN}, Hazard.NONE, 4.0), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | _spec("handshake", "Handshake", "Handshake", {"hand_action": HAND_ACTION_OPEN}, Hazard.NONE, 5.0), | Function or method call | Applies _spec to 'handshake', 'Handshake', 'Handshake', {'hand_action': HAND_ACTION_OPEN}, Hazard.NONE, 5.0. | Runs when module / file scope reaches the expression. | _spec |
| 106 | _spec("hand_on_chest", "Hand on Chest Greeting", "HandOnChestGreeting", {"up": True}, Hazard.NONE, 3.0), | Function or method call | Applies _spec to 'hand_on_chest', 'Hand on Chest Greeting', 'HandOnChestGreeting', {'up': True}, Hazard.NONE, 3.0. | Runs when module / file scope reaches the expression. | _spec |
| 107 | _spec("dance_bow_and_arrow", "Bow and Arrow", "WholeBodyDance", | Function or method call | Applies _spec to 'dance_bow_and_arrow', 'Bow and Arrow', 'WholeBodyDance', {'dance_id': WHOLE_BODY_DANCE['kBowAndArrow']}, Hazard.MOTION, 10.0. | Runs when module / file scope reaches the expression. | _spec |
| 108 | {"dance_id": WHOLE_BODY_DANCE["kBowAndArrow"]}, Hazard.MOTION, 10.0), | Statement / continuation | Contributes {"dance_id": WHOLE_BODY_DANCE["kBowAndArrow"]}, Hazard.MOTION, 10.0), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | _spec("dance_charleston", "Charleston", "WholeBodyDance", | Function or method call | Applies _spec to 'dance_charleston', 'Charleston', 'WholeBodyDance', {'dance_id': WHOLE_BODY_DANCE['kCharlestonDance']}, Hazard.MOTION, 12.0. | Runs when module / file scope reaches the expression. | _spec |
| 110 | {"dance_id": WHOLE_BODY_DANCE["kCharlestonDance"]}, Hazard.MOTION, 12.0), | Statement / continuation | Contributes {"dance_id": WHOLE_BODY_DANCE["kCharlestonDance"]}, Hazard.MOTION, 12.0), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | _spec("traj_status", "Trajectory Status", "GetTrainedTrajStatus", {}, Hazard.NONE, 1.0), | Function or method call | Applies _spec to 'traj_status', 'Trajectory Status', 'GetTrainedTrajStatus', {}, Hazard.NONE, 1.0. | Runs when module / file scope reaches the expression. | _spec |
| 112 | *(_spec(f"gripper_{verb}_{side}", f"{verb} {side} gripper", "ControlGripper", | Function or method call | Applies _spec to f'gripper_{verb}_{side}', f'{verb} {side} gripper', 'ControlGripper', {'hand_index': index, 'mode': 0, 'motion_param': {'position': position, 'f…. | Runs when module / file scope reaches the expression. | _spec |
| 113 | {"hand_index": index, "mode": 0, | Statement / continuation | Contributes {"hand_index": index, "mode": 0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | "motion_param": {"position": position, "force": 100, "speed": 200}}, Hazard.NONE, 1.0) | Statement / continuation | Contributes "motion_param": {"position": position, "force": 100, "speed": 200}}, Hazard.NONE, 1.0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | for side, index in (("left", 0), ("right", 1)) | Statement / continuation | Contributes for side, index in (("left", 0), ("right", 1)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | for verb, position in (("open", 1000), ("close", 0))), | Statement / continuation | Contributes for verb, position in (("open", 1000), ("close", 0))), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | *(_spec(f"hand_{verb}_{side}", f"{verb} {side} hand", "ControlDexterousHand", | Function or method call | Applies _spec to f'hand_{verb}_{side}', f'{verb} {side} hand', 'ControlDexterousHand', {'hand_index': index, 'hand_type': 0, 'finger_params': [{'seq': seq, 'angl…. | Runs when module / file scope reaches the expression. | _spec |
| 118 | {"hand_index": index, "hand_type": 0, | Statement / continuation | Contributes {"hand_index": index, "hand_type": 0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | "finger_params": [{"seq": seq, "angle": angle, "force": 400, "speed": 800} for seq in range(6)]}, | Function or method call | Applies range to 6. | Runs when module / file scope reaches the expression. | range |
| 120 | Hazard.NONE, 1.0) | Statement / continuation | Contributes Hazard.NONE, 1.0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | for side, index in (("left", 0), ("right", 1)) | Statement / continuation | Contributes for side, index in (("left", 0), ("right", 1)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | for verb, angle in (("open", 1000), ("close", 350), ("grasp", 350))), | Statement / continuation | Contributes for verb, angle in (("open", 1000), ("close", 350), ("grasp", 350))), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | _spec("head_center", "Center", "RotateHead", {"pitch": 0.0, "yaw": 0.0}, Hazard.NONE, 1.0), | Function or method call | Applies _spec to 'head_center', 'Center', 'RotateHead', {'pitch': 0.0, 'yaw': 0.0}, Hazard.NONE, 1.0. | Runs when module / file scope reaches the expression. | _spec |
| 124 | _spec("head_yaw_pos", "Yaw +0.30", "RotateHead", {"pitch": 0.0, "yaw": _HEAD}, Hazard.NONE, 1.0), | Function or method call | Applies _spec to 'head_yaw_pos', 'Yaw +0.30', 'RotateHead', {'pitch': 0.0, 'yaw': _HEAD}, Hazard.NONE, 1.0. | Runs when module / file scope reaches the expression. | _spec |
| 125 | _spec("head_yaw_neg", "Yaw −0.30", "RotateHead", {"pitch": 0.0, "yaw": -_HEAD}, Hazard.NONE, 1.0), | Function or method call | Applies _spec to 'head_yaw_neg', 'Yaw −0.30', 'RotateHead', {'pitch': 0.0, 'yaw': -_HEAD}, Hazard.NONE, 1.0. | Runs when module / file scope reaches the expression. | _spec |
| 126 | _spec("head_pitch_pos", "Pitch +0.30", "RotateHead", {"pitch": _HEAD, "yaw": 0.0}, Hazard.NONE, 1.0), | Function or method call | Applies _spec to 'head_pitch_pos', 'Pitch +0.30', 'RotateHead', {'pitch': _HEAD, 'yaw': 0.0}, Hazard.NONE, 1.0. | Runs when module / file scope reaches the expression. | _spec |
| 127 | _spec("head_pitch_neg", "Pitch −0.30", "RotateHead", {"pitch": -_HEAD, "yaw": 0.0}, Hazard.NONE, 1.0), | Function or method call | Applies _spec to 'head_pitch_neg', 'Pitch −0.30', 'RotateHead', {'pitch': -_HEAD, 'yaw': 0.0}, Hazard.NONE, 1.0. | Runs when module / file scope reaches the expression. | _spec |
| 128 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1865fd5ba0c67d"></a>

#### 10.951 Booster_T2/python/booster_t2_actions/lifecycle.py

- Package and format — · python · mode depends on caller. 81 lines.
- Role Lifecycle of one Booster action request (Stage 17)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/python/booster_t2_actions/__init__.py](#f-ad7f854e0d4992), [Booster_T2/python/booster_t2_actions/backends.py](#f-e4a0b962cdc94f), [Booster_T2/python/booster_t2_actions/port.py](part_077.md#f-646a5ce40e335d), [Booster_T2/python/booster_t2_actions/rpc_backend.py](part_077.md#f-7157800e38d463), [Booster_T2/python/tests/test_lifecycle.py](part_077.md#f-42928a4f3cd8d8).
- Definitions ActionState L26, InvalidTransition L75, check_transition L79.

**Original source with line numbers**

```python
    1  """Lifecycle of one Booster action request (Stage 17).
    2  
    3  Only states some backend of this package can report:
    4  
    5  * ``ACCEPTED`` / ``RUNNING`` / ``COMPLETED`` / ``FAILED``: the simulation
    6    backend reports progress and an outcome.
    7  * ``ACKNOWLEDGED``: the robot's RPC service accepted the request (status 0).
    8    The SDK reports acceptance, not completion, so this is final for the
    9    hardware backend: nothing here may claim the motion finished.
   10  * ``REJECTED``: the request was refused (by policy, or by the robot: bad
   11    request, conflict, refused, state transition failed).
   12  * ``TIMED_OUT``: a request that reported RUNNING did not finish within its
   13    execution timeout.
   14  * ``UNCONFIRMED``: the outcome is unknown (no RPC response, contact lost, an
   15    impossible backend report). Never shown as completed or failed.
   16  
   17  There is no ``VALIDATING`` (validation is synchronous, before submission)
   18  and no ``CANCELLING`` / ``CANCELLED`` (the Booster SDK has no action cancel).
   19  """
   20  
   21  from __future__ import annotations
   22  
   23  from enum import Enum
   24  
   25  
   26  class ActionState(str, Enum):
   27      ACCEPTED = "ACCEPTED"
   28      RUNNING = "RUNNING"
   29      COMPLETED = "COMPLETED"
   30      ACKNOWLEDGED = "ACKNOWLEDGED"
   31      FAILED = "FAILED"
   32      REJECTED = "REJECTED"
   33      TIMED_OUT = "TIMED_OUT"
   34      UNCONFIRMED = "UNCONFIRMED"
   35  
   36  
   37  TERMINAL = frozenset({
   38      ActionState.COMPLETED,
   39      ActionState.ACKNOWLEDGED,
   40      ActionState.FAILED,
   41      ActionState.REJECTED,
   42      ActionState.TIMED_OUT,
   43      ActionState.UNCONFIRMED,
   44  })
   45  
   46  # First state of a request, as reported by a backend's start().
   47  INITIAL = frozenset({
   48      ActionState.ACCEPTED,
   49      ActionState.RUNNING,
   50      ActionState.COMPLETED,
   51      ActionState.ACKNOWLEDGED,
   52      ActionState.FAILED,
   53      ActionState.REJECTED,
   54      ActionState.UNCONFIRMED,
   55  })
   56  
   57  TRANSITIONS: dict[ActionState, frozenset[ActionState]] = {
   58      ActionState.ACCEPTED: frozenset({
   59          ActionState.RUNNING,
   60          ActionState.COMPLETED,
   61          ActionState.FAILED,
   62          ActionState.TIMED_OUT,
   63          ActionState.UNCONFIRMED,
   64      }),
   65      ActionState.RUNNING: frozenset({
   66          ActionState.COMPLETED,
   67          ActionState.FAILED,
   68          ActionState.TIMED_OUT,
   69          ActionState.UNCONFIRMED,
   70      }),
   71      **{state: frozenset() for state in TERMINAL},
   72  }
   73  
   74  
   75  class InvalidTransition(ValueError):
   76      """A state change the lifecycle does not allow."""
   77  
   78  
   79  def check_transition(old: ActionState, new: ActionState) -> None:
   80      if new not in TRANSITIONS[old]:
   81          raise InvalidTransition(f"{old.value} -> {new.value} is not a valid action transition")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Lifecycle of one Booster action request (Stage 17). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Only states some backend of this package can report: | Statement / continuation | Contributes Only states some backend of this package can report: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * ``ACCEPTED`` / ``RUNNING`` / ``COMPLETED`` / ``FAILED``: the simulation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | backend reports progress and an outcome. | Statement / continuation | Contributes backend reports progress and an outcome. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | * ``ACKNOWLEDGED``: the robot's RPC service accepted the request (status 0). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | The SDK reports acceptance, not completion, so this is final for the | Statement / continuation | Contributes The SDK reports acceptance, not completion, so this is final for the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | hardware backend: nothing here may claim the motion finished. | Statement / continuation | Contributes hardware backend: nothing here may claim the motion finished. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | * ``REJECTED``: the request was refused (by policy, or by the robot: bad | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | request, conflict, refused, state transition failed). | Statement / continuation | Contributes request, conflict, refused, state transition failed). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * ``TIMED_OUT``: a request that reported RUNNING did not finish within its | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | execution timeout. | Statement / continuation | Contributes execution timeout. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | * ``UNCONFIRMED``: the outcome is unknown (no RPC response, contact lost, an | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | impossible backend report). Never shown as completed or failed. | Statement / continuation | Contributes impossible backend report). Never shown as completed or failed. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | There is no ``VALIDATING`` (validation is synchronous, before submission) | Statement / continuation | Contributes There is no ``VALIDATING`` (validation is synchronous, before submission) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | and no ``CANCELLING`` / ``CANCELLED`` (the Booster SDK has no action cancel). | Statement / continuation | Contributes and no ``CANCELLING`` / ``CANCELLED`` (the Booster SDK has no action cancel). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | class ActionState(str, Enum): | Class definition | Binds ActionState with bases str, Enum. | Class body is evaluated when the definition is reached. | ActionState |
| 27 | ACCEPTED = "ACCEPTED" | Assignment / annotation | Updates ACCEPTED from 'ACCEPTED'. | Evaluated in ActionState; state changes may affect later calls. | ACCEPTED |
| 28 | RUNNING = "RUNNING" | Assignment / annotation | Updates RUNNING from 'RUNNING'. | Evaluated in ActionState; state changes may affect later calls. | RUNNING |
| 29 | COMPLETED = "COMPLETED" | Assignment / annotation | Updates COMPLETED from 'COMPLETED'. | Evaluated in ActionState; state changes may affect later calls. | COMPLETED |
| 30 | ACKNOWLEDGED = "ACKNOWLEDGED" | Assignment / annotation | Updates ACKNOWLEDGED from 'ACKNOWLEDGED'. | Evaluated in ActionState; state changes may affect later calls. | ACKNOWLEDGED |
| 31 | FAILED = "FAILED" | Assignment / annotation | Updates FAILED from 'FAILED'. | Evaluated in ActionState; state changes may affect later calls. | FAILED |
| 32 | REJECTED = "REJECTED" | Assignment / annotation | Updates REJECTED from 'REJECTED'. | Evaluated in ActionState; state changes may affect later calls. | REJECTED |
| 33 | TIMED_OUT = "TIMED_OUT" | Assignment / annotation | Updates TIMED_OUT from 'TIMED_OUT'. | Evaluated in ActionState; state changes may affect later calls. | TIMED_OUT |
| 34 | UNCONFIRMED = "UNCONFIRMED" | Assignment / annotation | Updates UNCONFIRMED from 'UNCONFIRMED'. | Evaluated in ActionState; state changes may affect later calls. | UNCONFIRMED |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | TERMINAL = frozenset({ | Assignment / annotation | Updates TERMINAL from frozenset({ActionState.COMPLETED, ActionState.ACKNOWLEDGED, ActionState.FAILED, ActionState.REJECTED, ActionState.TIMED_OUT, ActionState.UNCONFIRMED}). | Evaluated in module / file scope; state changes may affect later calls. | TERMINAL |
| 38 | ActionState.COMPLETED, | Statement / continuation | Contributes ActionState.COMPLETED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ActionState.ACKNOWLEDGED, | Statement / continuation | Contributes ActionState.ACKNOWLEDGED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | ActionState.FAILED, | Statement / continuation | Contributes ActionState.FAILED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ActionState.REJECTED, | Statement / continuation | Contributes ActionState.REJECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ActionState.TIMED_OUT, | Statement / continuation | Contributes ActionState.TIMED_OUT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | ActionState.UNCONFIRMED, | Statement / continuation | Contributes ActionState.UNCONFIRMED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | # First state of a request, as reported by a backend's start(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | INITIAL = frozenset({ | Assignment / annotation | Updates INITIAL from frozenset({ActionState.ACCEPTED, ActionState.RUNNING, ActionState.COMPLETED, ActionState.ACKNOWLEDGED, ActionState.FAILED, ActionState.REJECTED, ActionState.UN…. | Evaluated in module / file scope; state changes may affect later calls. | INITIAL |
| 48 | ActionState.ACCEPTED, | Statement / continuation | Contributes ActionState.ACCEPTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | ActionState.RUNNING, | Statement / continuation | Contributes ActionState.RUNNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | ActionState.COMPLETED, | Statement / continuation | Contributes ActionState.COMPLETED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | ActionState.ACKNOWLEDGED, | Statement / continuation | Contributes ActionState.ACKNOWLEDGED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ActionState.FAILED, | Statement / continuation | Contributes ActionState.FAILED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | ActionState.REJECTED, | Statement / continuation | Contributes ActionState.REJECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | ActionState.UNCONFIRMED, | Statement / continuation | Contributes ActionState.UNCONFIRMED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | TRANSITIONS: dict[ActionState, frozenset[ActionState]] = { | Assignment / annotation | Updates TRANSITIONS from {ActionState.ACCEPTED: frozenset({ActionState.RUNNING, ActionState.COMPLETED, ActionState.FAILED, ActionState.TIMED_OUT, ActionState.UNCONFIRMED}), ActionState…. | Evaluated in module / file scope; state changes may affect later calls. | TRANSITIONS |
| 58 | ActionState.ACCEPTED: frozenset({ | Function or method call | Applies frozenset to {ActionState.RUNNING, ActionState.COMPLETED, ActionState.FAILED, ActionState.TIMED_OUT, ActionState.UNCONFIRMED}. | Runs when module / file scope reaches the expression. | frozenset |
| 59 | ActionState.RUNNING, | Statement / continuation | Contributes ActionState.RUNNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ActionState.COMPLETED, | Statement / continuation | Contributes ActionState.COMPLETED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ActionState.FAILED, | Statement / continuation | Contributes ActionState.FAILED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ActionState.TIMED_OUT, | Statement / continuation | Contributes ActionState.TIMED_OUT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | ActionState.UNCONFIRMED, | Statement / continuation | Contributes ActionState.UNCONFIRMED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | ActionState.RUNNING: frozenset({ | Function or method call | Applies frozenset to {ActionState.COMPLETED, ActionState.FAILED, ActionState.TIMED_OUT, ActionState.UNCONFIRMED}. | Runs when module / file scope reaches the expression. | frozenset |
| 66 | ActionState.COMPLETED, | Statement / continuation | Contributes ActionState.COMPLETED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | ActionState.FAILED, | Statement / continuation | Contributes ActionState.FAILED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | ActionState.TIMED_OUT, | Statement / continuation | Contributes ActionState.TIMED_OUT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | ActionState.UNCONFIRMED, | Statement / continuation | Contributes ActionState.UNCONFIRMED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | **{state: frozenset() for state in TERMINAL}, | Function or method call | Applies frozenset to the configured arguments. | Runs when module / file scope reaches the expression. | frozenset |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | class InvalidTransition(ValueError): | Class definition | Binds InvalidTransition with bases ValueError. | Class body is evaluated when the definition is reached. | InvalidTransition |
| 76 | """A state change the lifecycle does not allow.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def check_transition(old: ActionState, new: ActionState) -&gt; None: | Function definition | Binds check_transition with arguments old: ActionState, new: ActionState . | Defines the callable during module or class initialization; body runs on invocation. | check_transition |
| 80 | if new not in TRANSITIONS[old]: | Conditional | Checks new not in TRANSITIONS[old]. | Only the matching branch executes in check_transition. | Branch body |
| 81 | raise InvalidTransition(f"{old.value} -&gt; {new.value} is not a valid action transition") | Exception | Raises InvalidTransition(f'{old.value} -&gt; {new.value} is not a valid action transition'). | Unwinds until a compatible handler catches it. | Exception handlers |

