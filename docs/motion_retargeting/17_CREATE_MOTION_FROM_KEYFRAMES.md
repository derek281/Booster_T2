# Create a movement from keyframes

Start with a named joint and an approved simulator variant. Record neutral, midpoint and neutral keyframes with increasing seconds and radians, choose a slow interpolation for preview, then measure finite-difference velocity and check limits. Preserve the named joint order and matched model. Export only to a display artifact. A safe wave tutorial is linked from the index.

The installed `t2_trajectory` command now implements the JSON-to-NPZ workflow. A keyframe names its time in seconds and any changed joint positions in radians. It preserves omitted values, checks the model's position limits, and writes a separate kinematic preview artifact. For lower and whole modes it places the lowest sole above the configured floor in the pose model. That placement is a geometric construction.

[Runnable keyframe example](31_COMPLETE_COMMAND_REFERENCE.md#create-blend-and-inspect-a-new-motion)
