# Section 19 Real T2 Arm State Test

Read-only test:

    cd ~/robot_project/booster_t2/build

    ./booster_real_arm_state_probe <BOOSTER_INTERFACE> 0 5

Expected:

    topic=rt/low_state
    expected_t2_joint_count=29
    arm_joint_count=14
    left_arm_joint_count=7
    right_arm_joint_count=7
    command_publishers=0
    joint_ctrl_used=false
    read_only=true

If no T2 is connected:

    [REAL TEST NOT READY] No LowState messages received

No arm movement occurs during this test.

