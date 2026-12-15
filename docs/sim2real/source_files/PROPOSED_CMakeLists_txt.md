# CMakeLists.txt

**Proposed example**

Path: proposed/CMakeLists.txt

[Full proposal and design notes](../20_CPP_IMPLEMENTATION_AND_COMPARISON.md)

## Original lines

```cmake
   1  cmake_minimum_required(VERSION 3.16)
   2  project(sim2real_mock_cpp)
   3  find_package(ament_cmake REQUIRED)
   4  find_package(rclcpp REQUIRED)
   5  find_package(sensor_msgs REQUIRED)
   6  find_package(geometry_msgs REQUIRED)
   7  find_package(std_msgs REQUIRED)
   8  add_executable(cpp_mock_audit cpp_mock_audit.cpp)
   9  target_compile_features(cpp_mock_audit PRIVATE cxx_std_17)
  10  ament_target_dependencies(cpp_mock_audit rclcpp sensor_msgs geometry_msgs std_msgs)
  11  install(TARGETS cpp_mock_audit DESTINATION lib/${PROJECT_NAME})
  12  ament_package()
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | cmake_minimum_required(VERSION 3.16) | Statement or continuation | Contributes cmake_minimum_required(VERSION 3.16) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 2 | project(sim2real_mock_cpp) | Statement or continuation | Contributes project(sim2real_mock_cpp) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 3 | find_package(ament_cmake REQUIRED) | Statement or continuation | Contributes find_package(ament_cmake REQUIRED) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 4 | find_package(rclcpp REQUIRED) | Statement or continuation | Contributes find_package(rclcpp REQUIRED) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 5 | find_package(sensor_msgs REQUIRED) | Statement or continuation | Contributes find_package(sensor_msgs REQUIRED) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 6 | find_package(geometry_msgs REQUIRED) | Statement or continuation | Contributes find_package(geometry_msgs REQUIRED) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 7 | find_package(std_msgs REQUIRED) | Statement or continuation | Contributes find_package(std_msgs REQUIRED) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 8 | add_executable(cpp_mock_audit cpp_mock_audit.cpp) | Statement or continuation | Contributes add_executable(cpp_mock_audit cpp_mock_audit.cpp) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 9 | target_compile_features(cpp_mock_audit PRIVATE cxx_std_17) | Statement or continuation | Contributes target_compile_features(cpp_mock_audit PRIVATE cxx_std_17) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 10 | ament_target_dependencies(cpp_mock_audit rclcpp sensor_msgs geometry_msgs std_msgs) | Statement or continuation | Contributes ament_target_dependencies(cpp_mock_audit rclcpp sensor_msgs geometry_msgs std_msgs) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 11 | install(TARGETS cpp_mock_audit DESTINATION lib/${PROJECT_NAME}) | Statement or continuation | Contributes install(TARGETS cpp_mock_audit DESTINATION lib/${PROJECT_NAME}) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 12 | ament_package() | Statement or continuation | Contributes ament_package() to the enclosing expression or block | — | Adjacent lines | Module / file scope |
