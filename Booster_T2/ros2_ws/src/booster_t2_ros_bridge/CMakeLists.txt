cmake_minimum_required(VERSION 3.8)

project(booster_t2_ros_bridge)


if(NOT CMAKE_CXX_STANDARD)
    set(CMAKE_CXX_STANDARD 17)
endif()



# ============================================================
# Booster official SDK - dashboard teleop locomotion backend
# ============================================================

if(NOT DEFINED BOOSTER_T2_ROOT)
    get_filename_component(
        BOOSTER_T2_ROOT
        "${CMAKE_CURRENT_SOURCE_DIR}/../../.."
        ABSOLUTE
    )
endif()

set(
    BOOSTER_SDK_ROOT
    "${BOOSTER_T2_ROOT}/sdk/booster_robotics_sdk"
)

set(
    BOOSTER_SDK_LIBRARY
    "${BOOSTER_SDK_ROOT}/lib/x86_64/libbooster_robotics_sdk.a"
)

if(NOT EXISTS "${BOOSTER_SDK_LIBRARY}")
    message(
        FATAL_ERROR
        "Booster SDK library not found: ${BOOSTER_SDK_LIBRARY}"
    )
endif()

find_package(Threads REQUIRED)

find_package(
    ament_cmake
    REQUIRED
)

find_package(
    rclcpp
    REQUIRED
)


find_package(
    geometry_msgs
    REQUIRED
)

find_package(
    std_msgs
    REQUIRED
)

find_package(
    std_srvs
    REQUIRED
)


get_filename_component(
    BOOSTER_T2_ROOT
    "${CMAKE_CURRENT_SOURCE_DIR}/../../.."
    ABSOLUTE
)


set(
    BOOSTER_T2_CORE_LIBRARY
    "${BOOSTER_T2_ROOT}/build/libbooster_t2_core.a"
)


if(NOT EXISTS "${BOOSTER_T2_CORE_LIBRARY}")
    message(
        FATAL_ERROR
        "booster_t2_core library not found: ${BOOSTER_T2_CORE_LIBRARY}"
    )
endif()


add_executable(
    booster_t2_bridge_node
    src/booster_t2_bridge_node.cpp
)


target_include_directories(
    booster_t2_bridge_node

    PRIVATE
        "${BOOSTER_T2_ROOT}/include"
)


target_link_libraries(
    booster_t2_bridge_node
    "${BOOSTER_T2_CORE_LIBRARY}"
)


ament_target_dependencies(
    booster_t2_bridge_node

    rclcpp
    std_msgs
    std_srvs
)


install(
    TARGETS
        booster_t2_bridge_node

    DESTINATION
        lib/${PROJECT_NAME}
)


install(
    DIRECTORY
        launch

    DESTINATION
        share/${PROJECT_NAME}
)



# ============================================================
# Section 35 - ROS 2 teleop
# ============================================================

add_library(
    booster_t2_ros_teleop_core
    src/ros_teleop_core.cpp
    src/ros_teleop_formatter.cpp
)

target_include_directories(
    booster_t2_ros_teleop_core
    PUBLIC
        "${CMAKE_CURRENT_SOURCE_DIR}/include"
)


add_executable(
    booster_t2_teleop_node
    src/booster_t2_teleop_node.cpp
    src/booster_sdk_locomotion_backend.cpp
)

target_include_directories(
    booster_t2_teleop_node
    PRIVATE
        "${CMAKE_CURRENT_SOURCE_DIR}/include"
        "${BOOSTER_T2_ROOT}/include"
    "${BOOSTER_SDK_ROOT}/include"
)


target_link_libraries(
    booster_t2_teleop_node
    booster_t2_ros_teleop_core
    "${BOOSTER_T2_CORE_LIBRARY}"
    "${BOOSTER_SDK_LIBRARY}"
    Threads::Threads
    ${CMAKE_DL_LIBS}
    rt
)


ament_target_dependencies(
    booster_t2_teleop_node
    rclcpp
    geometry_msgs
    std_msgs
)


add_executable(
    test_ros_teleop_core
    test/test_ros_teleop_core.cpp
)

target_include_directories(
    test_ros_teleop_core
    PRIVATE
        "${CMAKE_CURRENT_SOURCE_DIR}/include"
)

target_link_libraries(
    test_ros_teleop_core
    booster_t2_ros_teleop_core
)


install(
    TARGETS
        booster_t2_teleop_node
        test_ros_teleop_core

    DESTINATION
        lib/${PROJECT_NAME}
)


# Register ROS teleop core regression test with CTest.
enable_testing()

add_test(
    NAME booster_t2_ros_teleop_core
    COMMAND test_ros_teleop_core
)

find_package(booster_interface REQUIRED)
find_package(sensor_msgs REQUIRED)
add_executable(booster_t2_actions_node src/booster_t2_actions_node.cpp)
target_include_directories(booster_t2_actions_node PRIVATE "${BOOSTER_SDK_ROOT}/include" "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_link_libraries(booster_t2_actions_node "${BOOSTER_SDK_LIBRARY}" Threads::Threads ${CMAKE_DL_LIBS} rt)
ament_target_dependencies(booster_t2_actions_node rclcpp booster_interface sensor_msgs)
install(TARGETS booster_t2_actions_node DESTINATION lib/${PROJECT_NAME})

add_executable(test_action_payloads test/test_action_payloads.cpp)
target_include_directories(test_action_payloads PRIVATE "${BOOSTER_SDK_ROOT}/include" "${CMAKE_CURRENT_SOURCE_DIR}/include")
add_test(NAME booster_t2_action_payloads COMMAND test_action_payloads)

add_executable(test_battery_relay test/test_battery_relay.cpp)
target_include_directories(test_battery_relay PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/include")
ament_target_dependencies(test_battery_relay sensor_msgs)
add_test(NAME booster_t2_battery_relay COMMAND test_battery_relay)
ament_package()
