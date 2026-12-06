# Booster T2 Section 27

## Custom trained trajectory lifecycle

Official T2 lifecycle:

    CustomTrainedTraj
          |
          v
    LoadCustomTrainedTraj
          |
          v
         tid
          |
          v
    ActivateCustomTrainedTraj
          |
          v
    GetTrainedTrajStatus
          |
          v
    UnloadCustomTrainedTraj

## Official SDK contract

JointOrder:

    kMuJoCo   = 0
    kIsaacLab = 1

CustomModelParams:

    action_scale[]
    kp[]
    kd[]

Vectors are ordered according to the selected JointOrder.

CustomModel:

    file_path
    params[]
    joint_order

CustomTrainedTraj:

    traj_file_path
    model

Load response:

    tid

Activate / unload:

    tid

Runtime status:

    kIdle    = 0
    kRunning = 1

Status response:

    status
    traj_id

## Important validation policy

The Booster SDK does not publish a required trained-model vector length.

Although T2 has a 29-joint low-level JointIndexWith7DofArm layout,
Section 27 does NOT infer that trained-model action_scale/kp/kd arrays
must contain 29 entries.

Section 27 only requires:

    action_scale.size == kp.size == kd.size

inside each application parameter set.

This equality rule is an application consistency rule based on all three
arrays being documented as per-joint vectors. It is not represented as
a vendor-defined joint-count requirement.

The SDK allows multiple CustomModelParams entries.

## Artifact paths

The SDK requires model and trajectory paths visible/resolvable by the
robot service.

The inspected SDK does not specify mandatory file extensions.

Section 27 therefore does not enforce .pt, .onnx, .bin, or any other
extension.

## Real robot policy

Real Section 27 probe may call only:

    WaitForService
    GetTrainedTrajStatus

It does not call:

    LoadCustomTrainedTraj
    ActivateCustomTrainedTraj
    UnloadCustomTrainedTraj
    RecordTrajectory
    ReplayTrajectory

Physical trained-policy execution remains TEST LATER until an authentic,
known-compatible Booster T2 trajectory/model artifact and its exact
runtime parameter configuration are available.

## Excluded paths

    LowCmd
    rt/joint_ctrl
    ArmController
    UpperBodyCustomControl
    custom gait controller
    direct joint commands

