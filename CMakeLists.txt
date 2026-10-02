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
    src/core/discovery.cpp    src/core/mock_discovery.cpp    src/core/booster_discovery.cpp    src/core/discovery_service.cpp    src/core/identity_store.cpp    src/core/discovery_formatter.cpp    src/core/robot_mode_status.cpp    src/core/mock_mode_status_provider.cpp    src/core/mode_status_store.cpp    src/core/mode_status_formatter.cpp    src/core/mode_status_service.cpp    src/core/low_level_state.cpp    src/core/mock_low_level_state_source.cpp    src/core/low_level_state_store.cpp    src/core/low_level_state_monitor.cpp    src/core/low_level_state_formatter.cpp    src/core/low_level_state_service.cpp    src/core/imu_state.cpp    src/core/mock_imu_source.cpp    src/core/imu_store.cpp    src/core/imu_monitor.cpp    src/core/imu_validator.cpp    src/core/imu_formatter.cpp    src/core/imu_service.cpp    src/core/odometry_state.cpp    src/core/mock_odometry_source.cpp    src/core/odometry_store.cpp    src/core/odometry_monitor.cpp    src/core/odometry_validator.cpp    src/core/odometry_continuity.cpp    src/core/odometry_formatter.cpp    src/core/odometry_service.cpp    src/core/remote_controller_state.cpp    src/core/mock_remote_controller_source.cpp    src/core/remote_controller_store.cpp    src/core/remote_controller_monitor.cpp    src/core/remote_controller_validator.cpp    src/core/remote_controller_formatter.cpp    src/core/remote_controller_service.cpp    src/core/posture_control.cpp    src/core/posture_gate.cpp    src/core/mock_posture_controller.cpp    src/core/posture_store.cpp    src/core/posture_formatter.cpp    src/core/posture_service.cpp    src/core/linear_motion.cpp    src/core/linear_motion_gate.cpp    src/core/linear_motion_validator.cpp    src/core/mock_linear_motion_controller.cpp    src/core/linear_motion_store.cpp    src/core/linear_motion_formatter.cpp    src/core/linear_motion_service.cpp    src/core/lateral_motion.cpp    src/core/lateral_motion_gate.cpp    src/core/lateral_motion_validator.cpp    src/core/mock_lateral_motion_controller.cpp    src/core/lateral_motion_store.cpp    src/core/lateral_motion_formatter.cpp    src/core/lateral_motion_service.cpp    src/core/turning_motion.cpp    src/core/turning_motion_gate.cpp    src/core/turning_motion_validator.cpp    src/core/mock_turning_motion_controller.cpp    src/core/turning_motion_store.cpp    src/core/turning_motion_formatter.cpp    src/core/turning_motion_service.cpp    src/core/omni_motion.cpp    src/core/omni_motion_gate.cpp    src/core/omni_motion_validator.cpp    src/core/mock_omni_motion_controller.cpp    src/core/omni_motion_store.cpp    src/core/omni_motion_formatter.cpp    src/core/omni_motion_service.cpp    src/core/locomotion_supervisor.cpp    src/core/locomotion_supervisor_formatter.cpp    src/core/locomotion_watchdog.cpp    src/core/head_control.cpp    src/core/head_control_gate.cpp    src/core/head_control_validator.cpp    src/core/mock_head_controller.cpp    src/core/head_control_store.cpp    src/core/head_control_formatter.cpp    src/core/head_control_service.cpp    src/core/arm_state.cpp    src/core/mock_arm_state_source.cpp    src/core/arm_state_validator.cpp    src/core/arm_state_store.cpp    src/core/arm_state_monitor.cpp    src/core/arm_state_formatter.cpp    src/core/arm_state_service.cpp    src/core/builtin_action.cpp    src/core/builtin_action_gate.cpp    src/core/mock_builtin_action_controller.cpp    src/core/builtin_action_store.cpp    src/core/builtin_action_formatter.cpp    src/core/builtin_action_service.cpp    src/core/end_effector_capability.cpp    src/core/t2_end_effector_capabilities.cpp    src/core/end_effector_guard.cpp    src/core/end_effector_formatter.cpp    src/core/end_effector_service.cpp    src/core/gripper_control.cpp    src/core/gripper_validator.cpp    src/core/gripper_gate.cpp    src/core/mock_gripper_controller.cpp    src/core/gripper_store.cpp    src/core/gripper_formatter.cpp    src/core/gripper_service.cpp    src/core/dexterous_hand.cpp    src/core/dexterous_hand_validator.cpp    src/core/dexterous_hand_gate.cpp    src/core/mock_dexterous_hand_controller.cpp    src/core/dexterous_hand_store.cpp    src/core/dexterous_hand_formatter.cpp    src/core/dexterous_hand_service.cpp    src/core/extended_action_capability.cpp    src/core/extended_action_formatter.cpp    src/core/action_validation.cpp    src/core/action_validator.cpp    src/core/action_validation_store.cpp    src/core/action_validation_formatter.cpp    src/core/action_validation_service.cpp    src/core/action_sequence.cpp    src/core/mock_action_sequence_backend.cpp    src/core/action_sequence_executor.cpp    src/core/action_sequence_store.cpp    src/core/action_sequence_formatter.cpp    src/core/trained_trajectory.cpp    src/core/trained_trajectory_validator.cpp    src/core/mock_trained_trajectory_backend.cpp    src/core/trained_trajectory_service.cpp    src/core/trained_trajectory_formatter.cpp    src/core/keyboard_teleop.cpp    src/core/keyboard_teleop_mapper.cpp    src/core/keyboard_teleop_evaluator.cpp    src/core/keyboard_teleop_formatter.cpp    src/core/gamepad_teleop.cpp    src/core/gamepad_axis.cpp    src/core/gamepad_teleop_mapper.cpp    src/core/gamepad_teleop_evaluator.cpp    src/core/linux_gamepad.cpp    src/core/gamepad_teleop_formatter.cpp    src/core/telemetry_record.cpp    src/core/telemetry_validator.cpp    src/core/telemetry_formatter.cpp    src/core/telemetry_logger.cpp

    src/core/replay_data.cpp
    src/core/replay_loader.cpp
    src/core/replay_validator.cpp
    src/core/replay_engine.cpp
    src/core/replay_formatter.cpp

    src/core/application_state_machine.cpp
    src/core/application_state_formatter.cpp

    src/core/booster_t2_wrapper.cpp
    src/core/booster_t2_wrapper_formatter.cpp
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

