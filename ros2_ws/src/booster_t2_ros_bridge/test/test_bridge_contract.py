#!/usr/bin/env python3

from pathlib import Path
import sys


root = (
    Path(__file__)
    .resolve()
    .parents[4]
)

package = (
    root
    / "ros2_ws"
    / "src"
    / "booster_t2_ros_bridge"
)

node = (
    package
    / "src"
    / "booster_t2_bridge_node.cpp"
)

text = node.read_text()


required = [
    '/booster_t2/bridge/status',
    '/booster_t2/bridge/capabilities',
    '/booster_t2/bridge/get_status',
    'SetExecutionEnabled(',
    'false',
    'create_publisher',
    'create_service',
]


failed = 0


for token in required:

    if token in text:

        print(
            f"[PASS] required contract: {token}"
        )

    else:

        print(
            f"[FAIL] missing contract: {token}"
        )

        failed += 1


forbidden = [
    "B1LocoClient",
    "LowCmd",
    "rt/joint_ctrl",
    "ArmController",
    "ChannelPublisher",
    "CreateSendChannel",
    "MoveCommand(",
    "ChangeMode(",
    "ControlGripper(",
    "ControlDexterousHand(",
]


for token in forbidden:

    if token in text:

        print(
            f"[FAIL] prohibited API: {token}"
        )

        failed += 1

    else:

        print(
            f"[PASS] prohibited API absent: {token}"
        )


if "create_subscription" in text:

    print(
        "[FAIL] Section 34 must not expose command subscription"
    )

    failed += 1

else:

    print(
        "[PASS] no command subscription"
    )


if failed == 0:

    print(
        "[PASS] Section 34 ROS 2 bridge contract"
    )

    sys.exit(0)


print(
    f"[FAIL] Section 34 contract failures={failed}"
)

sys.exit(1)
