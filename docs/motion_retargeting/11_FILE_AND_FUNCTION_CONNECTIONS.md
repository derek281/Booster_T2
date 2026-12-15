# File and function connections

setup.py registers bvh_retarget_node, live_pose_viewer and bvh_batch. Launch resolves parameters into the ROS preview node. Batch reads catalog, parses each BVH, invokes an existing retargeter, validates model addresses and writes NPZ plus manifest. Library preview opens NPZ without pickle, verifies the selected model and mode, reconstructs a timed motion object, and uses the same viewer/timer. No SDK transport is imported.
