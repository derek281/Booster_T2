# Testing and validation report

| Check | Result |
| --- | --- |
| Real T2 model import using local MuJoCo 3.10.0 | Passed |
| Synthetic two-frame full skeleton | Upper, lower and whole fit and export succeeded |
| Kinematic library reload | Passed for 10 upper, 12 lower and 22 whole-body joints |
| Approximate 60 Hz resampling | Produced 3 samples and preserved the recorded endpoints |
| Invalid BVH | Recorded as invalid, with nonzero partial-failure exit |
| Resume | Reused checksum-verified artifacts; modification time stayed unchanged |
| Actual CMU records | 0 processed; the historical file list records a missing dataset path |
| Dynamic and physical validation | Pending; these are visualization-only outputs |

Use the existing simulator Python environment and the actual model with `BOOSTER_T2_TEST_MODEL` set. The unit test source is `Booster_T2/ros2_ws/src/booster_t2_retarget/test/test_batch_preview.py`. No live robot interface was invoked.
