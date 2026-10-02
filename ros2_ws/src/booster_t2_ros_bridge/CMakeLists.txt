cmake_minimum_required(VERSION 3.8)

project(booster_t2_ros_bridge)


if(NOT CMAKE_CXX_STANDARD)
    set(CMAKE_CXX_STANDARD 17)
endif()


find_package(
    ament_cmake
    REQUIRED
)

find_package(
    rclcpp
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


ament_package()
