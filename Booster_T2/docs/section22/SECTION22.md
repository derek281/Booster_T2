# Booster T2 Section 22

## Official gripper control

Command path:

    application
       |
       v
    B1LocoClient::ControlGripper
       |
       v
    Booster built-in gripper service

Supported model:

    K1 | T1 | T2

GripperControlMode:

    kPosition = 0
    kForce    = 1

B1 HandIndex:

    kLeftHand  = 0
    kRightHand = 1

Do not confuse these with common frame IDs 2/3.

Scaled ranges documented by SDK:

    position  0..1000
    force     50..1000
    speed     1..1000

For Inspire EG2-4C2:

    position 0..1000 ~= 0..77 mm
    force    0..1000 ~= 0..2 kg
    speed    scaled / dimensionless

Values are device-specific scaling factors.

Hardware requirements:

    GetHands() must succeed.
    Compatible installed gripper required.
    Damping mode is not accepted by server.

Real probe:

    status-only by default

Physical ControlGripper requires:

    --execute
    --compatible-gripper-confirmed

No use of:

    LowCmd
    rt/joint_ctrl
    ArmController
    direct motor control
    custom gripper controller

