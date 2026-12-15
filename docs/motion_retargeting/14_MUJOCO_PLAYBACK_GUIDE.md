# MuJoCo playback

Launch bvh_retarget with model_path and exactly one of bvh_path, dataset_dir or library_path. The selector needs viewer true and lower or whole mode. The NPZ entry needs matching mode and model. Use speed to scale preview timing and loop only for repeatable clips. The timer interpolates angles, writes qpos and calls mj_forward; preview output appears on /booster_t2/retarget/joint_states.