# ============================================================
# Section 06 - SDK initialization and robot discovery
# ============================================================

add_executable(
    test_discovery
    tests/test_discovery.cpp
)

target_link_libraries(
    test_discovery
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_discover
    tools/booster_discover.cpp
)

target_link_libraries(
    booster_discover
    PRIVATE
        booster_t2_core
)


# ============================================================
# Section 06-08 ~ 06-11
# Real Booster T2 read-only DDS probe
# Compile now; execute only with physical T2.
# ============================================================

add_executable(
    booster_real_readonly_probe
    tools/booster_real_readonly_probe.cpp
)

target_include_directories(
    booster_real_readonly_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_readonly_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 07 - Robot mode and status APIs
# ============================================================

add_executable(
    test_mode_status
    tests/test_mode_status.cpp
)

target_link_libraries(
    test_mode_status
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_mode_status
    tools/booster_mode_status.cpp
)

target_link_libraries(
    booster_mode_status
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_mode_status_probe
    tools/booster_real_mode_status_probe.cpp
)

target_include_directories(
    booster_real_mode_status_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_mode_status_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 08 - Low-level state monitoring
# ============================================================

add_executable(
    test_low_level_state
    tests/test_low_level_state.cpp
)

target_link_libraries(
    test_low_level_state
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_low_state
    tools/booster_low_state.cpp
)

target_link_libraries(
    booster_low_state
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_low_state_probe
    tools/booster_real_low_state_probe.cpp
)

target_include_directories(
    booster_real_low_state_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_low_state_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 09 - IMU monitoring and validation
# ============================================================

add_executable(
    test_imu
    tests/test_imu.cpp
)

target_link_libraries(
    test_imu
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_imu
    tools/booster_imu.cpp
)

target_link_libraries(
    booster_imu
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_imu_probe
    tools/booster_real_imu_probe.cpp
)

target_include_directories(
    booster_real_imu_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_imu_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 10 - Odometry / pose monitoring
# ============================================================

add_executable(
    test_odometry
    tests/test_odometry.cpp
)

target_link_libraries(
    test_odometry
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_odometry
    tools/booster_odometry.cpp
)

target_link_libraries(
    booster_odometry
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_odometry_probe
    tools/booster_real_odometry_probe.cpp
)

target_include_directories(
    booster_real_odometry_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_odometry_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 11 - Remote controller / gamepad monitoring
# ============================================================

add_executable(
    test_remote_controller
    tests/test_remote_controller.cpp
)

target_link_libraries(
    test_remote_controller
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_remote_controller
    tools/booster_remote_controller.cpp
)

target_link_libraries(
    booster_remote_controller
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_remote_controller_probe
    tools/booster_real_remote_controller_probe.cpp
)

target_include_directories(
    booster_real_remote_controller_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_remote_controller_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 12 - Standing / posture APIs
# ============================================================

add_executable(
    test_posture
    tests/test_posture.cpp
)

target_link_libraries(
    test_posture
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_posture
    tools/booster_posture.cpp
)

target_link_libraries(
    booster_posture
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_posture_probe
    tools/booster_real_posture_probe.cpp
)

target_include_directories(
    booster_real_posture_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_posture_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 13 - Forward / backward locomotion
# ============================================================

add_executable(
    test_linear_motion
    tests/test_linear_motion.cpp
)

target_link_libraries(
    test_linear_motion
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_linear_motion
    tools/booster_linear_motion.cpp
)

target_link_libraries(
    booster_linear_motion
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_linear_motion_probe
    tools/booster_real_linear_motion_probe.cpp
)

target_include_directories(
    booster_real_linear_motion_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_linear_motion_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 14 - Lateral locomotion
# ============================================================

add_executable(
    test_lateral_motion
    tests/test_lateral_motion.cpp
)

target_link_libraries(
    test_lateral_motion
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_lateral_motion
    tools/booster_lateral_motion.cpp
)

target_link_libraries(
    booster_lateral_motion
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_lateral_motion_probe
    tools/booster_real_lateral_motion_probe.cpp
)

target_include_directories(
    booster_real_lateral_motion_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_lateral_motion_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 15 - Turning / yaw locomotion
# ============================================================

add_executable(
    test_turning_motion
    tests/test_turning_motion.cpp
)

target_link_libraries(
    test_turning_motion
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_turning_motion
    tools/booster_turning_motion.cpp
)

target_link_libraries(
    booster_turning_motion
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_turning_motion_probe
    tools/booster_real_turning_motion_probe.cpp
)

target_include_directories(
    booster_real_turning_motion_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_turning_motion_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 16 - Omnidirectional locomotion
# ============================================================

add_executable(
    test_omni_motion
    tests/test_omni_motion.cpp
)

target_link_libraries(
    test_omni_motion
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_omni_motion
    tools/booster_omni_motion.cpp
)

target_link_libraries(
    booster_omni_motion
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_omni_motion_probe
    tools/booster_real_omni_motion_probe.cpp
)

target_include_directories(
    booster_real_omni_motion_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_omni_motion_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 17 - Locomotion command supervisory gating
# ============================================================

add_executable(
    test_locomotion_supervisor
    tests/test_locomotion_supervisor.cpp
)

target_link_libraries(
    test_locomotion_supervisor
    PRIVATE
        booster_t2_core
)

add_executable(
    test_speed_limits
    tests/test_speed_limits.cpp
)

target_link_libraries(
    test_speed_limits
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_locomotion_supervisor
    tools/booster_locomotion_supervisor.cpp
)

target_link_libraries(
    booster_locomotion_supervisor
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_supervised_motion_probe
    tools/booster_real_supervised_motion_probe.cpp
)

target_include_directories(
    booster_real_supervised_motion_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_supervised_motion_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 18 - Head control
# ============================================================

add_executable(
    test_head_control
    tests/test_head_control.cpp
)

target_link_libraries(
    test_head_control
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_head_control
    tools/booster_head_control.cpp
)

target_link_libraries(
    booster_head_control
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_head_control_probe
    tools/booster_real_head_control_probe.cpp
)

target_include_directories(
    booster_real_head_control_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_head_control_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 19 - Read-only T2 arm state
# ============================================================

add_executable(
    test_arm_state
    tests/test_arm_state.cpp
)

target_link_libraries(
    test_arm_state
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_arm_state
    tools/booster_arm_state.cpp
)

target_link_libraries(
    booster_arm_state
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_arm_state_probe
    tools/booster_real_arm_state_probe.cpp
)

target_include_directories(
    booster_real_arm_state_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_arm_state_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 20 - Official T2 built-in upper-body actions
# ============================================================

add_executable(
    test_builtin_action
    tests/test_builtin_action.cpp
)

target_link_libraries(
    test_builtin_action
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_builtin_action
    tools/booster_builtin_action.cpp
)

target_link_libraries(
    booster_builtin_action
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_builtin_action_probe
    tools/booster_real_builtin_action_probe.cpp
)

target_include_directories(
    booster_real_builtin_action_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_builtin_action_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 21 - T2 end-effector capability guard
# ============================================================

add_executable(
    test_end_effector_capability
    tests/test_end_effector_capability.cpp
)

target_link_libraries(
    test_end_effector_capability
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_end_effector_capability
    tools/booster_end_effector_capability.cpp
)

target_link_libraries(
    booster_end_effector_capability
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_end_effector_probe
    tools/booster_real_end_effector_probe.cpp
)

target_include_directories(
    booster_real_end_effector_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_end_effector_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 22 - T2 gripper control
# ============================================================

add_executable(
    test_gripper_control
    tests/test_gripper_control.cpp
)

target_link_libraries(
    test_gripper_control
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_gripper
    tools/booster_gripper.cpp
)

target_link_libraries(
    booster_gripper
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_gripper_probe
    tools/booster_real_gripper_probe.cpp
)

target_include_directories(
    booster_real_gripper_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_gripper_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 23 - T2 dexterous-hand control
# ============================================================

add_executable(
    test_dexterous_hand
    tests/test_dexterous_hand.cpp
)

target_link_libraries(
    test_dexterous_hand
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_dexterous_hand
    tools/booster_dexterous_hand.cpp
)

target_link_libraries(
    booster_dexterous_hand
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_dexterous_hand_probe
    tools/booster_real_dexterous_hand_probe.cpp
)

target_include_directories(
    booster_real_dexterous_hand_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_dexterous_hand_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 24 - extended built-in action capability catalog
# ============================================================

add_executable(
    test_extended_action_capability
    tests/test_extended_action_capability.cpp
)

target_link_libraries(
    test_extended_action_capability
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_extended_action_catalog
    tools/booster_extended_action_catalog.cpp
)

target_link_libraries(
    booster_extended_action_catalog
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_extended_action_probe
    tools/booster_real_extended_action_probe.cpp
)

target_include_directories(
    booster_real_extended_action_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_extended_action_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 25 - built-in motion/action validation
# ============================================================

add_executable(
    test_action_validation
    tests/test_action_validation.cpp
)

target_link_libraries(
    test_action_validation
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_action_validator
    tools/booster_action_validator.cpp
)

target_link_libraries(
    booster_action_validator
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_action_validation_probe
    tools/booster_real_action_validation_probe.cpp
)

target_include_directories(
    booster_real_action_validation_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_action_validation_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 26 - action / behavior sequencing
# ============================================================

add_executable(
    test_action_sequence
    tests/test_action_sequence.cpp
)

target_link_libraries(
    test_action_sequence
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_action_sequence
    tools/booster_action_sequence.cpp
)

target_link_libraries(
    booster_action_sequence
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_action_sequence_probe
    tools/booster_real_action_sequence_probe.cpp
)

target_include_directories(
    booster_real_action_sequence_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_action_sequence_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 27 - custom trained trajectory lifecycle
# ============================================================

add_executable(
    test_trained_trajectory
    tests/test_trained_trajectory.cpp
)

target_link_libraries(
    test_trained_trajectory
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_trained_trajectory
    tools/booster_trained_trajectory.cpp
)

target_link_libraries(
    booster_trained_trajectory
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_trained_trajectory_probe
    tools/booster_real_trained_trajectory_probe.cpp
)

target_include_directories(
    booster_real_trained_trajectory_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_trained_trajectory_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 28 - keyboard teleoperation
# ============================================================

add_executable(
    test_keyboard_teleop
    tests/test_keyboard_teleop.cpp
)

target_link_libraries(
    test_keyboard_teleop
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_keyboard_map
    tools/booster_keyboard_map.cpp
)

target_link_libraries(
    booster_keyboard_map
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_keyboard_teleop
    tools/booster_keyboard_teleop.cpp
)

target_link_libraries(
    booster_keyboard_teleop
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_real_keyboard_teleop_probe
    tools/booster_real_keyboard_teleop_probe.cpp
)

target_include_directories(
    booster_real_keyboard_teleop_probe
    PRIVATE
        ${BOOSTER_SDK_ROOT}/include
)

target_link_libraries(
    booster_real_keyboard_teleop_probe
    PRIVATE
        booster_t2_core
        ${BOOSTER_SDK_LIBRARY}
        Threads::Threads
        dl
        rt
)


# ============================================================
# Section 29 - gamepad teleoperation
# ============================================================

add_executable(
    test_gamepad_teleop
    tests/test_gamepad_teleop.cpp
)

target_link_libraries(
    test_gamepad_teleop
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_gamepad_map
    tools/booster_gamepad_map.cpp
)

target_link_libraries(
    booster_gamepad_map
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_gamepad_device_probe
    tools/booster_gamepad_device_probe.cpp
)

target_link_libraries(
    booster_gamepad_device_probe
    PRIVATE
        booster_t2_core
)


# ============================================================
# Section 30 - telemetry logger
# ============================================================

add_executable(
    test_telemetry_logger
    tests/test_telemetry_logger.cpp
)

target_link_libraries(
    test_telemetry_logger
    PRIVATE
        booster_t2_core
)

add_executable(
    booster_telemetry_logger
    tools/booster_telemetry_logger.cpp
)

target_link_libraries(
    booster_telemetry_logger
    PRIVATE
        booster_t2_core
)


add_executable(
    booster_replay
    tools/booster_replay.cpp
)

target_link_libraries(
    booster_replay
    booster_t2_core
)



# ============================================================
# Section 31 - data replay framework
# ============================================================

add_executable(
    test_replay_framework
    tests/test_replay_framework.cpp
)

target_link_libraries(
    test_replay_framework
    PRIVATE
        booster_t2_core
)


# ============================================================
# Section 32 - application state machine
# ============================================================

add_executable(
    test_application_state_machine
    tests/test_application_state_machine.cpp
)

target_link_libraries(
    test_application_state_machine
    PRIVATE
        booster_t2_core
)


add_executable(
    booster_state_machine
    tools/booster_state_machine.cpp
)

target_link_libraries(
    booster_state_machine
    PRIVATE
        booster_t2_core
)


# ============================================================
# Section 33 - reusable Booster T2 wrapper
# ============================================================

add_executable(
    test_booster_t2_wrapper
    tests/test_booster_t2_wrapper.cpp
)

target_link_libraries(
    test_booster_t2_wrapper
    PRIVATE
        booster_t2_core
)


add_executable(
    booster_wrapper_status
    tools/booster_wrapper_status.cpp
)

target_link_libraries(
    booster_wrapper_status
    PRIVATE
        booster_t2_core
)
