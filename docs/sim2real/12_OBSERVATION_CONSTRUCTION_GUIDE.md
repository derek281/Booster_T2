# Observation construction

A typical locomotion observation concatenates base angular velocity, gravity projection, desired body velocity, joint position error, joint velocity, previous action and temporal history. This is an illustrative schema. The installed upstream simulator controller's trained observation vector must be recovered from the exact loaded release and configuration. A camera or ROS wrapper cannot infer that layout from input tensor length.

For normalization use $z_i=(x_i-\mu_i)/\sigma_i$ and clipping only if the trained model defines it. Reject nonfinite values, unavailable required fields, unsuitable units and sequence gaps. Construct all state components for a shared time on an agreed clock, retain source and receipt stamps and reset history on mode or epoch changes. The current Capture node records joint feedback only.
