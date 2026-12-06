# Booster T2 Section 24

## Extended built-in action capability catalog

Section 24 is read-only.

It does not execute actions.

### Already implemented

- WaveHand
- Handshake
- HandOnChestGreeting
- WholeBodyDance

These are covered by Section 20.

### T2-supported actions

- LieDown
- GetUp with GetUpVersion::kV1
- GetUpWithMode with walking + kV1
- GetTrainedTrajStatus

### T2-supported trained trajectory management

- LoadCustomTrainedTraj
- ActivateCustomTrainedTraj
- UnloadCustomTrainedTraj

These APIs are supported on K1 and T2.

Execution is not attempted in Section 24 because loading a trained trajectory
requires a valid CustomTrainedTraj object containing the trajectory/model
artifact and matching gains, scales, and joint-order configuration.

Load API:

    int32_t LoadCustomTrainedTraj(
        const CustomTrainedTraj& traj,
        std::string& tid)

The service returns a trajectory ID.

Activation:

    ActivateCustomTrainedTraj(tid)

Unload:

    UnloadCustomTrainedTraj(tid)

Read-only status:

    GetTrainedTrajStatus(response)

### Not supported on T2

- GetUpVersion::kV2
- GetUpWithMode soccer target
- RecordTrajectory
- ReplayTrajectory
- Dance (K1/T1 upper-body Dance API)
- LionDancePrepare
- LionDanceStart
- LionDanceMove

T2 whole-body dances are handled by WholeBodyDance and were implemented
in Section 20.

### Configuration-dependent

- Shoot
- VisualKick
- EnterWBCGait
- ExitWBCGait

These APIs are not treated as verified T2 capabilities merely because the
RPC handler lacks a model-name gate. Their underlying configured motion must
exist and be reachable.

### Excluded by project architecture

UpperBodyCustomControl is cataloged but not executed.

Although the SDK exposes it for T2, the API requires the matching
model-specific low-level joint command path.

This project intentionally does not use:

- LowCmd
- rt/joint_ctrl
- ArmController
- custom gait controller
- custom arm controller
- custom replacement motion controller

### Separate sections

- locomotion: Sections 13-17
- head: Section 18
- arm state: Section 19
- Cartesian end effector: Section 21
- gripper: Section 22
- dexterous hand: Section 23

