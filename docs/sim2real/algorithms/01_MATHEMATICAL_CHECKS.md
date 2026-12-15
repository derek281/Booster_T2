# Mathematical checks and reproducible examples

## Named mapping

Suppose the incoming vector is (knee, hip) with positions (0.20, -0.10) rad. The target order (hip, knee) yields (-0.10, 0.20) rad. With calibrated knee sign -1 and zero offset 0.05 rad it becomes -0.15 rad. The derivative uses the sign with no offset. This is a teaching example, never a T2 calibration. Implement name lookup first, then unit conversion and affine calibration, finally verify position and derivative limits.

## Frames and orientation

For a base facing world +y, a world velocity (0, 1, 0) m/s becomes (1, 0, 0) m/s in the base. That is multiplication by the transpose of the active base-to-world rotation matrix. Verify determinant +1, orthogonality and quaternion normalization when using rotations. Use a full transform for positions, as translation cannot be represented by a rotation alone. Validate optical-axis conventions by looking at measured calibration and the actual frame tree.

## Time and finite differencing

If position changes 0.02 rad over 0.1 s, the finite-difference velocity is 0.2 rad/s; the estimate becomes unreliable as timestamps bunch up or stall. Reject nonpositive time intervals, use measured source stamps, and reset history on epoch changes. Time skew between depth and a moving head TF creates position error even when individual messages look plausible.

## Policy and intent tests

For an illustrative position-offset mapping with nominal 0.3 rad, scale 0.4 rad and dimensionless action -0.5, the simulator target is 0.1 rad. A vendor walking command instead conveys base-frame translation rate and yaw rate; it is neither a target joint position nor a torque. The student's test should fail when the units or action shape are intentionally changed. Never replay the numerical example on the robot.
