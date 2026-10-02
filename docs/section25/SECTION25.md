# Booster T2 Section 25

## Built-in motion/action validation

Section 25 adds an application-level validation layer.

It does not implement a custom motion controller.

It does not replace Booster safety or Booster's internal state machine.

Architecture:

    application request
            |
            v
    ActionValidator
            |
            +-- T2 capability check
            +-- project-policy check
            +-- command-enable check
            +-- explicit execute check
            +-- B1LocoClient service check
            +-- robot mode known check
            +-- action/mode compatibility check
            +-- artifact check
            +-- trajectory-ID check
            +-- factory configuration verification
            |
            v
        AUTHORIZED
          or
        BLOCKED

Possible validation results:

    AUTHORIZED

    BLOCKED_UNSUPPORTED_T2
    BLOCKED_POLICY
    BLOCKED_ALREADY_COVERED

    BLOCKED_COMMANDS_DISABLED
    BLOCKED_EXECUTE_NOT_CONFIRMED

    BLOCKED_SERVICE_UNAVAILABLE
    BLOCKED_MODE_UNKNOWN
    BLOCKED_MODE_UNACCEPTABLE

    BLOCKED_MISSING_ARTIFACT
    BLOCKED_MISSING_TID
    BLOCKED_CONFIGURATION_UNVERIFIED

The validator consumes the Section 24 capability catalog.

## Important distinctions

### Supported does not mean executable immediately

For example:

    LoadCustomTrainedTraj

is T2-supported but needs a valid CustomTrainedTraj artifact.

    ActivateCustomTrainedTraj
    UnloadCustomTrainedTraj

require a valid service-assigned trajectory ID.

### Configuration-dependent APIs

The following are not treated as verified T2 actions merely because
the RPC exists:

    Shoot
    VisualKick
    EnterWBCGait
    ExitWBCGait

They require independent confirmation that the configured underlying
motion exists and is reachable.

### Project-policy exclusions

UpperBodyCustomControl is blocked even though the SDK exposes it on T2.

Reason:

It requires the matching model-specific low-level joint-command path,
which is outside this project's architecture.

Not used:

    LowCmd
    rt/joint_ctrl
    ArmController
    custom gait controller
    custom arm controller
    custom replacement motion controller

## Real probe policy

The real Section 25 probe is status-only.

It may call:

    WaitForService()
    GetMode()

It must not call an action API.

