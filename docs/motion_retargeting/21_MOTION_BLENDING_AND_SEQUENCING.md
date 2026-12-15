# Blend and sequence movements

Match model, names/order, units and frame semantics before blending. Resample to a common timeline. Blend supported scalar joints with smoothstep 3u²−2u³ and orientation with shortest-path quaternion SLERP. Align start and end base pose and enforce contact schedules. Check angle, velocity, acceleration, floor clearance and transitions. A visual crossfade is not dynamic validation. The batch does not yet author or blend sequences automatically.

Use `t2_trajectory blend` to sequence artifacts produced for the same model and mode. The tool resamples to the selected rate. It fills the spacing between clips with cubic smoothstep weights, so the transition itself eases in and out. It preserves the surrounding sampled poses. Whole-body joins align the new clip's origin and heading to the previous endpoint, then apply its path relative to that placement. Matching endpoints does not establish continuous velocity or balance at the join.

[Runnable blend example](31_COMPLETE_COMMAND_REFERENCE.md#create-blend-and-inspect-a-new-motion)
