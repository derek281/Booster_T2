# Physical state reception

1. Match the approved firmware, SDK ABI, ROS distribution, wired interface and DDS domains using the physical commissioning guide.
2. Inventory message name/type, middleware and QoS via read-only discovery. Confirm topic publisher, data rate, original sensor clock and frame. If firmware only offers native DDS, verify the corresponding typed read-only probe before proposing a converter.
3. Normalize feedback into robot identity and configuration revision, clock identifier, capture stamp, receipt time, joint names/position/velocity, IMU, base pose/twist, validity flags and optional uncertainties. Keep missing fields explicit.
4. Reject duplicates, incomplete vectors and stale data; separate source age from arrival timeout and verify source epoch on reconnection. Do not fabricate a zero velocity or odometry observation when the signal is missing.
5. Compare with an explicitly named simulator recording and record measured numeric differences without actuation.

The current package accepts JointState. It does not ingest all of these fields or perform a verified vendor DDS conversion. A native probe validates observation only.
