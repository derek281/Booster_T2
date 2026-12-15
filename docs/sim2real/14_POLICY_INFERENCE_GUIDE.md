# Policy inference

The local walking wrapper instantiates imported T2WalkTaskCfg and MujocoController and calls policy_step after update_state. It checks joint/actuator order and physics decimation, applies targets via ctrl_step, and stops the demo on detected fall. Determine actual checkpoint from the selected upstream config and runtime before identifying its format, preprocessing, exact schema or scale. Preserve a hash and version of the full deployment artifacts. A YOLO .pt file is not a locomotion checkpoint.

Before any future transfer, replay deterministic inputs, compare model outputs by index with the original, measure timing percentiles and test dropout and history reset. If physical sensors cannot supply the model contract, keep the policy in MuJoCo and use vendor walking intent on hardware.
