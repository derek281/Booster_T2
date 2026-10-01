# Booster T2 Section 12

## Standing / Posture APIs

Section 12 uses only the official high-level B1LocoClient.

Implemented commands:

    ChangeMode(RobotMode::kPrepare)

    GetUp()

Verification:

    GetMode()

    GetStatus()

No custom motion controller is implemented.

No low-level motor commands are published.

No rt/joint_ctrl publisher is created.

## kPrepare

Prepare mode is the Booster standing / preparation mode.

## GetUp

GetUp invokes the robot-side built-in get-up behavior.

Section 12 does not implement a custom recovery controller.

## Safety gate

Physical commands require explicit:

    --execute

Without --execute the real probe only initializes B1LocoClient,
waits for the service, and reads status.

