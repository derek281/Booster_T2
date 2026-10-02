# Booster T2 Section 23

## Dexterous-hand control

Official command path:

    application
        |
        v
    B1LocoClient::ControlDexterousHand
        |
        v
    Booster built-in dexterous-hand service

Supported robot models documented by SDK:

    K1 | T1 | T2

RPC:

    ControlDexterousHand(
        vector<DexterousFingerParameter>,
        HandIndex,
        BoosterHandType)

DexterousFingerParameter fields:

    seq
    angle
    force
    speed

Verified Inspire RH56 contract:

    six axes
    seq 0..5
    angle 0..1000

Do not assign anatomical finger names to seq 0..5
until Booster documentation explicitly establishes that mapping.

Official SDK HandGrasp profile:

    seq   = 0..5
    angle = 350
    force = 400
    speed = 800

This Section 23 implementation intentionally uses that
official profile for physical testing.

Hand types declared by SDK:

    kInspireHand      = 0
    kInspireTouchHand = 2
    kRevoHand         = 3

Only kInspireHand is enabled for Section 23 execution because
the inspection did not establish portable force/speed semantics
for Inspire Touch and Revo.

GetHands() must succeed before physical execution.

Commands are refused by Booster while the robot is in damping mode.

Physical real probe is status-only by default.

Execution requires both:

    --execute
    --compatible-inspire-confirmed

Not used:

    LowCmd
    rt/joint_ctrl
    ArmController
    UpperBodyCustomControl
    direct finger motor commands
    custom hand controller

