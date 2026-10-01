cmake_minimum_required(VERSION 3.16)

project(
    booster_t2_project
    VERSION 0.1.0
    LANGUAGES CXX
)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(Threads REQUIRED)

set(
    BOOSTER_SDK_ROOT
    "${CMAKE_CURRENT_SOURCE_DIR}/sdk/booster_robotics_sdk"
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

add_library(
    booster_t2_core

    src/core/mock_robot.cpp
    src/core/booster_sdk_robot.cpp
    src/core/state_store.cpp
    src/core/mock_state_source.cpp
    src/core/health_monitor.cpp
    src/core/diagnostics.cpp
    src/core/profile.cpp
    src/core/config_loader.cpp
    src/core/application.cpp
    src/core/discovery.cpp
)

target_include_directories(
    booster_t2_core

    PUBLIC
        ${CMAKE_CURRENT_SOURCE_DIR}/include

    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_t2_core

    PRIVATE
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        ${CMAKE_DL_LIBS}
        rt
)

add_executable(
    test_mock_robot
    tests/test_mock_robot.cpp
)

target_link_libraries(
    test_mock_robot

    PRIVATE
        booster_t2_core
)



add_executable(
    test_health_monitor
    tests/test_health_monitor.cpp
)

target_link_libraries(
    test_health_monitor
    PRIVATE
        booster_t2_core
)

add_executable(
    test_state_store
    tests/test_state_store.cpp
)

target_link_libraries(
    test_state_store
    PRIVATE
        booster_t2_core
)

add_executable(
    test_booster_sdk_robot
    tests/test_booster_sdk_robot.cpp
)

target_link_libraries(
    test_booster_sdk_robot

    PRIVATE
        booster_t2_core
)


add_executable(
    test_diagnostics
    tests/test_diagnostics.cpp
)

target_link_libraries(
    test_diagnostics
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_diagnostics
    tools/booster_diagnostics.cpp
)

target_link_libraries(
    booster_diagnostics
    PRIVATE
        booster_t2_core
)


add_executable(
    test_config_loader
    tests/test_config_loader.cpp
)

target_link_libraries(
    test_config_loader
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_profile
    tools/booster_profile.cpp
)

target_link_libraries(
    booster_profile
    PRIVATE
        booster_t2_core
)


add_executable(
    test_application_factory
    tests/test_application_factory.cpp
)

target_link_libraries(
    test_application_factory
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_app
    tools/booster_app.cpp
)

target_link_libraries(
    booster_app
    PRIVATE
        booster_t2_core
)


add_executable(
    test_discovery_model
    tests/test_discovery_model.cpp
)

target_link_libraries(
    test_discovery_model
    PRIVATE
        booster_t2_core
)
