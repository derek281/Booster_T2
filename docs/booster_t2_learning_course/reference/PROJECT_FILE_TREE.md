# Project source tree

This tree enumerates tracked and non-ignored untracked files from Git at the beginning of the course. Runtime caches and ignored generated trees are outside this baseline.

```text
.
├── .gitignore
├── BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md
├── Booster_T2/
│   ├── .gitignore
│   ├── .vscode/
│   │   └── settings.json
│   ├── CMakeLists.txt
│   ├── README.md
│   ├── assets/
│   │   └── booster_assets/
│   │       ├── .gitignore
│   │       ├── LICENSE
│   │       ├── README.md
│   │       ├── motions/
│   │       │   └── K1/
│   │       │       ├── k1_fight_001.csv
│   │       │       └── k1_mj2_seg1.csv
│   │       ├── pyproject.toml
│   │       ├── robots/
│   │       │   ├── K1/
│   │       │   │   ├── K1_22dof.urdf
│   │       │   │   ├── K1_22dof.xml
│   │       │   │   ├── K1_22dof_parallel.xml
│   │       │   │   ├── K1_locomotion.urdf
│   │       │   │   └── meshes/
│   │       │   │       ├── Head_1.STL
│   │       │   │       ├── Head_2.STL
│   │       │   │       ├── Head_2_Collision.STL
│   │       │   │       ├── Head_2_ZED.STL
│   │       │   │       ├── K1_left_foot.STL
│   │       │   │       ├── K1logo.STL
│   │       │   │       ├── L1_XX_Ball.STL
│   │       │   │       ├── L1_X_Ball.STL
│   │       │   │       ├── L1_Y_Ball.STL
│   │       │   │       ├── L2_XX_Ball.STL
│   │       │   │       ├── L2_X_Ball.STL
│   │       │   │       ├── L2_Y_Ball.STL
│   │       │   │       ├── Left_Ankle_Cross.STL
│   │       │   │       ├── Left_Arm_1.STL
│   │       │   │       ├── Left_Arm_2.STL
│   │       │   │       ├── Left_Arm_3.STL
│   │       │   │       ├── Left_Arm_4.STL
│   │       │   │       ├── Left_Crank_Down.STL
│   │       │   │       ├── Left_Crank_Up.STL
│   │       │   │       ├── Left_Foot.STL
│   │       │   │       ├── Left_Foot_Collision.STL
│   │       │   │       ├── Left_Foot_old.STL
│   │       │   │       ├── Left_Hip_Pitch.STL
│   │       │   │       ├── Left_Hip_Roll.STL
│   │       │   │       ├── Left_Hip_Yaw.STL
│   │       │   │       ├── Left_Link_Long.STL
│   │       │   │       ├── Left_Link_Short.STL
│   │       │   │       ├── Left_Shank.STL
│   │       │   │       ├── R1_XX_Ball.STL
│   │       │   │       ├── R1_X_Ball.STL
│   │       │   │       ├── R1_Y_Ball.STL
│   │       │   │       ├── R2_XX_Ball.STL
│   │       │   │       ├── R2_X_Ball.STL
│   │       │   │       ├── R2_Y_Ball.STL
│   │       │   │       ├── Right_Ankle_Cross.STL
│   │       │   │       ├── Right_Arm_1.STL
│   │       │   │       ├── Right_Arm_2.STL
│   │       │   │       ├── Right_Arm_3.STL
│   │       │   │       ├── Right_Arm_4.STL
│   │       │   │       ├── Right_Crank_Down.STL
│   │       │   │       ├── Right_Crank_Up.STL
│   │       │   │       ├── Right_Foot.STL
│   │       │   │       ├── Right_Foot_Collision.STL
│   │       │   │       ├── Right_Foot_old.STL
│   │       │   │       ├── Right_Hip_Pitch.STL
│   │       │   │       ├── Right_Hip_Roll.STL
│   │       │   │       ├── Right_Hip_Yaw.STL
│   │       │   │       ├── Right_Link_Long.STL
│   │       │   │       ├── Right_Link_Short.STL
│   │       │   │       ├── Right_Shank.STL
│   │       │   │       ├── Trunk.STL
│   │       │   │       └── Trunk_Collision.STL
│   │       │   ├── T1/
│   │       │   │   ├── T1_23dof.urdf
│   │       │   │   ├── T1_23dof.xml
│   │       │   │   ├── T1_23dof_parallel.xml
│   │       │   │   ├── T1_29dof.urdf
│   │       │   │   ├── T1_locomotion.urdf
│   │       │   │   ├── T1_locomotion.xml
│   │       │   │   └── meshes/
│   │       │   │       ├── AL1.STL
│   │       │   │       ├── AL2.STL
│   │       │   │       ├── AL3.STL
│   │       │   │       ├── AL4.STL
│   │       │   │       ├── AL5.STL
│   │       │   │       ├── AL6.STL
│   │       │   │       ├── AL7.STL
│   │       │   │       ├── AR1.STL
│   │       │   │       ├── AR2.STL
│   │       │   │       ├── AR3.STL
│   │       │   │       ├── AR4.STL
│   │       │   │       ├── AR5.STL
│   │       │   │       ├── AR6.STL
│   │       │   │       ├── AR7.STL
│   │       │   │       ├── Ankle_Cross_Left.STL
│   │       │   │       ├── Ankle_Cross_Right.STL
│   │       │   │       ├── Crank_Down_Left.STL
│   │       │   │       ├── Crank_Down_Right.STL
│   │       │   │       ├── Crank_Up_Left.STL
│   │       │   │       ├── Crank_Up_Right.STL
│   │       │   │       ├── Down_Left_XX_Ball.STL
│   │       │   │       ├── Down_Left_X_Ball.STL
│   │       │   │       ├── Down_Left_Y_Ball.STL
│   │       │   │       ├── Down_Right_XX_Ball.STL
│   │       │   │       ├── Down_Right_X_Ball.STL
│   │       │   │       ├── Down_Right_Y_Ball.STL
│   │       │   │       ├── H1.STL
│   │       │   │       ├── H2.STL
│   │       │   │       ├── Hip_Pitch_Left.STL
│   │       │   │       ├── Hip_Pitch_Right.STL
│   │       │   │       ├── Hip_Roll_Left.STL
│   │       │   │       ├── Hip_Roll_Right.STL
│   │       │   │       ├── Hip_Yaw_Left.STL
│   │       │   │       ├── Hip_Yaw_Right.STL
│   │       │   │       ├── Link_Long_Left.STL
│   │       │   │       ├── Link_Long_Right.STL
│   │       │   │       ├── Link_Short_Left.STL
│   │       │   │       ├── Link_Short_Right.STL
│   │       │   │       ├── Logo.STL
│   │       │   │       ├── Shank_Left.STL
│   │       │   │       ├── Shank_Right.STL
│   │       │   │       ├── Trunk.STL
│   │       │   │       ├── Up_Left_XX_Ball.STL
│   │       │   │       ├── Up_Left_X_Ball.STL
│   │       │   │       ├── Up_Left_Y_Ball.STL
│   │       │   │       ├── Up_Right_XX_Ball.STL
│   │       │   │       ├── Up_Right_X_Ball.STL
│   │       │   │       ├── Up_Right_Y_Ball.STL
│   │       │   │       ├── Waist.STL
│   │       │   │       ├── left_Link1.STL
│   │       │   │       ├── left_Link11.STL
│   │       │   │       ├── left_Link2.STL
│   │       │   │       ├── left_Link22.STL
│   │       │   │       ├── left_base_link.STL
│   │       │   │       ├── left_foot_link.STL
│   │       │   │       ├── left_hand_link.STL
│   │       │   │       ├── right_Link1.STL
│   │       │   │       ├── right_Link11.STL
│   │       │   │       ├── right_Link2.STL
│   │       │   │       ├── right_Link22.STL
│   │       │   │       ├── right_base_link.STL
│   │       │   │       ├── right_foot_link.STL
│   │       │   │       └── right_hand_link.STL
│   │       │   └── T2/
│   │       │       ├── T2_31dof/
│   │       │       │   ├── T2_31dof.urdf
│   │       │       │   ├── T2_31dof.xml
│   │       │       │   ├── T2_31dof_parallel.xml
│   │       │       │   └── meshes/
│   │       │       │       ├── head_pitch_link.STL
│   │       │       │       ├── head_pitch_link_collision.STL
│   │       │       │       ├── head_yaw_link.STL
│   │       │       │       ├── left_ankle_pitch_link.STL
│   │       │       │       ├── left_ankle_roll_link.STL
│   │       │       │       ├── left_elbow_pitch_link.STL
│   │       │       │       ├── left_elbow_yaw_link.STL
│   │       │       │       ├── left_hip_pitch_link.STL
│   │       │       │       ├── left_hip_roll_link.STL
│   │       │       │       ├── left_hip_yaw_link.STL
│   │       │       │       ├── left_knee_pitch_link.STL
│   │       │       │       ├── left_shoulder_pitch_link.STL
│   │       │       │       ├── left_shoulder_roll_link.STL
│   │       │       │       ├── left_wrist_pitch_link.STL
│   │       │       │       ├── left_wrist_roll_link_collision.STL
│   │       │       │       ├── left_wrist_roll_link_with_hand.STL
│   │       │       │       ├── left_wrist_yaw_link.STL
│   │       │       │       ├── logo.STL
│   │       │       │       ├── right_ankle_pitch_link.STL
│   │       │       │       ├── right_ankle_roll_link.STL
│   │       │       │       ├── right_elbow_pitch_link.STL
│   │       │       │       ├── right_elbow_yaw_link.STL
│   │       │       │       ├── right_hip_pitch_link.STL
│   │       │       │       ├── right_hip_roll_link.STL
│   │       │       │       ├── right_hip_yaw_link.STL
│   │       │       │       ├── right_knee_pitch_link.STL
│   │       │       │       ├── right_shoulder_pitch_link.STL
│   │       │       │       ├── right_shoulder_roll_link.STL
│   │       │       │       ├── right_wrist_pitch_link.STL
│   │       │       │       ├── right_wrist_roll_link_collision.STL
│   │       │       │       ├── right_wrist_roll_link_with_hand.STL
│   │       │       │       ├── right_wrist_yaw_link.STL
│   │       │       │       ├── trunk.STL
│   │       │       │       ├── waist_pitch_link.STL
│   │       │       │       ├── waist_roll_link.STL
│   │       │       │       ├── waist_yaw_link.STL
│   │       │       │       └── waist_yaw_link_collision.STL
│   │       │       ├── T2_31dof_JZgripper/
│   │       │       │   ├── T2_31dof_JZgripper.urdf
│   │       │       │   ├── T2_31dof_JZgripper.xml
│   │       │       │   └── meshes/
│   │       │       │       ├── head_pitch_link.STL
│   │       │       │       ├── head_pitch_link_collision.STL
│   │       │       │       ├── head_yaw_link.STL
│   │       │       │       ├── left_JZ_base_link.STL
│   │       │       │       ├── left_ankle_pitch_link.STL
│   │       │       │       ├── left_ankle_roll_link.STL
│   │       │       │       ├── left_elbow_pitch_link.STL
│   │       │       │       ├── left_elbow_yaw_link.STL
│   │       │       │       ├── left_hip_pitch_link.STL
│   │       │       │       ├── left_hip_roll_link.STL
│   │       │       │       ├── left_hip_yaw_link.STL
│   │       │       │       ├── left_knee_pitch_link.STL
│   │       │       │       ├── left_link1.STL
│   │       │       │       ├── left_link2.STL
│   │       │       │       ├── left_link3.STL
│   │       │       │       ├── left_link4.STL
│   │       │       │       ├── left_link5.STL
│   │       │       │       ├── left_link6.STL
│   │       │       │       ├── left_link_Flange.STL
│   │       │       │       ├── left_shoulder_pitch_link.STL
│   │       │       │       ├── left_shoulder_roll_link.STL
│   │       │       │       ├── left_wrist_pitch_link.STL
│   │       │       │       ├── left_wrist_roll_link.STL
│   │       │       │       ├── left_wrist_yaw_link.STL
│   │       │       │       ├── logo.STL
│   │       │       │       ├── right_JZ_base_link.STL
│   │       │       │       ├── right_ankle_pitch_link.STL
│   │       │       │       ├── right_ankle_roll_link.STL
│   │       │       │       ├── right_elbow_pitch_link.STL
│   │       │       │       ├── right_elbow_yaw_link.STL
│   │       │       │       ├── right_hip_pitch_link.STL
│   │       │       │       ├── right_hip_roll_link.STL
│   │       │       │       ├── right_hip_yaw_link.STL
│   │       │       │       ├── right_knee_pitch_link.STL
│   │       │       │       ├── right_link1.STL
│   │       │       │       ├── right_link2.STL
│   │       │       │       ├── right_link3.STL
│   │       │       │       ├── right_link4.STL
│   │       │       │       ├── right_link5.STL
│   │       │       │       ├── right_link6.STL
│   │       │       │       ├── right_link_Flange.STL
│   │       │       │       ├── right_shoulder_pitch_link.STL
│   │       │       │       ├── right_shoulder_roll_link.STL
│   │       │       │       ├── right_wrist_pitch_link.STL
│   │       │       │       ├── right_wrist_roll_link.STL
│   │       │       │       ├── right_wrist_yaw_link.STL
│   │       │       │       ├── trunk.STL
│   │       │       │       ├── waist_pitch_link.STL
│   │       │       │       ├── waist_roll_link.STL
│   │       │       │       ├── waist_yaw_link.STL
│   │       │       │       └── waist_yaw_link_collision.STL
│   │       │       ├── T2_31dof_Revo2Hand/
│   │       │       │   ├── T2_31dof_Revo2Hand.urdf
│   │       │       │   ├── T2_31dof_Revo2Hand.xml
│   │       │       │   └── meshes/
│   │       │       │       ├── head_pitch_link.STL
│   │       │       │       ├── head_pitch_link_collision.STL
│   │       │       │       ├── head_yaw_link.STL
│   │       │       │       ├── left_ankle_pitch_link.STL
│   │       │       │       ├── left_ankle_roll_link.STL
│   │       │       │       ├── left_base_link.STL
│   │       │       │       ├── left_base_visual_link.STL
│   │       │       │       ├── left_elbow_pitch_link.STL
│   │       │       │       ├── left_elbow_yaw_link.STL
│   │       │       │       ├── left_hip_pitch_link.STL
│   │       │       │       ├── left_hip_roll_link.STL
│   │       │       │       ├── left_hip_yaw_link.STL
│   │       │       │       ├── left_index_distal_link.STL
│   │       │       │       ├── left_index_proximal_link.STL
│   │       │       │       ├── left_index_tip_link.STL
│   │       │       │       ├── left_index_touch_link.STL
│   │       │       │       ├── left_knee_pitch_link.STL
│   │       │       │       ├── left_middle_distal_link.STL
│   │       │       │       ├── left_middle_proximal_link.STL
│   │       │       │       ├── left_middle_tip_link.STL
│   │       │       │       ├── left_middle_touch_link.STL
│   │       │       │       ├── left_pinky_distal_link.STL
│   │       │       │       ├── left_pinky_proximal_link.STL
│   │       │       │       ├── left_pinky_tip_link.STL
│   │       │       │       ├── left_pinky_touch_link.STL
│   │       │       │       ├── left_ring_distal_link.STL
│   │       │       │       ├── left_ring_proximal_link.STL
│   │       │       │       ├── left_ring_tip_link.STL
│   │       │       │       ├── left_ring_touch_link.STL
│   │       │       │       ├── left_shoulder_pitch_link.STL
│   │       │       │       ├── left_shoulder_roll_link.STL
│   │       │       │       ├── left_thumb_distal_link.STL
│   │       │       │       ├── left_thumb_metacarpal_link.STL
│   │       │       │       ├── left_thumb_proximal_link.STL
│   │       │       │       ├── left_thumb_proximal_visual_link.STL
│   │       │       │       ├── left_thumb_tip_link.STL
│   │       │       │       ├── left_thumb_touch_link.STL
│   │       │       │       ├── left_wrist_pitch_link.STL
│   │       │       │       ├── left_wrist_roll_link.STL
│   │       │       │       ├── left_wrist_roll_link_collision.STL
│   │       │       │       ├── left_wrist_yaw_link.STL
│   │       │       │       ├── logo.STL
│   │       │       │       ├── right_ankle_pitch_link.STL
│   │       │       │       ├── right_ankle_roll_link.STL
│   │       │       │       ├── right_base_link.STL
│   │       │       │       ├── right_base_visual_link.STL
│   │       │       │       ├── right_elbow_pitch_link.STL
│   │       │       │       ├── right_elbow_yaw_link.STL
│   │       │       │       ├── right_hip_pitch_link.STL
│   │       │       │       ├── right_hip_roll_link.STL
│   │       │       │       ├── right_hip_yaw_link.STL
│   │       │       │       ├── right_index_distal_link.STL
│   │       │       │       ├── right_index_proximal_link.STL
│   │       │       │       ├── right_index_tip.STL
│   │       │       │       ├── right_index_touch_link.STL
│   │       │       │       ├── right_knee_pitch_link.STL
│   │       │       │       ├── right_middle_distal_link.STL
│   │       │       │       ├── right_middle_proximal_link.STL
│   │       │       │       ├── right_middle_tip.STL
│   │       │       │       ├── right_middle_touch_link.STL
│   │       │       │       ├── right_pinky_distal_link.STL
│   │       │       │       ├── right_pinky_proximal_link.STL
│   │       │       │       ├── right_pinky_tip.STL
│   │       │       │       ├── right_pinky_touch_link.STL
│   │       │       │       ├── right_ring_distal_link.STL
│   │       │       │       ├── right_ring_proximal_link.STL
│   │       │       │       ├── right_ring_tip.STL
│   │       │       │       ├── right_ring_touch_link.STL
│   │       │       │       ├── right_shoulder_pitch_link.STL
│   │       │       │       ├── right_shoulder_roll_link.STL
│   │       │       │       ├── right_thumb_distal_link.STL
│   │       │       │       ├── right_thumb_metacarpal_link.STL
│   │       │       │       ├── right_thumb_proximal_link.STL
│   │       │       │       ├── right_thumb_proximal_visual_link.STL
│   │       │       │       ├── right_thumb_tip.STL
│   │       │       │       ├── right_thumb_touch_link.STL
│   │       │       │       ├── right_wrist_pitch_link.STL
│   │       │       │       ├── right_wrist_roll_link.STL
│   │       │       │       ├── right_wrist_roll_link_collision.STL
│   │       │       │       ├── right_wrist_yaw_link.STL
│   │       │       │       ├── trunk.STL
│   │       │       │       ├── waist_pitch_link.STL
│   │       │       │       ├── waist_roll_link.STL
│   │       │       │       ├── waist_yaw_link.STL
│   │       │       │       └── waist_yaw_link_collision.STL
│   │       │       ├── T2_31dof_WujiHand/
│   │       │       │   ├── T2_31dof_WujiHand.urdf
│   │       │       │   ├── T2_31dof_WujiHand.xml
│   │       │       │   └── meshes/
│   │       │       │       ├── head_pitch_link.STL
│   │       │       │       ├── head_pitch_link_collision.STL
│   │       │       │       ├── head_yaw_link.STL
│   │       │       │       ├── left_ankle_pitch_link.STL
│   │       │       │       ├── left_ankle_roll_link.STL
│   │       │       │       ├── left_elbow_pitch_link.STL
│   │       │       │       ├── left_elbow_yaw_link.STL
│   │       │       │       ├── left_finger1_link1.STL
│   │       │       │       ├── left_finger1_link2.STL
│   │       │       │       ├── left_finger1_link3.STL
│   │       │       │       ├── left_finger1_link4.STL
│   │       │       │       ├── left_finger1_tip_link.STL
│   │       │       │       ├── left_finger2_link1.STL
│   │       │       │       ├── left_finger2_link2.STL
│   │       │       │       ├── left_finger2_link3.STL
│   │       │       │       ├── left_finger2_link4.STL
│   │       │       │       ├── left_finger2_tip_link.STL
│   │       │       │       ├── left_finger3_link1.STL
│   │       │       │       ├── left_finger3_link2.STL
│   │       │       │       ├── left_finger3_link3.STL
│   │       │       │       ├── left_finger3_link4.STL
│   │       │       │       ├── left_finger3_tip_link.STL
│   │       │       │       ├── left_finger4_link1.STL
│   │       │       │       ├── left_finger4_link2.STL
│   │       │       │       ├── left_finger4_link3.STL
│   │       │       │       ├── left_finger4_link4.STL
│   │       │       │       ├── left_finger4_tip_link.STL
│   │       │       │       ├── left_finger5_link1.STL
│   │       │       │       ├── left_finger5_link2.STL
│   │       │       │       ├── left_finger5_link3.STL
│   │       │       │       ├── left_finger5_link4.STL
│   │       │       │       ├── left_finger5_tip_link.STL
│   │       │       │       ├── left_hip_pitch_link.STL
│   │       │       │       ├── left_hip_roll_link.STL
│   │       │       │       ├── left_hip_yaw_link.STL
│   │       │       │       ├── left_knee_pitch_link.STL
│   │       │       │       ├── left_palm_link.STL
│   │       │       │       ├── left_shoulder_pitch_link.STL
│   │       │       │       ├── left_shoulder_roll_link.STL
│   │       │       │       ├── left_wrist_pitch_link.STL
│   │       │       │       ├── left_wrist_roll_link.STL
│   │       │       │       ├── left_wrist_roll_link_collision.STL
│   │       │       │       ├── left_wrist_yaw_link.STL
│   │       │       │       ├── logo.STL
│   │       │       │       ├── right_ankle_pitch_link.STL
│   │       │       │       ├── right_ankle_roll_link.STL
│   │       │       │       ├── right_elbow_pitch_link.STL
│   │       │       │       ├── right_elbow_yaw_link.STL
│   │       │       │       ├── right_finger1_link1.STL
│   │       │       │       ├── right_finger1_link2.STL
│   │       │       │       ├── right_finger1_link3.STL
│   │       │       │       ├── right_finger1_link4.STL
│   │       │       │       ├── right_finger1_tip_link.STL
│   │       │       │       ├── right_finger2_link1.STL
│   │       │       │       ├── right_finger2_link2.STL
│   │       │       │       ├── right_finger2_link3.STL
│   │       │       │       ├── right_finger2_link4.STL
│   │       │       │       ├── right_finger2_tip_link.STL
│   │       │       │       ├── right_finger3_link1.STL
│   │       │       │       ├── right_finger3_link2.STL
│   │       │       │       ├── right_finger3_link3.STL
│   │       │       │       ├── right_finger3_link4.STL
│   │       │       │       ├── right_finger3_tip_link.STL
│   │       │       │       ├── right_finger4_link1.STL
│   │       │       │       ├── right_finger4_link2.STL
│   │       │       │       ├── right_finger4_link3.STL
│   │       │       │       ├── right_finger4_link4.STL
│   │       │       │       ├── right_finger4_tip_link.STL
│   │       │       │       ├── right_finger5_link1.STL
│   │       │       │       ├── right_finger5_link2.STL
│   │       │       │       ├── right_finger5_link3.STL
│   │       │       │       ├── right_finger5_link4.STL
│   │       │       │       ├── right_finger5_tip_link.STL
│   │       │       │       ├── right_hip_pitch_link.STL
│   │       │       │       ├── right_hip_roll_link.STL
│   │       │       │       ├── right_hip_yaw_link.STL
│   │       │       │       ├── right_knee_pitch_link.STL
│   │       │       │       ├── right_palm_link.STL
│   │       │       │       ├── right_shoulder_pitch_link.STL
│   │       │       │       ├── right_shoulder_roll_link.STL
│   │       │       │       ├── right_wrist_pitch_link.STL
│   │       │       │       ├── right_wrist_roll_link.STL
│   │       │       │       ├── right_wrist_roll_link_collision.STL
│   │       │       │       ├── right_wrist_yaw_link.STL
│   │       │       │       ├── trunk.STL
│   │       │       │       ├── waist_pitch_link.STL
│   │       │       │       ├── waist_roll_link.STL
│   │       │       │       ├── waist_yaw_link.STL
│   │       │       │       └── waist_yaw_link_collision.STL
│   │       │       └── T2_31dof_YSgripper/
│   │       │           ├── T2_31dof_YSgripper.urdf
│   │       │           ├── T2_31dof_YSgripper.xml
│   │       │           └── meshes/
│   │       │               ├── head_pitch_link.STL
│   │       │               ├── head_pitch_link_collision.STL
│   │       │               ├── head_yaw_link.STL
│   │       │               ├── left_ankle_pitch_link.STL
│   │       │               ├── left_ankle_roll_link.STL
│   │       │               ├── left_elbow_pitch_link.STL
│   │       │               ├── left_elbow_yaw_link.STL
│   │       │               ├── left_gripper_base.STL
│   │       │               ├── left_hip_pitch_link.STL
│   │       │               ├── left_hip_roll_link.STL
│   │       │               ├── left_hip_yaw_link.STL
│   │       │               ├── left_knee_pitch_link.STL
│   │       │               ├── left_left_driving_link.STL
│   │       │               ├── left_left_finger.STL
│   │       │               ├── left_left_finger_force_sensor.STL
│   │       │               ├── left_left_follower_base.STL
│   │       │               ├── left_left_follower_link.STL
│   │       │               ├── left_left_link_base.STL
│   │       │               ├── left_right_driving_link.STL
│   │       │               ├── left_right_finger.STL
│   │       │               ├── left_right_finger_force_sensor.STL
│   │       │               ├── left_right_follower_base.STL
│   │       │               ├── left_right_follower_link.STL
│   │       │               ├── left_right_link_base.STL
│   │       │               ├── left_shoulder_pitch_link.STL
│   │       │               ├── left_shoulder_roll_link.STL
│   │       │               ├── left_wrist_pitch_link.STL
│   │       │               ├── left_wrist_roll_link.STL
│   │       │               ├── left_wrist_roll_link_collision.STL
│   │       │               ├── left_wrist_yaw_link.STL
│   │       │               ├── logo.STL
│   │       │               ├── right_ankle_pitch_link.STL
│   │       │               ├── right_ankle_roll_link.STL
│   │       │               ├── right_elbow_pitch_link.STL
│   │       │               ├── right_elbow_yaw_link.STL
│   │       │               ├── right_gripper_base.STL
│   │       │               ├── right_hip_pitch_link.STL
│   │       │               ├── right_hip_roll_link.STL
│   │       │               ├── right_hip_yaw_link.STL
│   │       │               ├── right_knee_pitch_link.STL
│   │       │               ├── right_left_driving_link.STL
│   │       │               ├── right_left_finger.STL
│   │       │               ├── right_left_finger_force_sensor.STL
│   │       │               ├── right_left_follower_base.STL
│   │       │               ├── right_left_follower_link.STL
│   │       │               ├── right_left_link_base.STL
│   │       │               ├── right_right_driving_link.STL
│   │       │               ├── right_right_finger.STL
│   │       │               ├── right_right_finger_force_sensor.STL
│   │       │               ├── right_right_follower_base.STL
│   │       │               ├── right_right_follower_link.STL
│   │       │               ├── right_right_link_base.STL
│   │       │               ├── right_shoulder_pitch_link.STL
│   │       │               ├── right_shoulder_roll_link.STL
│   │       │               ├── right_wrist_pitch_link.STL
│   │       │               ├── right_wrist_roll_link.STL
│   │       │               ├── right_wrist_roll_link_collision.STL
│   │       │               ├── right_wrist_yaw_link.STL
│   │       │               ├── trunk.STL
│   │       │               ├── waist_pitch_link.STL
│   │       │               ├── waist_roll_link.STL
│   │       │               ├── waist_yaw_link.STL
│   │       │               └── waist_yaw_link_collision.STL
│   │       ├── setup.cfg
│   │       └── src/
│   │           └── booster_assets/
│   │               ├── __init__.py
│   │               └── motions.py
│   ├── cmake/
│   │   └── BoosterSdkLibrary.cmake
│   ├── config/
│   │   ├── booster_env.sh
│   │   └── booster_profiles.conf
│   ├── dashboard/
│   │   ├── .gitignore
│   │   ├── README.md
│   │   ├── backend/
│   │   │   ├── app/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── api/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── ai.py
│   │   │   │   │   ├── config.py
│   │   │   │   │   ├── deps.py
│   │   │   │   │   ├── errors.py
│   │   │   │   │   ├── faces.py
│   │   │   │   │   ├── health.py
│   │   │   │   │   ├── logs.py
│   │   │   │   │   ├── motions.py
│   │   │   │   │   ├── replay.py
│   │   │   │   │   ├── robot_scoped.py
│   │   │   │   │   ├── robots.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── simulation.py
│   │   │   │   │   ├── status.py
│   │   │   │   │   └── teleop.py
│   │   │   │   ├── config/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── persistence.py
│   │   │   │   │   ├── schema.py
│   │   │   │   │   └── settings.py
│   │   │   │   ├── local_only.py
│   │   │   │   ├── main.py
│   │   │   │   ├── models/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── ai.py
│   │   │   │   │   ├── ai_tasks.py
│   │   │   │   │   ├── api.py
│   │   │   │   │   ├── audio.py
│   │   │   │   │   ├── cameras.py
│   │   │   │   │   ├── common.py
│   │   │   │   │   ├── config.py
│   │   │   │   │   ├── faces.py
│   │   │   │   │   ├── health.py
│   │   │   │   │   ├── logs.py
│   │   │   │   │   ├── manipulation.py
│   │   │   │   │   ├── mapping.py
│   │   │   │   │   ├── motions.py
│   │   │   │   │   ├── navigation.py
│   │   │   │   │   ├── perception.py
│   │   │   │   │   ├── perception_runtime.py
│   │   │   │   │   ├── replay.py
│   │   │   │   │   ├── robot_api.py
│   │   │   │   │   ├── robots.py
│   │   │   │   │   ├── runtime.py
│   │   │   │   │   ├── safety.py
│   │   │   │   │   ├── sensors.py
│   │   │   │   │   └── status.py
│   │   │   │   ├── replay/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── reader.py
│   │   │   │   │   └── source.py
│   │   │   │   ├── robots/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── base.py
│   │   │   │   │   ├── booster_t2/
│   │   │   │   │   │   ├── __init__.py
│   │   │   │   │   │   ├── actions.py
│   │   │   │   │   │   ├── adapter.py
│   │   │   │   │   │   ├── audio.py
│   │   │   │   │   │   ├── cameras.py
│   │   │   │   │   │   ├── config.py
│   │   │   │   │   │   ├── evidence.py
│   │   │   │   │   │   ├── feed.py
│   │   │   │   │   │   ├── manipulation.py
│   │   │   │   │   │   ├── mock_feed.py
│   │   │   │   │   │   ├── motion_catalog.py
│   │   │   │   │   │   ├── motion_service.py
│   │   │   │   │   │   ├── navigation.py
│   │   │   │   │   │   ├── perception.py
│   │   │   │   │   │   ├── replay.py
│   │   │   │   │   │   ├── robot_translator.py
│   │   │   │   │   │   ├── ros/
│   │   │   │   │   │   │   ├── __init__.py
│   │   │   │   │   │   │   ├── audio_bridge.py
│   │   │   │   │   │   │   ├── camera_bridge.py
│   │   │   │   │   │   │   ├── mapping_bridge.py
│   │   │   │   │   │   │   ├── robot_msg_convert.py
│   │   │   │   │   │   │   ├── robot_state_bridge.py
│   │   │   │   │   │   │   ├── ros_manager.py
│   │   │   │   │   │   │   ├── status_bridge.py
│   │   │   │   │   │   │   ├── teleop_bridge.py
│   │   │   │   │   │   │   └── topic_cache.py
│   │   │   │   │   │   ├── safety.py
│   │   │   │   │   │   ├── sensors.py
│   │   │   │   │   │   ├── status_service.py
│   │   │   │   │   │   ├── subtitle_log.py
│   │   │   │   │   │   ├── teleop_service.py
│   │   │   │   │   │   └── translator.py
│   │   │   │   │   ├── capabilities.py
│   │   │   │   │   ├── identity.py
│   │   │   │   │   ├── manipulation.py
│   │   │   │   │   ├── navigation.py
│   │   │   │   │   ├── paths.py
│   │   │   │   │   ├── perception.py
│   │   │   │   │   ├── registry.py
│   │   │   │   │   ├── sensors.py
│   │   │   │   │   └── unitree_r1/
│   │   │   │   │       ├── __init__.py
│   │   │   │   │       ├── adapter.py
│   │   │   │   │       ├── audit.py
│   │   │   │   │       ├── config.py
│   │   │   │   │       ├── lifecycle.py
│   │   │   │   │       ├── manipulation.py
│   │   │   │   │       ├── mock_runtime.py
│   │   │   │   │       ├── motions.py
│   │   │   │   │       ├── runtime.py
│   │   │   │   │       ├── safety.py
│   │   │   │   │       ├── sensors.py
│   │   │   │   │       └── simulation.py
│   │   │   │   ├── services/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── ai_planner.py
│   │   │   │   │   ├── command_guard.py
│   │   │   │   │   ├── command_policy.py
│   │   │   │   │   ├── config_service.py
│   │   │   │   │   ├── container.py
│   │   │   │   │   ├── errors.py
│   │   │   │   │   ├── faces_service.py
│   │   │   │   │   ├── health_service.py
│   │   │   │   │   ├── host_stats.py
│   │   │   │   │   ├── log_service.py
│   │   │   │   │   ├── manipulation_service.py
│   │   │   │   │   ├── mapping_runtime.py
│   │   │   │   │   ├── mapping_store.py
│   │   │   │   │   ├── motion_requests.py
│   │   │   │   │   ├── navigation_service.py
│   │   │   │   │   ├── perception_runtime.py
│   │   │   │   │   ├── perception_service.py
│   │   │   │   │   ├── physical_policy.py
│   │   │   │   │   ├── redaction.py
│   │   │   │   │   ├── replay_service.py
│   │   │   │   │   ├── robot_scope.py
│   │   │   │   │   ├── runtime_manager.py
│   │   │   │   │   ├── safety_service.py
│   │   │   │   │   ├── sensor_service.py
│   │   │   │   │   ├── task_service.py
│   │   │   │   │   └── telemetry_hub.py
│   │   │   │   └── websocket/
│   │   │   │       ├── __init__.py
│   │   │   │       └── telemetry.py
│   │   │   ├── mapping/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── kinematics.py
│   │   │   │   ├── planning.py
│   │   │   │   ├── t2_mapping_node.py
│   │   │   │   └── t2_rtabmap.launch.py
│   │   │   ├── perception_worker/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── __main__.py
│   │   │   │   ├── face_db.py
│   │   │   │   ├── functions.py
│   │   │   │   └── protocol.py
│   │   │   ├── pytest.ini
│   │   │   ├── requirements-dev.txt
│   │   │   ├── requirements.txt
│   │   │   └── tests/
│   │   │       ├── __init__.py
│   │   │       ├── ai_fakes.py
│   │   │       ├── conftest.py
│   │   │       ├── fake_mapping_launch.py
│   │   │       ├── fake_perception_worker.py
│   │   │       ├── manipulation_fakes.py
│   │   │       ├── navigation_fakes.py
│   │   │       ├── perception_fixtures.py
│   │   │       ├── replay_fixtures.py
│   │   │       ├── sim_t2_room.py
│   │   │       ├── test_adapter_framework.py
│   │   │       ├── test_ai.py
│   │   │       ├── test_ai_tasks.py
│   │   │       ├── test_api.py
│   │   │       ├── test_architecture_rules.py
│   │   │       ├── test_booster_action_interface.py
│   │   │       ├── test_booster_integration.py
│   │   │       ├── test_booster_motion_simulation.py
│   │   │       ├── test_booster_sdk_motion_wiring.py
│   │   │       ├── test_cameras.py
│   │   │       ├── test_command_policy.py
│   │   │       ├── test_command_target_guard.py
│   │   │       ├── test_common_api.py
│   │   │       ├── test_config.py
│   │   │       ├── test_config_persistence.py
│   │   │       ├── test_dual_robot_mock.py
│   │   │       ├── test_faces.py
│   │   │       ├── test_health_status.py
│   │   │       ├── test_identity_contract.py
│   │   │       ├── test_local_only.py
│   │   │       ├── test_logs.py
│   │   │       ├── test_manipulation.py
│   │   │       ├── test_mapping_planning.py
│   │   │       ├── test_mapping_runtime.py
│   │   │       ├── test_mock_core.py
│   │   │       ├── test_motion_execution.py
│   │   │       ├── test_motion_lifecycle_recovery.py
│   │   │       ├── test_motions.py
│   │   │       ├── test_motions_bridge.py
│   │   │       ├── test_navigation.py
│   │   │       ├── test_perception.py
│   │   │       ├── test_perception_runtime.py
│   │   │       ├── test_physical_policy.py
│   │   │       ├── test_replay.py
│   │   │       ├── test_robot_identity.py
│   │   │       ├── test_robot_selection.py
│   │   │       ├── test_robot_state.py
│   │   │       ├── test_robots.py
│   │   │       ├── test_ros_domain.py
│   │   │       ├── test_runtime_manager.py
│   │   │       ├── test_safety.py
│   │   │       ├── test_sensors.py
│   │   │       ├── test_sensors_complete.py
│   │   │       ├── test_status_derivation.py
│   │   │       ├── test_teleop_bridge.py
│   │   │       ├── test_translator.py
│   │   │       ├── test_unitree_motion_path.py
│   │   │       ├── test_unitree_r1_adapter.py
│   │   │       ├── unitree_contract.py
│   │   │       └── unitree_sim_driver.py
│   │   ├── docs/
│   │   │   ├── ARCHITECTURE.md
│   │   │   ├── Intelligent robot-strategy.pdf
│   │   │   ├── Strategy Intelligent Robot Education and Development.doc
│   │   │   ├── dual_robot_mock_mode.md
│   │   │   ├── stage01_dashboard_architecture.md
│   │   │   ├── stage02_design_system.md
│   │   │   ├── stage03_application_shell.md
│   │   │   ├── stage04_multi_robot_selector.md
│   │   │   ├── stage05_01_robot_scoped_data_audit.md
│   │   │   ├── stage05_robot_scoped_data_identity.md
│   │   │   ├── stage06_common_backend_api.md
│   │   │   ├── stage07_robot_adapter_framework.md
│   │   │   ├── stage08_booster_t2_adapter_integration.md
│   │   │   ├── stage09_unitree_r1_adapter_integration.md
│   │   │   ├── stage10_runtime_connection_manager.md
│   │   │   ├── stage11_global_health_status.md
│   │   │   ├── stage12_overview_page.md
│   │   │   ├── stage13_teleop_page.md
│   │   │   ├── stage14_teleop_backend_bridge.md
│   │   │   ├── stage15_motions_page.md
│   │   │   ├── stage16_motion_execution_backend.md
│   │   │   ├── stage17_booster_action_interface.md
│   │   │   ├── stage18_booster_motion_execution.md
│   │   │   ├── stage19_unitree_motion_integration.md
│   │   │   ├── stage20_motion_lifecycle_recovery.md
│   │   │   ├── stage21_runtime_command_guard.md
│   │   │   ├── stage22_physical_execution_policy.md
│   │   │   ├── stage23_sensor_normalization.md
│   │   │   ├── stage24_safety_page.md
│   │   │   ├── stage25_perception_page.md
│   │   │   ├── stage26_navigation_page.md
│   │   │   ├── stage27_manipulation_page.md
│   │   │   ├── stage28_ai_task_orchestration.md
│   │   │   ├── stage29_replay_page.md
│   │   │   ├── stage30_logs_audit.md
│   │   │   ├── stage31_settings_configuration.md
│   │   │   └── stage32_configuration_persistence.md
│   │   ├── frontend/
│   │   │   ├── .gitignore
│   │   │   ├── index.html
│   │   │   ├── package-lock.json
│   │   │   ├── package.json
│   │   │   ├── public/
│   │   │   │   └── favicon.svg
│   │   │   ├── src/
│   │   │   │   ├── app/
│   │   │   │   │   ├── App.tsx
│   │   │   │   │   ├── routes.test.ts
│   │   │   │   │   └── routes.tsx
│   │   │   │   ├── architecture.test.ts
│   │   │   │   ├── assets/
│   │   │   │   │   ├── booster_t2.png
│   │   │   │   │   ├── booster_t2_back.png
│   │   │   │   │   ├── booster_t2_side.png
│   │   │   │   │   ├── poses/
│   │   │   │   │   │   ├── bow.png
│   │   │   │   │   │   ├── chest.png
│   │   │   │   │   │   ├── crouch.png
│   │   │   │   │   │   ├── damping.png
│   │   │   │   │   │   ├── dance.png
│   │   │   │   │   │   ├── handshake.png
│   │   │   │   │   │   ├── head_pitch.png
│   │   │   │   │   │   ├── head_yaw.png
│   │   │   │   │   │   ├── kick.png
│   │   │   │   │   │   ├── lie.png
│   │   │   │   │   │   ├── lion.png
│   │   │   │   │   │   ├── reach_both.png
│   │   │   │   │   │   ├── reach_left.png
│   │   │   │   │   │   ├── reach_right.png
│   │   │   │   │   │   ├── rise.png
│   │   │   │   │   │   ├── stand.png
│   │   │   │   │   │   ├── upper_body.png
│   │   │   │   │   │   ├── walk.png
│   │   │   │   │   │   └── wave.png
│   │   │   │   │   ├── t2_arm_left.png
│   │   │   │   │   └── t2_arm_right.png
│   │   │   │   ├── components/
│   │   │   │   │   ├── AvailabilitySummary.tsx
│   │   │   │   │   ├── BoolIndicator.tsx
│   │   │   │   │   ├── CapabilityCard.tsx
│   │   │   │   │   ├── CapabilityStateBadge.test.tsx
│   │   │   │   │   ├── CapabilityStateBadge.tsx
│   │   │   │   │   ├── ConnectionIndicator.tsx
│   │   │   │   │   ├── DataAgeIndicator.tsx
│   │   │   │   │   ├── EmptyState.tsx
│   │   │   │   │   ├── ErrorBoundary.tsx
│   │   │   │   │   ├── Icon.tsx
│   │   │   │   │   ├── MetricCard.tsx
│   │   │   │   │   ├── PageHeader.test.tsx
│   │   │   │   │   ├── PageHeader.tsx
│   │   │   │   │   ├── Panel.tsx
│   │   │   │   │   ├── RobotSelector.tsx
│   │   │   │   │   ├── SectionHeader.tsx
│   │   │   │   │   ├── SimulationDrive.tsx
│   │   │   │   │   ├── StatePill.tsx
│   │   │   │   │   ├── StatusBadge.tsx
│   │   │   │   │   ├── StatusDot.tsx
│   │   │   │   │   ├── SubsystemCard.tsx
│   │   │   │   │   ├── TelemetryChart.test.tsx
│   │   │   │   │   ├── TelemetryChart.tsx
│   │   │   │   │   ├── TelemetryValue.tsx
│   │   │   │   │   ├── WindowStream.tsx
│   │   │   │   │   ├── ai/
│   │   │   │   │   │   └── AiPanels.tsx
│   │   │   │   │   ├── faces/
│   │   │   │   │   │   └── PersonCard.tsx
│   │   │   │   │   ├── logs/
│   │   │   │   │   │   └── LogPanels.tsx
│   │   │   │   │   ├── manipulation/
│   │   │   │   │   │   └── ManipPanels.tsx
│   │   │   │   │   ├── motions/
│   │   │   │   │   │   ├── ActionCard.tsx
│   │   │   │   │   │   ├── MotionSections.tsx
│   │   │   │   │   │   └── RobotModelPanel.tsx
│   │   │   │   │   ├── navigation/
│   │   │   │   │   │   ├── MappingPanels.tsx
│   │   │   │   │   │   ├── OccupancyMap.tsx
│   │   │   │   │   │   ├── PhysicalRobotViews.tsx
│   │   │   │   │   │   └── SimulationNavigation.tsx
│   │   │   │   │   ├── overview/
│   │   │   │   │   │   ├── ActiveRobotPanel.tsx
│   │   │   │   │   │   ├── AttentionPanel.tsx
│   │   │   │   │   │   ├── CapabilitySummary.tsx
│   │   │   │   │   │   ├── LiveTelemetryPanel.tsx
│   │   │   │   │   │   ├── OverviewStatusCard.tsx
│   │   │   │   │   │   ├── RecentLogsPanel.tsx
│   │   │   │   │   │   ├── RobotDataPanel.tsx
│   │   │   │   │   │   ├── StatusCards.tsx
│   │   │   │   │   │   └── SubsystemsPanel.tsx
│   │   │   │   │   ├── perception/
│   │   │   │   │   │   ├── PerceptionCards.tsx
│   │   │   │   │   │   └── PerceptionStreams.tsx
│   │   │   │   │   ├── replay/
│   │   │   │   │   │   └── ReplayPanels.tsx
│   │   │   │   │   ├── safety/
│   │   │   │   │   │   └── SafetyPanels.tsx
│   │   │   │   │   ├── sensors/
│   │   │   │   │   │   ├── BatteryPanel.tsx
│   │   │   │   │   │   ├── ImuPanel.tsx
│   │   │   │   │   │   ├── JointStatesPanel.tsx
│   │   │   │   │   │   ├── MicrophonePanel.tsx
│   │   │   │   │   │   ├── NetworkComputePanel.tsx
│   │   │   │   │   │   ├── OtherSensorsPanel.tsx
│   │   │   │   │   │   ├── SensorGroupPanel.tsx
│   │   │   │   │   │   ├── SensorInventoryPanel.tsx
│   │   │   │   │   │   ├── SensorSourcesPanel.tsx
│   │   │   │   │   │   ├── SensorSummaryPanel.tsx
│   │   │   │   │   │   └── TemperaturePanel.tsx
│   │   │   │   │   ├── settings/
│   │   │   │   │   │   └── ConfigPanels.tsx
│   │   │   │   │   └── teleop/
│   │   │   │   │       ├── CameraPanel.tsx
│   │   │   │   │       ├── CommandPresetsPanel.tsx
│   │   │   │   │       ├── CurrentCommandCard.tsx
│   │   │   │   │       ├── HelpPanel.tsx
│   │   │   │   │       ├── KeyCap.tsx
│   │   │   │   │       ├── KeyboardActiveCard.tsx
│   │   │   │   │       ├── KeyboardControlsPanel.tsx
│   │   │   │   │       ├── LimitsPanel.tsx
│   │   │   │   │       ├── PresetsPanel.tsx
│   │   │   │   │       ├── RawImageCanvas.tsx
│   │   │   │   │       ├── RobotStatusPanel.tsx
│   │   │   │   │       └── TeleopStatusPanel.tsx
│   │   │   │   ├── hooks/
│   │   │   │   │   ├── useActiveRobotHealth.ts
│   │   │   │   │   ├── useConfigSchema.ts
│   │   │   │   │   ├── useFaces.ts
│   │   │   │   │   ├── useKeyboardTeleop.ts
│   │   │   │   │   ├── useLiveView.ts
│   │   │   │   │   ├── useLogs.ts
│   │   │   │   │   ├── useMotions.ts
│   │   │   │   │   ├── useNow.ts
│   │   │   │   │   ├── useOccupancyGrid.ts
│   │   │   │   │   ├── usePerceptionRuntime.ts
│   │   │   │   │   ├── useReplay.ts
│   │   │   │   │   ├── useRobotAi.ts
│   │   │   │   │   ├── useRobotAudio.ts
│   │   │   │   │   ├── useRobotCameras.ts
│   │   │   │   │   ├── useRobotIdentity.ts
│   │   │   │   │   ├── useRobotManipulation.ts
│   │   │   │   │   ├── useRobotMapping.ts
│   │   │   │   │   ├── useRobotSafety.ts
│   │   │   │   │   ├── useRobotScopedSnapshot.ts
│   │   │   │   │   ├── useRobotSensors.ts
│   │   │   │   │   ├── useSensorView.ts
│   │   │   │   │   └── useTelemetryConnection.ts
│   │   │   │   ├── layouts/
│   │   │   │   │   ├── DashboardLayout.tsx
│   │   │   │   │   ├── RobotIdentityArea.tsx
│   │   │   │   │   ├── Shell.test.tsx
│   │   │   │   │   └── TopStatusBar.tsx
│   │   │   │   ├── main.tsx
│   │   │   │   ├── pages/
│   │   │   │   │   ├── AiPage.test.tsx
│   │   │   │   │   ├── AiPage.tsx
│   │   │   │   │   ├── FacesPage.test.tsx
│   │   │   │   │   ├── FacesPage.tsx
│   │   │   │   │   ├── LogsPage.test.tsx
│   │   │   │   │   ├── LogsPage.tsx
│   │   │   │   │   ├── ManipulationPage.test.tsx
│   │   │   │   │   ├── ManipulationPage.tsx
│   │   │   │   │   ├── MotionsPage.test.tsx
│   │   │   │   │   ├── MotionsPage.tsx
│   │   │   │   │   ├── NavigationPage.test.tsx
│   │   │   │   │   ├── NavigationPage.tsx
│   │   │   │   │   ├── OverviewPage.test.tsx
│   │   │   │   │   ├── OverviewPage.tsx
│   │   │   │   │   ├── PerceptionPage.test.tsx
│   │   │   │   │   ├── PerceptionPage.tsx
│   │   │   │   │   ├── PlaceholderPage.tsx
│   │   │   │   │   ├── ReplayPage.test.tsx
│   │   │   │   │   ├── ReplayPage.tsx
│   │   │   │   │   ├── SafetyPage.test.tsx
│   │   │   │   │   ├── SafetyPage.tsx
│   │   │   │   │   ├── SensorsPage.test.tsx
│   │   │   │   │   ├── SensorsPage.tsx
│   │   │   │   │   ├── SettingsPage.test.tsx
│   │   │   │   │   ├── SettingsPage.tsx
│   │   │   │   │   ├── SimulationPage.tsx
│   │   │   │   │   ├── TeleopPage.test.tsx
│   │   │   │   │   ├── TeleopPage.tsx
│   │   │   │   │   └── robotIsolation.test.tsx
│   │   │   │   ├── services/
│   │   │   │   │   ├── apiClient.test.ts
│   │   │   │   │   ├── apiClient.ts
│   │   │   │   │   ├── configActions.test.ts
│   │   │   │   │   ├── configActions.ts
│   │   │   │   │   ├── logsQuery.test.ts
│   │   │   │   │   ├── logsQuery.ts
│   │   │   │   │   ├── motionRecovery.test.ts
│   │   │   │   │   ├── motionsRouting.test.ts
│   │   │   │   │   ├── replayPlayer.test.ts
│   │   │   │   │   ├── replayPlayer.ts
│   │   │   │   │   ├── robotManipulation.test.ts
│   │   │   │   │   ├── robotManipulation.ts
│   │   │   │   │   ├── robotMotions.ts
│   │   │   │   │   ├── robotScopedRead.ts
│   │   │   │   │   ├── robotSensors.test.ts
│   │   │   │   │   ├── robotSensors.ts
│   │   │   │   │   ├── robotTasks.test.ts
│   │   │   │   │   ├── robotTasks.ts
│   │   │   │   │   ├── telemetrySocket.ts
│   │   │   │   │   └── teleopRouting.test.ts
│   │   │   │   ├── stores/
│   │   │   │   │   ├── aiStore.ts
│   │   │   │   │   ├── audioStore.ts
│   │   │   │   │   ├── cameraStore.ts
│   │   │   │   │   ├── configStore.ts
│   │   │   │   │   ├── facesStore.ts
│   │   │   │   │   ├── healthStore.test.ts
│   │   │   │   │   ├── healthStore.ts
│   │   │   │   │   ├── logsStore.ts
│   │   │   │   │   ├── manipulationStore.ts
│   │   │   │   │   ├── mappingStore.ts
│   │   │   │   │   ├── perceptionRuntimeStore.ts
│   │   │   │   │   ├── replayStore.ts
│   │   │   │   │   ├── robotScopedCache.test.ts
│   │   │   │   │   ├── robotScopedStore.ts
│   │   │   │   │   ├── robotStore.test.ts
│   │   │   │   │   ├── robotStore.ts
│   │   │   │   │   ├── safetyStore.ts
│   │   │   │   │   ├── sensorStore.ts
│   │   │   │   │   ├── telemetryHistory.test.ts
│   │   │   │   │   ├── telemetryHistory.ts
│   │   │   │   │   └── telemetryStore.ts
│   │   │   │   ├── styles/
│   │   │   │   │   ├── ai.css
│   │   │   │   │   ├── components.css
│   │   │   │   │   ├── designTokens.test.ts
│   │   │   │   │   ├── faces.css
│   │   │   │   │   ├── global.css
│   │   │   │   │   ├── layout.css
│   │   │   │   │   ├── logs.css
│   │   │   │   │   ├── manipulation.css
│   │   │   │   │   ├── motions.css
│   │   │   │   │   ├── navigation.css
│   │   │   │   │   ├── overview.css
│   │   │   │   │   ├── perception.css
│   │   │   │   │   ├── replay.css
│   │   │   │   │   ├── robot-selector.css
│   │   │   │   │   ├── safety.css
│   │   │   │   │   ├── sensors.css
│   │   │   │   │   ├── settings.css
│   │   │   │   │   ├── simulation.css
│   │   │   │   │   ├── teleop.css
│   │   │   │   │   └── tokens.css
│   │   │   │   ├── test/
│   │   │   │   │   ├── fixtures/
│   │   │   │   │   │   ├── ai_context_booster.json
│   │   │   │   │   │   ├── ai_context_unitree.json
│   │   │   │   │   │   ├── ai_conversation_booster.json
│   │   │   │   │   │   ├── ai_tasks_booster.json
│   │   │   │   │   │   ├── config.ts
│   │   │   │   │   │   ├── config_import_preview.json
│   │   │   │   │   │   ├── config_import_rejected.json
│   │   │   │   │   │   ├── config_rejected.json
│   │   │   │   │   │   ├── config_schema.json
│   │   │   │   │   │   ├── config_schema_pending.json
│   │   │   │   │   │   ├── health_mock.json
│   │   │   │   │   │   ├── logs_mixed.json
│   │   │   │   │   │   ├── manipulation_booster_dry_run.json
│   │   │   │   │   │   ├── manipulation_booster_stale.json
│   │   │   │   │   │   ├── manipulation_booster_targets.json
│   │   │   │   │   │   ├── manipulation_interface_simulate.json
│   │   │   │   │   │   ├── manipulation_unitree_pending.json
│   │   │   │   │   │   ├── mapping_booster_live.json
│   │   │   │   │   │   ├── mapping_booster_saved.json
│   │   │   │   │   │   ├── mapping_mock_unavailable.json
│   │   │   │   │   │   ├── motion_catalog.json
│   │   │   │   │   │   ├── motion_catalog_unitree.json
│   │   │   │   │   │   ├── motion_record_damping.json
│   │   │   │   │   │   ├── motion_record_rejected.json
│   │   │   │   │   │   ├── motion_status.json
│   │   │   │   │   │   ├── motion_status_completed.json
│   │   │   │   │   │   ├── motion_status_running.json
│   │   │   │   │   │   ├── motion_status_unitree.json
│   │   │   │   │   │   ├── replay_sessions.json
│   │   │   │   │   │   ├── replay_sessions_empty.json
│   │   │   │   │   │   ├── replay_state_booster_mid.json
│   │   │   │   │   │   ├── replay_state_commands_end.json
│   │   │   │   │   │   ├── robots.json
│   │   │   │   │   │   ├── safety_booster_mock.json
│   │   │   │   │   │   ├── safety_booster_offline.json
│   │   │   │   │   │   ├── safety_unitree_no_runtime.json
│   │   │   │   │   │   ├── safety_unitree_unarmed.json
│   │   │   │   │   │   ├── sensors_booster_mock.json
│   │   │   │   │   │   ├── sensors_booster_ros_no_data.json
│   │   │   │   │   │   ├── sensors_unitree_live.json
│   │   │   │   │   │   ├── sensors_unitree_unavailable.json
│   │   │   │   │   │   ├── snapshot_mock.json
│   │   │   │   │   │   ├── snapshot_ros_no_data.json
│   │   │   │   │   │   └── snapshot_ros_robot.json
│   │   │   │   │   ├── healthFixtures.ts
│   │   │   │   │   └── setup.ts
│   │   │   │   ├── types/
│   │   │   │   │   ├── ai.ts
│   │   │   │   │   ├── aiTasks.ts
│   │   │   │   │   ├── api.ts
│   │   │   │   │   ├── audio.ts
│   │   │   │   │   ├── cameras.ts
│   │   │   │   │   ├── common.ts
│   │   │   │   │   ├── config.ts
│   │   │   │   │   ├── faces.ts
│   │   │   │   │   ├── health.ts
│   │   │   │   │   ├── manipulation.ts
│   │   │   │   │   ├── mapping.ts
│   │   │   │   │   ├── motions.ts
│   │   │   │   │   ├── navigation.ts
│   │   │   │   │   ├── perception.ts
│   │   │   │   │   ├── perceptionRuntime.ts
│   │   │   │   │   ├── replay.ts
│   │   │   │   │   ├── robots.ts
│   │   │   │   │   ├── safety.ts
│   │   │   │   │   ├── sensors.ts
│   │   │   │   │   ├── simulationNavigation.ts
│   │   │   │   │   └── uiStates.ts
│   │   │   │   ├── utils/
│   │   │   │   │   ├── backoff.ts
│   │   │   │   │   ├── cameraGroups.test.ts
│   │   │   │   │   ├── cameraGroups.ts
│   │   │   │   │   ├── capabilityAvailability.ts
│   │   │   │   │   ├── format.test.ts
│   │   │   │   │   ├── format.ts
│   │   │   │   │   ├── keyboardTeleop.test.ts
│   │   │   │   │   ├── keyboardTeleop.ts
│   │   │   │   │   ├── motionPoses.ts
│   │   │   │   │   ├── motionView.ts
│   │   │   │   │   ├── occupancyGrid.test.ts
│   │   │   │   │   ├── occupancyGrid.ts
│   │   │   │   │   ├── overview.ts
│   │   │   │   │   ├── rawImage.test.ts
│   │   │   │   │   ├── rawImage.ts
│   │   │   │   │   ├── replayTimeline.test.ts
│   │   │   │   │   ├── replayTimeline.ts
│   │   │   │   │   ├── robotIdentity.test.ts
│   │   │   │   │   ├── robotIdentity.ts
│   │   │   │   │   ├── robotMedia.ts
│   │   │   │   │   ├── safetyView.ts
│   │   │   │   │   ├── sensorView.ts
│   │   │   │   │   ├── status.test.ts
│   │   │   │   │   ├── status.ts
│   │   │   │   │   ├── teleopAvailability.test.ts
│   │   │   │   │   ├── teleopAvailability.ts
│   │   │   │   │   └── theme.ts
│   │   │   │   └── vite-env.d.ts
│   │   │   ├── tsconfig.app.json
│   │   │   ├── tsconfig.json
│   │   │   ├── tsconfig.node.json
│   │   │   └── vite.config.ts
│   │   └── scripts/
│   │       ├── dev_frontend.sh
│   │       ├── install.sh
│   │       ├── render_t2_arms.py
│   │       ├── render_t2_image.py
│   │       ├── render_t2_poses.py
│   │       ├── start_backend.sh
│   │       └── start_dashboard.sh
│   ├── data/
│   │   └── .gitkeep
│   ├── docs/
│   │   ├── AUTONOMOUS_EXPLORATION_GUIDE.md
│   │   ├── AUTO_SCAN_GUIDE.md
│   │   ├── BOOSTER_T2_NATIVE_INTERFACES.md
│   │   ├── IMPLEMENTATION_PROGRESS.md
│   │   ├── MOTION_RECORDING_GUIDE.md
│   │   ├── PHYSICAL_ROBOT_DEPLOYMENT.md
│   │   ├── ROS2_TOPIC_REFERENCE.md
│   │   ├── SAFETY_AND_LIMITATIONS.md
│   │   ├── SIM2REAL_DEVELOPMENT_GUIDE.md
│   │   ├── SIM2REAL_PROJECT_AUDIT.md
│   │   ├── SLAM_MAPPING_GUIDE.md
│   │   ├── SYSTEM_ARCHITECTURE.md
│   │   ├── TEST_REPORT.md
│   │   ├── TROUBLESHOOTING.md
│   │   ├── dashboard_guide.md
│   │   ├── face_recognition.md
│   │   ├── gazebo_corridor.md
│   │   ├── human_pose.md
│   │   ├── mujoco_walking.md
│   │   ├── physical_t2.md
│   │   ├── physical_t2_offline.md
│   │   ├── physical_t2_onboard.md
│   │   ├── project_guide.md
│   │   ├── revo2_simulation.md
│   │   ├── ros_packages_and_topics.md
│   │   ├── section05/
│   │   │   ├── APPLICATION_BOOTSTRAP.md
│   │   │   ├── DIAGNOSTICS.md
│   │   │   ├── HARDWARE_PENDING.md
│   │   │   ├── READ_ONLY_DDS_PENDING.md
│   │   │   ├── STARTUP_PROFILES.md
│   │   │   ├── STATE_HEALTH.md
│   │   │   ├── ai_api.txt
│   │   │   ├── arm_controller.txt
│   │   │   ├── audio_api.txt
│   │   │   ├── b1_7dof_arm_sdk_example.txt
│   │   │   ├── b1_api_const.txt
│   │   │   ├── b1_arm_sdk_example.txt
│   │   │   ├── b1_loco_api.txt
│   │   │   ├── b1_loco_client.txt
│   │   │   ├── b1_loco_example_client.txt
│   │   │   ├── camera_api.txt
│   │   │   ├── camera_client.txt
│   │   │   ├── channel_factory.txt
│   │   │   ├── channel_publisher.txt
│   │   │   ├── channel_subscriber.txt
│   │   │   ├── high_level_headers.txt
│   │   │   ├── light_api.txt
│   │   │   ├── locomotion_methods.txt
│   │   │   ├── move_controller.txt
│   │   │   ├── network_initialization.txt
│   │   │   ├── public_api_candidates.txt
│   │   │   ├── state_interfaces.txt
│   │   │   └── vision_api.txt
│   │   ├── section06/
│   │   │   ├── DISCOVERY_MODEL.md
│   │   │   ├── REAL_DISCOVERY_PENDING.md
│   │   │   ├── REAL_HARDWARE_TEST_PROCEDURE.md
│   │   │   └── SECTION06_STATUS.md
│   │   ├── section07/
│   │   │   └── SECTION07.md
│   │   ├── section08/
│   │   │   ├── REAL_LOW_STATE_TEST_PROCEDURE.md
│   │   │   └── SECTION08.md
│   │   ├── section09/
│   │   │   ├── REAL_IMU_TEST_PROCEDURE.md
│   │   │   └── SECTION09.md
│   │   ├── section10/
│   │   │   ├── REAL_ODOMETRY_TEST_PROCEDURE.md
│   │   │   └── SECTION10.md
│   │   ├── section11/
│   │   │   ├── REAL_REMOTE_CONTROLLER_TEST_PROCEDURE.md
│   │   │   └── SECTION11.md
│   │   ├── section12/
│   │   │   ├── REAL_POSTURE_TEST_PROCEDURE.md
│   │   │   └── SECTION12.md
│   │   ├── section13/
│   │   │   ├── REAL_LINEAR_MOTION_TEST_PROCEDURE.md
│   │   │   └── SECTION13.md
│   │   ├── section14/
│   │   │   ├── REAL_LATERAL_TEST_PROCEDURE.md
│   │   │   └── SECTION14.md
│   │   ├── section15/
│   │   │   ├── REAL_TURNING_TEST_PROCEDURE.md
│   │   │   └── SECTION15.md
│   │   ├── section16/
│   │   │   ├── REAL_OMNI_TEST_PROCEDURE.md
│   │   │   └── SECTION16.md
│   │   ├── section17/
│   │   │   ├── REAL_SUPERVISED_TEST_PROCEDURE.md
│   │   │   └── SECTION17.md
│   │   ├── section18/
│   │   │   ├── REAL_HEAD_TEST_PROCEDURE.md
│   │   │   └── SECTION18.md
│   │   ├── section19/
│   │   │   ├── REAL_ARM_STATE_TEST_PROCEDURE.md
│   │   │   └── SECTION19.md
│   │   ├── section20/
│   │   │   └── SECTION20.md
│   │   ├── section21/
│   │   │   └── SECTION21.md
│   │   ├── section22/
│   │   │   └── SECTION22.md
│   │   ├── section23/
│   │   │   └── SECTION23.md
│   │   ├── section24/
│   │   │   └── SECTION24.md
│   │   ├── section25/
│   │   │   └── SECTION25.md
│   │   ├── section26/
│   │   │   └── SECTION26.md
│   │   ├── section27/
│   │   │   └── SECTION27.md
│   │   ├── section28/
│   │   │   └── SECTION28.md
│   │   ├── section29/
│   │   │   └── SECTION29.md
│   │   ├── section30/
│   │   │   └── SECTION30.md
│   │   ├── section32/
│   │   │   └── SECTION32.md
│   │   ├── section33/
│   │   │   └── SECTION33.md
│   │   ├── section34/
│   │   │   └── SECTION34.md
│   │   ├── section35/
│   │   │   └── SECTION35.md
│   │   ├── slam_audit.md
│   │   └── slam_validation.md
│   ├── include/
│   │   └── booster_t2/
│   │       ├── action_sequence.hpp
│   │       ├── action_sequence_backend.hpp
│   │       ├── action_sequence_executor.hpp
│   │       ├── action_sequence_formatter.hpp
│   │       ├── action_sequence_store.hpp
│   │       ├── action_validation.hpp
│   │       ├── action_validation_formatter.hpp
│   │       ├── action_validation_service.hpp
│   │       ├── action_validation_store.hpp
│   │       ├── action_validator.hpp
│   │       ├── application.hpp
│   │       ├── application_state_formatter.hpp
│   │       ├── application_state_machine.hpp
│   │       ├── arm_state.hpp
│   │       ├── arm_state_formatter.hpp
│   │       ├── arm_state_monitor.hpp
│   │       ├── arm_state_service.hpp
│   │       ├── arm_state_source.hpp
│   │       ├── arm_state_store.hpp
│   │       ├── arm_state_validator.hpp
│   │       ├── booster_discovery.hpp
│   │       ├── booster_sdk_robot.hpp
│   │       ├── booster_t2_wrapper.hpp
│   │       ├── booster_t2_wrapper_formatter.hpp
│   │       ├── builtin_action.hpp
│   │       ├── builtin_action_controller.hpp
│   │       ├── builtin_action_formatter.hpp
│   │       ├── builtin_action_gate.hpp
│   │       ├── builtin_action_service.hpp
│   │       ├── builtin_action_store.hpp
│   │       ├── command_interface.hpp
│   │       ├── config_loader.hpp
│   │       ├── dexterous_hand.hpp
│   │       ├── dexterous_hand_controller.hpp
│   │       ├── dexterous_hand_formatter.hpp
│   │       ├── dexterous_hand_gate.hpp
│   │       ├── dexterous_hand_service.hpp
│   │       ├── dexterous_hand_store.hpp
│   │       ├── dexterous_hand_validator.hpp
│   │       ├── diagnostics.hpp
│   │       ├── discovery.hpp
│   │       ├── discovery_formatter.hpp
│   │       ├── discovery_service.hpp
│   │       ├── end_effector_capability.hpp
│   │       ├── end_effector_formatter.hpp
│   │       ├── end_effector_guard.hpp
│   │       ├── end_effector_service.hpp
│   │       ├── extended_action_capability.hpp
│   │       ├── extended_action_formatter.hpp
│   │       ├── gamepad_axis.hpp
│   │       ├── gamepad_teleop.hpp
│   │       ├── gamepad_teleop_evaluator.hpp
│   │       ├── gamepad_teleop_formatter.hpp
│   │       ├── gamepad_teleop_mapper.hpp
│   │       ├── gripper_control.hpp
│   │       ├── gripper_controller.hpp
│   │       ├── gripper_formatter.hpp
│   │       ├── gripper_gate.hpp
│   │       ├── gripper_service.hpp
│   │       ├── gripper_store.hpp
│   │       ├── gripper_validator.hpp
│   │       ├── head_control.hpp
│   │       ├── head_control_formatter.hpp
│   │       ├── head_control_gate.hpp
│   │       ├── head_control_service.hpp
│   │       ├── head_control_store.hpp
│   │       ├── head_control_validator.hpp
│   │       ├── health_monitor.hpp
│   │       ├── identity_store.hpp
│   │       ├── imu_formatter.hpp
│   │       ├── imu_monitor.hpp
│   │       ├── imu_service.hpp
│   │       ├── imu_source.hpp
│   │       ├── imu_state.hpp
│   │       ├── imu_store.hpp
│   │       ├── imu_validator.hpp
│   │       ├── keyboard_teleop.hpp
│   │       ├── keyboard_teleop_evaluator.hpp
│   │       ├── keyboard_teleop_formatter.hpp
│   │       ├── keyboard_teleop_mapper.hpp
│   │       ├── lateral_motion.hpp
│   │       ├── lateral_motion_formatter.hpp
│   │       ├── lateral_motion_gate.hpp
│   │       ├── lateral_motion_service.hpp
│   │       ├── lateral_motion_store.hpp
│   │       ├── lateral_motion_validator.hpp
│   │       ├── linear_motion.hpp
│   │       ├── linear_motion_formatter.hpp
│   │       ├── linear_motion_gate.hpp
│   │       ├── linear_motion_service.hpp
│   │       ├── linear_motion_store.hpp
│   │       ├── linear_motion_validator.hpp
│   │       ├── linux_gamepad.hpp
│   │       ├── locomotion_supervisor.hpp
│   │       ├── locomotion_supervisor_formatter.hpp
│   │       ├── locomotion_watchdog.hpp
│   │       ├── low_level_state.hpp
│   │       ├── low_level_state_formatter.hpp
│   │       ├── low_level_state_monitor.hpp
│   │       ├── low_level_state_service.hpp
│   │       ├── low_level_state_source.hpp
│   │       ├── low_level_state_store.hpp
│   │       ├── mock_action_sequence_backend.hpp
│   │       ├── mock_arm_state_source.hpp
│   │       ├── mock_builtin_action_controller.hpp
│   │       ├── mock_dexterous_hand_controller.hpp
│   │       ├── mock_discovery.hpp
│   │       ├── mock_gripper_controller.hpp
│   │       ├── mock_head_controller.hpp
│   │       ├── mock_imu_source.hpp
│   │       ├── mock_lateral_motion_controller.hpp
│   │       ├── mock_linear_motion_controller.hpp
│   │       ├── mock_low_level_state_source.hpp
│   │       ├── mock_mode_status_provider.hpp
│   │       ├── mock_odometry_source.hpp
│   │       ├── mock_omni_motion_controller.hpp
│   │       ├── mock_posture_controller.hpp
│   │       ├── mock_remote_controller_source.hpp
│   │       ├── mock_robot.hpp
│   │       ├── mock_state_source.hpp
│   │       ├── mock_trained_trajectory_backend.hpp
│   │       ├── mock_turning_motion_controller.hpp
│   │       ├── mode_status_formatter.hpp
│   │       ├── mode_status_provider.hpp
│   │       ├── mode_status_service.hpp
│   │       ├── mode_status_store.hpp
│   │       ├── odometry_continuity.hpp
│   │       ├── odometry_formatter.hpp
│   │       ├── odometry_monitor.hpp
│   │       ├── odometry_service.hpp
│   │       ├── odometry_source.hpp
│   │       ├── odometry_state.hpp
│   │       ├── odometry_store.hpp
│   │       ├── odometry_validator.hpp
│   │       ├── omni_motion.hpp
│   │       ├── omni_motion_formatter.hpp
│   │       ├── omni_motion_gate.hpp
│   │       ├── omni_motion_service.hpp
│   │       ├── omni_motion_store.hpp
│   │       ├── omni_motion_validator.hpp
│   │       ├── posture_control.hpp
│   │       ├── posture_formatter.hpp
│   │       ├── posture_gate.hpp
│   │       ├── posture_service.hpp
│   │       ├── posture_store.hpp
│   │       ├── profile.hpp
│   │       ├── remote_controller_formatter.hpp
│   │       ├── remote_controller_monitor.hpp
│   │       ├── remote_controller_service.hpp
│   │       ├── remote_controller_source.hpp
│   │       ├── remote_controller_state.hpp
│   │       ├── remote_controller_store.hpp
│   │       ├── remote_controller_validator.hpp
│   │       ├── replay_data.hpp
│   │       ├── replay_engine.hpp
│   │       ├── replay_formatter.hpp
│   │       ├── replay_loader.hpp
│   │       ├── replay_validator.hpp
│   │       ├── robot_config.hpp
│   │       ├── robot_interface.hpp
│   │       ├── robot_mode_status.hpp
│   │       ├── robot_state.hpp
│   │       ├── state_health.hpp
│   │       ├── state_store.hpp
│   │       ├── t2_arm_joint_map.hpp
│   │       ├── t2_end_effector_capabilities.hpp
│   │       ├── telemetry_formatter.hpp
│   │       ├── telemetry_logger.hpp
│   │       ├── telemetry_record.hpp
│   │       ├── telemetry_validator.hpp
│   │       ├── trained_trajectory.hpp
│   │       ├── trained_trajectory_backend.hpp
│   │       ├── trained_trajectory_formatter.hpp
│   │       ├── trained_trajectory_service.hpp
│   │       ├── trained_trajectory_validator.hpp
│   │       ├── turning_motion.hpp
│   │       ├── turning_motion_formatter.hpp
│   │       ├── turning_motion_gate.hpp
│   │       ├── turning_motion_service.hpp
│   │       ├── turning_motion_store.hpp
│   │       └── turning_motion_validator.hpp
│   ├── logs/
│   │   └── .gitkeep
│   ├── python/
│   │   ├── booster_t2_actions/
│   │   │   ├── __init__.py
│   │   │   ├── backends.py
│   │   │   ├── catalog.py
│   │   │   ├── lifecycle.py
│   │   │   ├── port.py
│   │   │   └── rpc_backend.py
│   │   └── tests/
│   │       ├── conftest.py
│   │       ├── test_architecture.py
│   │       ├── test_lifecycle.py
│   │       ├── test_port.py
│   │       ├── test_rpc_backend.py
│   │       └── test_sdk_contract.py
│   ├── revo2_setup/
│   │   ├── .gitignore
│   │   ├── 02_offline/
│   │   │   ├── apt_requirements.txt
│   │   │   ├── requirements.txt
│   │   │   └── source-revisions.txt
│   │   ├── 03_validation/
│   │   │   └── scripts/
│   │   │       └── check_layout.sh
│   │   └── README.md
│   ├── ros2_ws/
│   │   └── src/
│   │       ├── booster_ros2_interface/
│   │       │   ├── .clang-format
│   │       │   ├── .gitignore
│   │       │   ├── CMakeLists.txt
│   │       │   ├── README.md
│   │       │   ├── VENDORED.md
│   │       │   ├── include/
│   │       │   │   └── booster_interface/
│   │       │   │       └── booster_interface/
│   │       │   │           ├── message_utils.hpp
│   │       │   │           └── third_party/
│   │       │   │               └── nlohmann_json/
│   │       │   │                   └── json.hpp
│   │       │   ├── msg/
│   │       │   │   ├── BoosterApiReqMsg.msg
│   │       │   │   ├── BoosterApiRespMsg.msg
│   │       │   │   ├── ButtonEventMsg.msg
│   │       │   │   ├── FallDownState.msg
│   │       │   │   ├── HandActionStatus.msg
│   │       │   │   ├── HandCommand.msg
│   │       │   │   ├── HandDdsMsg.msg
│   │       │   │   ├── HandParam.msg
│   │       │   │   ├── ImuState.msg
│   │       │   │   ├── LowCmd.msg
│   │       │   │   ├── LowState.msg
│   │       │   │   ├── MotorCmd.msg
│   │       │   │   ├── MotorState.msg
│   │       │   │   ├── Odometer.msg
│   │       │   │   ├── ProneBodyControlStatus.msg
│   │       │   │   ├── RawBytesMsg.msg
│   │       │   │   ├── RemoteControllerState.msg
│   │       │   │   ├── RobotReplayTrajID.msg
│   │       │   │   ├── RobotStatesMsg.msg
│   │       │   │   └── Subtitle.msg
│   │       │   ├── package.xml
│   │       │   └── srv/
│   │       │       ├── AgentService.srv
│   │       │       └── RpcService.srv
│   │       ├── booster_sdk_msgs/
│   │       │   ├── CMakeLists.txt
│   │       │   ├── README.md
│   │       │   ├── audio/
│   │       │   │   ├── AudioCaptureFrameTopic.idl
│   │       │   │   └── AudioTopicHeader.idl
│   │       │   ├── msg/
│   │       │   │   ├── RpcReqMsg.msg
│   │       │   │   └── RpcRespMsg.msg
│   │       │   └── package.xml
│   │       ├── booster_t2_bringup/
│   │       │   ├── booster_t2_bringup/
│   │       │   │   └── __init__.py
│   │       │   ├── launch/
│   │       │   │   └── full_system.launch.py
│   │       │   ├── package.xml
│   │       │   ├── resource/
│   │       │   │   └── booster_t2_bringup
│   │       │   ├── setup.cfg
│   │       │   └── setup.py
│   │       ├── booster_t2_native_adapter/
│   │       │   ├── booster_t2_native_adapter/
│   │       │   │   ├── __init__.py
│   │       │   │   └── input_monitor.py
│   │       │   ├── package.xml
│   │       │   ├── resource/
│   │       │   │   └── booster_t2_native_adapter
│   │       │   ├── setup.cfg
│   │       │   └── setup.py
│   │       ├── booster_t2_perception/
│   │       │   ├── booster_t2_perception/
│   │       │   │   ├── __init__.py
│   │       │   │   ├── debug_image_saver_node.py
│   │       │   │   ├── extended_camera_node.py
│   │       │   │   ├── face_detector_node.py
│   │       │   │   ├── face_enrollment.py
│   │       │   │   ├── face_environment_probe.py
│   │       │   │   ├── face_playback.py
│   │       │   │   ├── face_recognition_node.py
│   │       │   │   ├── fake_camera_node.py
│   │       │   │   ├── fastener_geometry.py
│   │       │   │   ├── fastener_perception_node.py
│   │       │   │   ├── human_pose_node.py
│   │       │   │   ├── image_debug_node.py
│   │       │   │   ├── image_sequence_camera_node.py
│   │       │   │   ├── object_detection_node.py
│   │       │   │   ├── objects_json_saver_node.py
│   │       │   │   ├── ocr_engine.py
│   │       │   │   ├── ocr_node.py
│   │       │   │   ├── ocr_visualizer.py
│   │       │   │   ├── opencv_perception_node.py
│   │       │   │   ├── paths.py
│   │       │   │   ├── perception_fusion_node.py
│   │       │   │   ├── perception_runtime_manager_node.py
│   │       │   │   ├── save_segmentation_image_once.py
│   │       │   │   ├── yolo_engine.py
│   │       │   │   ├── yolo_node.py
│   │       │   │   └── yolo_segmentation_node.py
│   │       │   ├── config/
│   │       │   │   ├── camera.yaml
│   │       │   │   ├── face_detector.yaml
│   │       │   │   ├── fake_camera.yaml
│   │       │   │   ├── image_debug.yaml
│   │       │   │   ├── object_detection.yaml
│   │       │   │   ├── ocr.yaml
│   │       │   │   └── yolo.yaml
│   │       │   ├── launch/
│   │       │   │   ├── combined_perception.launch.py
│   │       │   │   ├── face_detector.launch.py
│   │       │   │   ├── face_recognition.launch.py
│   │       │   │   ├── face_video_demo.launch.py
│   │       │   │   ├── fake_camera.launch.py
│   │       │   │   ├── fake_camera_debug.launch.py
│   │       │   │   ├── fake_camera_object_detection.launch.py
│   │       │   │   ├── fastener_perception.launch.py
│   │       │   │   ├── human_pose.launch.py
│   │       │   │   ├── image_debug.launch.py
│   │       │   │   ├── object_detection.launch.py
│   │       │   │   ├── ocr_perception.launch.py
│   │       │   │   └── yolo_perception.launch.py
│   │       │   ├── offline_pkg/
│   │       │   │   ├── 04_TEST_LOGS/
│   │       │   │   │   ├── fake_camera_output.jpg
│   │       │   │   │   ├── yolo_detection_result/
│   │       │   │   │   │   └── bus_test/
│   │       │   │   │   │       └── bus.jpg
│   │       │   │   │   └── yolo_object_json/
│   │       │   │   │       ├── latest_objects_pretty.json
│   │       │   │   │       └── yolo_objects.jsonl
│   │       │   │   ├── 05_MODELS/
│   │       │   │   │   ├── PP-OCRv5_mobile_det/
│   │       │   │   │   │   ├── inference.json
│   │       │   │   │   │   ├── inference.pdiparams
│   │       │   │   │   │   └── inference.yml
│   │       │   │   │   ├── PP-OCRv5_mobile_rec/
│   │       │   │   │   │   ├── inference.json
│   │       │   │   │   │   ├── inference.pdiparams
│   │       │   │   │   │   └── inference.yml
│   │       │   │   │   ├── fastener_yoloe11s_prompts.npy
│   │       │   │   │   ├── yolo26m-objv1-150.pt
│   │       │   │   │   ├── yolov8n-seg.pt
│   │       │   │   │   └── yolov8n.pt
│   │       │   │   └── 06_TEST_IMAGES/
│   │       │   │       ├── ocr/
│   │       │   │       │   ├── ocr_01_nameplate.jpg
│   │       │   │       │   ├── ocr_02_bilingual.jpg
│   │       │   │       │   └── ocr_05_nameplate.jpg
│   │       │   │       ├── test 25.png
│   │       │   │       ├── test11.jpg
│   │       │   │       ├── test13.jpg
│   │       │   │       ├── test14.jpg
│   │       │   │       ├── test15.jpg
│   │       │   │       ├── test2.jpg
│   │       │   │       ├── test21.png
│   │       │   │       ├── test22.png
│   │       │   │       ├── test24.png
│   │       │   │       ├── test3.jpg
│   │       │   │       └── yolo/
│   │       │   │           ├── yolo_01_office.jpg
│   │       │   │           ├── yolo_02_bus.jpg
│   │       │   │           ├── yolo_03_people.jpg
│   │       │   │           └── yolo_05_fasteners.jpg
│   │       │   ├── package.xml
│   │       │   ├── resource/
│   │       │   │   └── booster_t2_perception
│   │       │   ├── setup.cfg
│   │       │   ├── setup.py
│   │       │   ├── test/
│   │       │   │   ├── test_copyright.py
│   │       │   │   ├── test_flake8.py
│   │       │   │   └── test_pep257.py
│   │       │   └── tools/
│   │       │       └── image_debug_node.py
│   │       ├── booster_t2_retarget/
│   │       │   ├── booster_t2_retarget/
│   │       │   │   ├── __init__.py
│   │       │   │   ├── action_browser.py
│   │       │   │   ├── batch.py
│   │       │   │   ├── bvh.py
│   │       │   │   ├── bvh_retarget_node.py
│   │       │   │   ├── catalog.py
│   │       │   │   ├── live_pose.py
│   │       │   │   ├── live_pose_viewer.py
│   │       │   │   ├── lower_body.py
│   │       │   │   ├── upper_body.py
│   │       │   │   └── whole_body.py
│   │       │   ├── launch/
│   │       │   │   ├── bvh_retarget.launch.py
│   │       │   │   └── human_pose_mujoco.launch.py
│   │       │   ├── package.xml
│   │       │   ├── resource/
│   │       │   │   └── booster_t2_retarget
│   │       │   ├── setup.cfg
│   │       │   ├── setup.py
│   │       │   └── test/
│   │       │       └── test_batch_preview.py
│   │       ├── booster_t2_ros_bridge/
│   │       │   ├── CMakeLists.txt
│   │       │   ├── include/
│   │       │   │   └── booster_t2_ros_bridge/
│   │       │   │       ├── action_payloads.hpp
│   │       │   │       ├── battery.hpp
│   │       │   │       ├── booster_sdk_locomotion_backend.hpp
│   │       │   │       ├── ros_teleop_core.hpp
│   │       │   │       └── ros_teleop_formatter.hpp
│   │       │   ├── launch/
│   │       │   │   ├── booster_t2_bridge.launch.py
│   │       │   │   └── booster_t2_teleop.launch.py
│   │       │   ├── package.xml
│   │       │   ├── src/
│   │       │   │   ├── booster_sdk_locomotion_backend.cpp
│   │       │   │   ├── booster_t2_actions_node.cpp
│   │       │   │   ├── booster_t2_bridge_node.cpp
│   │       │   │   ├── booster_t2_teleop_node.cpp
│   │       │   │   ├── ros_teleop_core.cpp
│   │       │   │   └── ros_teleop_formatter.cpp
│   │       │   └── test/
│   │       │       ├── test_action_payloads.cpp
│   │       │       ├── test_battery_relay.cpp
│   │       │       ├── test_bridge_contract.py
│   │       │       └── test_ros_teleop_core.cpp
│   │       ├── booster_t2_sim2real/
│   │       │   ├── booster_t2_sim2real/
│   │       │   │   ├── __init__.py
│   │       │   │   ├── capture.py
│   │       │   │   ├── motion_file.py
│   │       │   │   └── stationary_scan.py
│   │       │   ├── package.xml
│   │       │   ├── resource/
│   │       │   │   └── booster_t2_sim2real
│   │       │   ├── setup.cfg
│   │       │   └── setup.py
│   │       └── booster_t2_slam/
│   │           ├── LICENSE
│   │           ├── README.md
│   │           ├── booster_t2_slam/
│   │           │   ├── __init__.py
│   │           │   ├── autonomy_permit.py
│   │           │   ├── benchmark_slam.py
│   │           │   ├── cart_keyboard.py
│   │           │   ├── corridor_apriltags.py
│   │           │   ├── frontier_route.py
│   │           │   ├── gazebo_camera_route.py
│   │           │   ├── gazebo_corridor_mission.py
│   │           │   ├── gazebo_corridor_odometry.py
│   │           │   ├── gazebo_path_follower.py
│   │           │   ├── physical_frontier.py
│   │           │   ├── rgbd_navigation_goal.py
│   │           │   ├── rgbd_playback_node.py
│   │           │   ├── sim_cart_pose.py
│   │           │   ├── sim_sensor_rig.py
│   │           │   ├── tum_dataset.py
│   │           │   └── validate_slam.py
│   │           ├── config/
│   │           │   ├── gazebo_corridor.config
│   │           │   ├── gazebo_corridor.rviz
│   │           │   ├── gazebo_corridor_navigation.yaml
│   │           │   ├── gazebo_corridor_survey.yaml
│   │           │   ├── gazebo_head.urdf
│   │           │   ├── gazebo_rgbd.rviz
│   │           │   ├── gazebo_rgbd_bridge.yaml
│   │           │   ├── gazebo_room.config
│   │           │   ├── gazebo_t2_walk.rviz
│   │           │   ├── physical_navigation.rviz
│   │           │   ├── rgbd_navigation.yaml
│   │           │   └── slam.rviz
│   │           ├── launch/
│   │           │   ├── camera_tf.launch.py
│   │           │   ├── gazebo_corridor.launch.py
│   │           │   ├── gazebo_rgbd_mapping.launch.py
│   │           │   ├── physical_exploration.launch.py
│   │           │   ├── physical_navigation_preview.launch.py
│   │           │   ├── physical_robot.launch.py
│   │           │   ├── rgbd_mapping.launch.py
│   │           │   ├── rgbd_navigation.launch.py
│   │           │   ├── rgbd_odometry.launch.py
│   │           │   ├── simulation.launch.py
│   │           │   ├── slam.launch.py
│   │           │   └── slam_simulation.launch.py
│   │           ├── models/
│   │           │   ├── corridor_bench/
│   │           │   │   ├── model.config
│   │           │   │   └── model.sdf
│   │           │   ├── corridor_cart/
│   │           │   │   ├── model.config
│   │           │   │   └── model.sdf
│   │           │   ├── corridor_desk/
│   │           │   │   ├── model.config
│   │           │   │   └── model.sdf
│   │           │   └── corridor_textures/
│   │           │       ├── basketball.png
│   │           │       ├── floor-tiles.png
│   │           │       ├── football.png
│   │           │       ├── portrait-cheerful.png
│   │           │       ├── portrait-sad.png
│   │           │       ├── portrait-surprised.png
│   │           │       ├── tag36h11-00.png
│   │           │       ├── tag36h11-01.png
│   │           │       ├── tag36h11-02.png
│   │           │       ├── tag36h11-03.png
│   │           │       ├── tag36h11-04.png
│   │           │       ├── tag36h11-05.png
│   │           │       └── volleyball.png
│   │           ├── package.xml
│   │           ├── reference/
│   │           │   ├── gazebo_rgbd_slam.launch.py
│   │           │   ├── rgbd_odometry_test.launch.py
│   │           │   └── rtabmap_rgbd_mapping.launch.py
│   │           ├── resource/
│   │           │   └── booster_t2_slam
│   │           ├── setup.cfg
│   │           ├── setup.py
│   │           └── worlds/
│   │               ├── booster_rgbd_corridor.sdf
│   │               └── booster_rgbd_room.sdf
│   ├── sdk/
│   │   ├── booster_robotics_sdk/
│   │   │   ├── .gitignore
│   │   │   ├── CMakeLists.txt
│   │   │   ├── LICENSE
│   │   │   ├── README.md
│   │   │   ├── example/
│   │   │   │   ├── high_level/
│   │   │   │   │   ├── b1_7dof_arm_sdk_example.cpp
│   │   │   │   │   ├── b1_arm_sdk_example.cpp
│   │   │   │   │   └── b1_loco_example_client.cpp
│   │   │   │   └── low_level/
│   │   │   │       ├── b1_7dof_arm_low_sdk_example.cpp
│   │   │   │       ├── b1_low_sdk_example.cpp
│   │   │   │       ├── battery_state_subscriber.cpp
│   │   │   │       ├── low_level_hand_data_subscriber.cpp
│   │   │   │       ├── low_level_publisher.cpp
│   │   │   │       ├── low_level_subscriber.cpp
│   │   │   │       └── odometer_example.cpp
│   │   │   ├── include/
│   │   │   │   ├── booster/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   └── dds/
│   │   │   │   │   │       ├── dds_callback.hpp
│   │   │   │   │   │       ├── dds_entity.hpp
│   │   │   │   │   │       ├── dds_factory_model.hpp
│   │   │   │   │   │       └── dds_topic_channel.hpp
│   │   │   │   │   ├── idl/
│   │   │   │   │   │   ├── ai/
│   │   │   │   │   │   │   ├── AsrChunk.h
│   │   │   │   │   │   │   └── Subtitle.h
│   │   │   │   │   │   ├── audio/
│   │   │   │   │   │   │   ├── AudioCaptureFrameTopic.h
│   │   │   │   │   │   │   ├── AudioCommon.h
│   │   │   │   │   │   │   ├── AudioControl.h
│   │   │   │   │   │   │   ├── AudioErrorTopic.h
│   │   │   │   │   │   │   ├── AudioEventTopic.h
│   │   │   │   │   │   │   ├── AudioProgressTopic.h
│   │   │   │   │   │   │   ├── AudioTopic.h
│   │   │   │   │   │   │   ├── BluetoothEventTopic.h
│   │   │   │   │   │   │   ├── GetDoaAngleRequest.h
│   │   │   │   │   │   │   ├── GetDoaAngleResponse.h
│   │   │   │   │   │   │   ├── GetSystemMuteRequest.h
│   │   │   │   │   │   │   ├── GetSystemMuteResponse.h
│   │   │   │   │   │   │   ├── GetSystemVolumeRequest.h
│   │   │   │   │   │   │   ├── GetSystemVolumeResponse.h
│   │   │   │   │   │   │   ├── InitPlayerRequest.h
│   │   │   │   │   │   │   ├── InitPlayerResponse.h
│   │   │   │   │   │   │   ├── InitRecorderRequest.h
│   │   │   │   │   │   │   ├── InitRecorderResponse.h
│   │   │   │   │   │   │   ├── PlayerInfoResponse.h
│   │   │   │   │   │   │   ├── RecorderInfoResponse.h
│   │   │   │   │   │   │   ├── RegisterClientRequest.h
│   │   │   │   │   │   │   ├── RegisterClientResponse.h
│   │   │   │   │   │   │   ├── SendPcmData.h
│   │   │   │   │   │   │   ├── ServiceResult.h
│   │   │   │   │   │   │   ├── SessionMeta.h
│   │   │   │   │   │   │   ├── SessionRequest.h
│   │   │   │   │   │   │   ├── SetPlayerVolume.h
│   │   │   │   │   │   │   ├── SetSystemMute.h
│   │   │   │   │   │   │   └── SetSystemVolume.h
│   │   │   │   │   │   ├── b1/
│   │   │   │   │   │   │   ├── BatteryState.h
│   │   │   │   │   │   │   ├── ButtonEvent.h
│   │   │   │   │   │   │   ├── FallDownState.h
│   │   │   │   │   │   │   ├── Hand.h
│   │   │   │   │   │   │   ├── HandReplyData.h
│   │   │   │   │   │   │   ├── HandReplyParam.h
│   │   │   │   │   │   │   ├── HandTouchData.h
│   │   │   │   │   │   │   ├── HandTouchParam.h
│   │   │   │   │   │   │   ├── ImuInfo.h
│   │   │   │   │   │   │   ├── ImuState.h
│   │   │   │   │   │   │   ├── Kick.h
│   │   │   │   │   │   │   ├── LightControlMsg.h
│   │   │   │   │   │   │   ├── LightPixel.h
│   │   │   │   │   │   │   ├── LowCmd.h
│   │   │   │   │   │   │   ├── LowState.h
│   │   │   │   │   │   │   ├── MotorCmd.h
│   │   │   │   │   │   │   ├── MotorState.h
│   │   │   │   │   │   │   ├── Odometer.h
│   │   │   │   │   │   │   ├── ProneBodyControlStatus.h
│   │   │   │   │   │   │   ├── RemoteControllerState.h
│   │   │   │   │   │   │   ├── RobocupBehaviorStatus.h
│   │   │   │   │   │   │   ├── RobotDdsBatteryStatus.h
│   │   │   │   │   │   │   ├── RobotDdsImuStatus.h
│   │   │   │   │   │   │   ├── RobotDdsJointStatus.h
│   │   │   │   │   │   │   ├── RobotModel.h
│   │   │   │   │   │   │   ├── RobotProcessState.h
│   │   │   │   │   │   │   ├── RobotProcessStateMsg.h
│   │   │   │   │   │   │   ├── RobotReplayTrajID.h
│   │   │   │   │   │   │   ├── RobotStates.h
│   │   │   │   │   │   │   ├── RobotStatusDdsMsg.h
│   │   │   │   │   │   │   └── TrainedTrajStatus.h
│   │   │   │   │   │   ├── builtin_interfaces/
│   │   │   │   │   │   │   └── Time.h
│   │   │   │   │   │   ├── camera/
│   │   │   │   │   │   │   └── Camera.h
│   │   │   │   │   │   ├── geometry_msgs/
│   │   │   │   │   │   │   ├── Point.h
│   │   │   │   │   │   │   ├── Pose.h
│   │   │   │   │   │   │   ├── PoseStamped.h
│   │   │   │   │   │   │   ├── PoseWithCovariance.h
│   │   │   │   │   │   │   ├── Quaternion.h
│   │   │   │   │   │   │   ├── Transform.h
│   │   │   │   │   │   │   ├── TransformStamped.h
│   │   │   │   │   │   │   ├── Twist.h
│   │   │   │   │   │   │   ├── TwistWithCovariance.h
│   │   │   │   │   │   │   └── Vector3.h
│   │   │   │   │   │   ├── nav_msgs/
│   │   │   │   │   │   │   └── Odometry.h
│   │   │   │   │   │   ├── rpc/
│   │   │   │   │   │   │   ├── RpcReqMsg.h
│   │   │   │   │   │   │   └── RpcRespMsg.h
│   │   │   │   │   │   ├── sensor_msgs/
│   │   │   │   │   │   │   ├── CameraInfo.h
│   │   │   │   │   │   │   ├── CompressedImage.h
│   │   │   │   │   │   │   ├── Image.h
│   │   │   │   │   │   │   ├── Imu.h
│   │   │   │   │   │   │   ├── JointState.h
│   │   │   │   │   │   │   └── RegionOfInterest.h
│   │   │   │   │   │   └── std_msgs/
│   │   │   │   │   │       └── Header.h
│   │   │   │   │   ├── robot/
│   │   │   │   │   │   ├── ai/
│   │   │   │   │   │   │   ├── api.hpp
│   │   │   │   │   │   │   ├── client.hpp
│   │   │   │   │   │   │   └── const.hpp
│   │   │   │   │   │   ├── audio/
│   │   │   │   │   │   │   ├── audio_capture_stream.h
│   │   │   │   │   │   │   ├── audio_localizer.h
│   │   │   │   │   │   │   ├── audio_manager.h
│   │   │   │   │   │   │   ├── audio_player.h
│   │   │   │   │   │   │   ├── audio_recorder.h
│   │   │   │   │   │   │   └── audio_types.h
│   │   │   │   │   │   ├── b1/
│   │   │   │   │   │   │   ├── arm_controller.hpp
│   │   │   │   │   │   │   ├── b1_api_const.hpp
│   │   │   │   │   │   │   ├── b1_loco_api.hpp
│   │   │   │   │   │   │   ├── b1_loco_client.hpp
│   │   │   │   │   │   │   └── move_controller.hpp
│   │   │   │   │   │   ├── camera/
│   │   │   │   │   │   │   ├── camera_api.hpp
│   │   │   │   │   │   │   └── camera_client.hpp
│   │   │   │   │   │   ├── channel/
│   │   │   │   │   │   │   ├── channel_factory.hpp
│   │   │   │   │   │   │   ├── channel_publisher.hpp
│   │   │   │   │   │   │   └── channel_subscriber.hpp
│   │   │   │   │   │   ├── common/
│   │   │   │   │   │   │   ├── camera_info_parser.hpp
│   │   │   │   │   │   │   ├── device_info.hpp
│   │   │   │   │   │   │   ├── device_info_parser.hpp
│   │   │   │   │   │   │   ├── entities.hpp
│   │   │   │   │   │   │   └── robot_shared.hpp
│   │   │   │   │   │   ├── device/
│   │   │   │   │   │   │   └── light/
│   │   │   │   │   │   │       ├── light_control_api.hpp
│   │   │   │   │   │   │       └── light_control_client.hpp
│   │   │   │   │   │   ├── rpc/
│   │   │   │   │   │   │   ├── error.hpp
│   │   │   │   │   │   │   ├── request.hpp
│   │   │   │   │   │   │   ├── request_header.hpp
│   │   │   │   │   │   │   ├── response.hpp
│   │   │   │   │   │   │   ├── response_header.hpp
│   │   │   │   │   │   │   ├── rpc_client.hpp
│   │   │   │   │   │   │   └── rpc_server.hpp
│   │   │   │   │   │   ├── vision/
│   │   │   │   │   │   │   ├── handeye_calib_api.hpp
│   │   │   │   │   │   │   ├── handeye_calib_client.hpp
│   │   │   │   │   │   │   ├── vision_api.hpp
│   │   │   │   │   │   │   └── vision_client.hpp
│   │   │   │   │   │   └── x5_camera/
│   │   │   │   │   │       ├── x5_camera_api.hpp
│   │   │   │   │   │       ├── x5_camera_api_const.hpp
│   │   │   │   │   │       └── x5_camera_client.hpp
│   │   │   │   │   └── third_party/
│   │   │   │   │       └── nlohmann_json/
│   │   │   │   │           └── json.hpp
│   │   │   │   └── booster_fastdds/
│   │   │   │       ├── fastcdr/
│   │   │   │       │   ├── Cdr.h
│   │   │   │       │   ├── CdrEncoding.hpp
│   │   │   │       │   ├── CdrSizeCalculator.hpp
│   │   │   │       │   ├── FastBuffer.h
│   │   │   │       │   ├── FastCdr.h
│   │   │   │       │   ├── cdr/
│   │   │   │       │   │   └── fixed_size_string.hpp
│   │   │   │       │   ├── config.h
│   │   │   │       │   ├── detail/
│   │   │   │       │   │   └── container_recursive_inspector.hpp
│   │   │   │       │   ├── eProsima_auto_link.h
│   │   │   │       │   ├── exceptions/
│   │   │   │       │   │   ├── BadOptionalAccessException.hpp
│   │   │   │       │   │   ├── BadParamException.h
│   │   │   │       │   │   ├── Exception.h
│   │   │   │       │   │   ├── LockedExternalAccessException.hpp
│   │   │   │       │   │   └── NotEnoughMemoryException.h
│   │   │   │       │   ├── fastcdr_dll.h
│   │   │   │       │   └── xcdr/
│   │   │   │       │       ├── MemberId.hpp
│   │   │   │       │       ├── detail/
│   │   │   │       │       │   └── optional.hpp
│   │   │   │       │       ├── external.hpp
│   │   │   │       │       └── optional.hpp
│   │   │   │       ├── fastdds/
│   │   │   │       │   ├── builtin/
│   │   │   │       │   │   ├── common/
│   │   │   │       │   │   │   └── RPCHeadersImplCdrAux.ipp
│   │   │   │       │   │   └── typelookup/
│   │   │   │       │   │       └── common/
│   │   │   │       │   │           └── TypeLookupTypesCdrAux.ipp
│   │   │   │       │   ├── core/
│   │   │   │       │   │   ├── condition/
│   │   │   │       │   │   │   ├── ConditionNotifier.hpp
│   │   │   │       │   │   │   ├── StatusConditionImpl.hpp
│   │   │   │       │   │   │   └── WaitSetImpl.hpp
│   │   │   │       │   │   └── policy/
│   │   │   │       │   │       ├── ParameterList.hpp
│   │   │   │       │   │       ├── ParameterSerializer.hpp
│   │   │   │       │   │       ├── QosPoliciesSerializer.hpp
│   │   │   │       │   │       └── QosPolicyUtils.hpp
│   │   │   │       │   ├── dds/
│   │   │   │       │   │   ├── builtin/
│   │   │   │       │   │   │   ├── common/
│   │   │   │       │   │   │   │   ├── ReplyHeader.hpp
│   │   │   │       │   │   │   │   ├── RequestHeader.hpp
│   │   │   │       │   │   │   │   └── Types.hpp
│   │   │   │       │   │   │   ├── topic/
│   │   │   │       │   │   │   │   ├── BuiltinTopicKey.hpp
│   │   │   │       │   │   │   │   ├── ParticipantBuiltinTopicData.hpp
│   │   │   │       │   │   │   │   ├── PublicationBuiltinTopicData.hpp
│   │   │   │       │   │   │   │   ├── SubscriptionBuiltinTopicData.hpp
│   │   │   │       │   │   │   │   └── TopicBuiltinTopicData.hpp
│   │   │   │       │   │   │   └── typelookup/
│   │   │   │       │   │   │       ├── TypeLookupManager.hpp
│   │   │   │       │   │   │       ├── TypeLookupReplyListener.hpp
│   │   │   │       │   │   │       ├── TypeLookupRequestListener.hpp
│   │   │   │       │   │   │       └── common/
│   │   │   │       │   │   │           └── TypeLookupTypes.hpp
│   │   │   │       │   │   ├── common/
│   │   │   │       │   │   │   └── InstanceHandle.hpp
│   │   │   │       │   │   ├── core/
│   │   │   │       │   │   │   ├── Entity.hpp
│   │   │   │       │   │   │   ├── LoanableArray.hpp
│   │   │   │       │   │   │   ├── LoanableCollection.hpp
│   │   │   │       │   │   │   ├── LoanableSequence.hpp
│   │   │   │       │   │   │   ├── LoanableTypedCollection.hpp
│   │   │   │       │   │   │   ├── StackAllocatedSequence.hpp
│   │   │   │       │   │   │   ├── UserAllocatedSequence.hpp
│   │   │   │       │   │   │   ├── condition/
│   │   │   │       │   │   │   │   ├── Condition.hpp
│   │   │   │       │   │   │   │   ├── GuardCondition.hpp
│   │   │   │       │   │   │   │   ├── StatusCondition.hpp
│   │   │   │       │   │   │   │   └── WaitSet.hpp
│   │   │   │       │   │   │   ├── policy/
│   │   │   │       │   │   │   │   ├── ParameterTypes.hpp
│   │   │   │       │   │   │   │   ├── QosPolicies.hpp
│   │   │   │       │   │   │   │   ├── ReaderDataLifecycleQosPolicy.hpp
│   │   │   │       │   │   │   │   └── WriterDataLifecycleQosPolicy.hpp
│   │   │   │       │   │   │   └── status/
│   │   │   │       │   │   │       ├── BaseStatus.hpp
│   │   │   │       │   │   │       ├── DeadlineMissedStatus.hpp
│   │   │   │       │   │   │       ├── IncompatibleQosStatus.hpp
│   │   │   │       │   │   │       ├── LivelinessChangedStatus.hpp
│   │   │   │       │   │   │       ├── MatchedStatus.hpp
│   │   │   │       │   │   │       ├── PublicationMatchedStatus.hpp
│   │   │   │       │   │   │       ├── SampleRejectedStatus.hpp
│   │   │   │       │   │   │       ├── StatusMask.hpp
│   │   │   │       │   │   │       └── SubscriptionMatchedStatus.hpp
│   │   │   │       │   │   ├── domain/
│   │   │   │       │   │   │   ├── DomainParticipant.hpp
│   │   │   │       │   │   │   ├── DomainParticipantFactory.hpp
│   │   │   │       │   │   │   ├── DomainParticipantListener.hpp
│   │   │   │       │   │   │   └── qos/
│   │   │   │       │   │   │       ├── DomainParticipantFactoryQos.hpp
│   │   │   │       │   │   │       └── DomainParticipantQos.hpp
│   │   │   │       │   │   ├── log/
│   │   │   │       │   │   │   ├── Colors.hpp
│   │   │   │       │   │   │   ├── FileConsumer.hpp
│   │   │   │       │   │   │   ├── Log.hpp
│   │   │   │       │   │   │   ├── OStreamConsumer.hpp
│   │   │   │       │   │   │   ├── StdoutConsumer.hpp
│   │   │   │       │   │   │   └── StdoutErrConsumer.hpp
│   │   │   │       │   │   ├── publisher/
│   │   │   │       │   │   │   ├── DataWriter.hpp
│   │   │   │       │   │   │   ├── DataWriterListener.hpp
│   │   │   │       │   │   │   ├── Publisher.hpp
│   │   │   │       │   │   │   ├── PublisherListener.hpp
│   │   │   │       │   │   │   └── qos/
│   │   │   │       │   │   │       ├── DataWriterQos.hpp
│   │   │   │       │   │   │       ├── PublisherQos.hpp
│   │   │   │       │   │   │       └── WriterQos.hpp
│   │   │   │       │   │   ├── subscriber/
│   │   │   │       │   │   │   ├── DataReader.hpp
│   │   │   │       │   │   │   ├── DataReaderListener.hpp
│   │   │   │       │   │   │   ├── InstanceState.hpp
│   │   │   │       │   │   │   ├── ReadCondition.hpp
│   │   │   │       │   │   │   ├── SampleInfo.hpp
│   │   │   │       │   │   │   ├── SampleState.hpp
│   │   │   │       │   │   │   ├── Subscriber.hpp
│   │   │   │       │   │   │   ├── SubscriberListener.hpp
│   │   │   │       │   │   │   ├── ViewState.hpp
│   │   │   │       │   │   │   └── qos/
│   │   │   │       │   │   │       ├── DataReaderQos.hpp
│   │   │   │       │   │   │       ├── ReaderQos.hpp
│   │   │   │       │   │   │       └── SubscriberQos.hpp
│   │   │   │       │   │   └── topic/
│   │   │   │       │   │       ├── ContentFilteredTopic.hpp
│   │   │   │       │   │       ├── IContentFilter.hpp
│   │   │   │       │   │       ├── IContentFilterFactory.hpp
│   │   │   │       │   │       ├── Topic.hpp
│   │   │   │       │   │       ├── TopicDataType.hpp
│   │   │   │       │   │       ├── TopicDescription.hpp
│   │   │   │       │   │       ├── TopicListener.hpp
│   │   │   │       │   │       ├── TypeSupport.hpp
│   │   │   │       │   │       └── qos/
│   │   │   │       │   │           └── TopicQos.hpp
│   │   │   │       │   ├── domain/
│   │   │   │       │   │   └── DomainParticipantImpl.hpp
│   │   │   │       │   ├── log/
│   │   │   │       │   │   └── LogResources.hpp
│   │   │   │       │   ├── publisher/
│   │   │   │       │   │   ├── DataWriterHistory.hpp
│   │   │   │       │   │   ├── DataWriterImpl.hpp
│   │   │   │       │   │   ├── PublisherImpl.hpp
│   │   │   │       │   │   ├── filtering/
│   │   │   │       │   │   │   ├── DataWriterFilteredChange.hpp
│   │   │   │       │   │   │   ├── DataWriterFilteredChangePool.hpp
│   │   │   │       │   │   │   ├── ReaderFilterCollection.hpp
│   │   │   │       │   │   │   └── ReaderFilterInformation.hpp
│   │   │   │       │   │   └── history/
│   │   │   │       │   │       └── DataWriterInstance.hpp
│   │   │   │       │   ├── rtps/
│   │   │   │       │   │   ├── Endpoint.h
│   │   │   │       │   │   ├── RTPSDomain.h
│   │   │   │       │   │   ├── attributes/
│   │   │   │       │   │   │   ├── BuiltinTransports.hpp
│   │   │   │       │   │   │   ├── EndpointAttributes.h
│   │   │   │       │   │   │   ├── ExternalLocators.hpp
│   │   │   │       │   │   │   ├── HistoryAttributes.h
│   │   │   │       │   │   │   ├── PropertyPolicy.h
│   │   │   │       │   │   │   ├── RTPSParticipantAllocationAttributes.hpp
│   │   │   │       │   │   │   ├── RTPSParticipantAttributes.h
│   │   │   │       │   │   │   ├── ReaderAttributes.h
│   │   │   │       │   │   │   ├── ServerAttributes.h
│   │   │   │       │   │   │   ├── ThreadSettings.hpp
│   │   │   │       │   │   │   └── WriterAttributes.h
│   │   │   │       │   │   ├── builtin/
│   │   │   │       │   │   │   ├── BuiltinProtocols.h
│   │   │   │       │   │   │   ├── data/
│   │   │   │       │   │   │   │   ├── BuiltinEndpoints.hpp
│   │   │   │       │   │   │   │   ├── ContentFilterProperty.hpp
│   │   │   │       │   │   │   │   ├── NetworkConfiguration.hpp
│   │   │   │       │   │   │   │   ├── ParticipantProxyData.h
│   │   │   │       │   │   │   │   ├── ReaderProxyData.h
│   │   │   │       │   │   │   │   └── WriterProxyData.h
│   │   │   │       │   │   │   ├── discovery/
│   │   │   │       │   │   │   │   ├── endpoint/
│   │   │   │       │   │   │   │   │   ├── EDP.h
│   │   │   │       │   │   │   │   │   ├── EDPSimple.h
│   │   │   │       │   │   │   │   │   └── EDPStatic.h
│   │   │   │       │   │   │   │   └── participant/
│   │   │   │       │   │   │   │       ├── PDP.h
│   │   │   │       │   │   │   │       ├── PDPListener.h
│   │   │   │       │   │   │   │       └── PDPSimple.h
│   │   │   │       │   │   │   └── liveliness/
│   │   │   │       │   │   │       ├── WLP.h
│   │   │   │       │   │   │       └── WLPListener.h
│   │   │   │       │   │   ├── common/
│   │   │   │       │   │   │   ├── BinaryProperty.h
│   │   │   │       │   │   │   ├── CDRMessage_t.h
│   │   │   │       │   │   │   ├── CacheChange.h
│   │   │   │       │   │   │   ├── CdrSerialization.hpp
│   │   │   │       │   │   │   ├── ChangeKind_t.hpp
│   │   │   │       │   │   │   ├── EntityId_t.hpp
│   │   │   │       │   │   │   ├── FragmentNumber.h
│   │   │   │       │   │   │   ├── Guid.h
│   │   │   │       │   │   │   ├── GuidPrefix_t.hpp
│   │   │   │       │   │   │   ├── InstanceHandle.h
│   │   │   │       │   │   │   ├── Locator.h
│   │   │   │       │   │   │   ├── LocatorList.hpp
│   │   │   │       │   │   │   ├── LocatorListComparisons.hpp
│   │   │   │       │   │   │   ├── LocatorSelector.hpp
│   │   │   │       │   │   │   ├── LocatorSelectorEntry.hpp
│   │   │   │       │   │   │   ├── LocatorWithMask.hpp
│   │   │   │       │   │   │   ├── LocatorsIterator.hpp
│   │   │   │       │   │   │   ├── MatchingInfo.h
│   │   │   │       │   │   │   ├── PortParameters.h
│   │   │   │       │   │   │   ├── Property.h
│   │   │   │       │   │   │   ├── RemoteLocators.hpp
│   │   │   │       │   │   │   ├── SampleIdentity.h
│   │   │   │       │   │   │   ├── SequenceNumber.h
│   │   │   │       │   │   │   ├── SerializedPayload.h
│   │   │   │       │   │   │   ├── Time_t.h
│   │   │   │       │   │   │   ├── Token.h
│   │   │   │       │   │   │   ├── Types.h
│   │   │   │       │   │   │   ├── VendorId_t.hpp
│   │   │   │       │   │   │   ├── WriteParams.h
│   │   │   │       │   │   │   └── all_common.h
│   │   │   │       │   │   ├── exceptions/
│   │   │   │       │   │   │   └── Exception.h
│   │   │   │       │   │   ├── flowcontrol/
│   │   │   │       │   │   │   ├── FlowControllerConsts.hpp
│   │   │   │       │   │   │   ├── FlowControllerDescriptor.hpp
│   │   │   │       │   │   │   ├── FlowControllerSchedulerPolicy.hpp
│   │   │   │       │   │   │   └── ThroughputControllerDescriptor.h
│   │   │   │       │   │   ├── history/
│   │   │   │       │   │   │   ├── History.h
│   │   │   │       │   │   │   ├── IChangePool.h
│   │   │   │       │   │   │   ├── IPayloadPool.h
│   │   │   │       │   │   │   ├── ReaderHistory.h
│   │   │   │       │   │   │   └── WriterHistory.h
│   │   │   │       │   │   ├── interfaces/
│   │   │   │       │   │   │   └── IReaderDataFilter.hpp
│   │   │   │       │   │   ├── messages/
│   │   │   │       │   │   │   ├── CDRMessage.h
│   │   │   │       │   │   │   ├── CDRMessage.hpp
│   │   │   │       │   │   │   ├── MessageReceiver.h
│   │   │   │       │   │   │   ├── RTPSMessageCreator.h
│   │   │   │       │   │   │   ├── RTPSMessageGroup.h
│   │   │   │       │   │   │   ├── RTPSMessageSenderInterface.hpp
│   │   │   │       │   │   │   └── RTPS_messages.h
│   │   │   │       │   │   ├── network/
│   │   │   │       │   │   │   └── SenderResource.h
│   │   │   │       │   │   ├── participant/
│   │   │   │       │   │   │   ├── ParticipantDiscoveryInfo.h
│   │   │   │       │   │   │   ├── RTPSParticipant.h
│   │   │   │       │   │   │   └── RTPSParticipantListener.h
│   │   │   │       │   │   ├── reader/
│   │   │   │       │   │   │   ├── RTPSReader.h
│   │   │   │       │   │   │   ├── ReaderDiscoveryInfo.h
│   │   │   │       │   │   │   ├── ReaderListener.h
│   │   │   │       │   │   │   ├── StatefulPersistentReader.h
│   │   │   │       │   │   │   ├── StatefulReader.h
│   │   │   │       │   │   │   ├── StatelessPersistentReader.h
│   │   │   │       │   │   │   └── StatelessReader.h
│   │   │   │       │   │   ├── resources/
│   │   │   │       │   │   │   ├── ResourceEvent.h
│   │   │   │       │   │   │   ├── ResourceManagement.h
│   │   │   │       │   │   │   └── TimedEvent.h
│   │   │   │       │   │   ├── rtps_all.h
│   │   │   │       │   │   ├── rtps_fwd.h
│   │   │   │       │   │   ├── security/
│   │   │   │       │   │   │   ├── accesscontrol/
│   │   │   │       │   │   │   │   ├── AccessControl.h
│   │   │   │       │   │   │   │   ├── EndpointSecurityAttributes.h
│   │   │   │       │   │   │   │   ├── ParticipantSecurityAttributes.h
│   │   │   │       │   │   │   │   └── SecurityMaskUtilities.h
│   │   │   │       │   │   │   ├── authentication/
│   │   │   │       │   │   │   │   ├── Authentication.h
│   │   │   │       │   │   │   │   └── Handshake.h
│   │   │   │       │   │   │   ├── common/
│   │   │   │       │   │   │   │   ├── Handle.h
│   │   │   │       │   │   │   │   ├── ParticipantGenericMessage.h
│   │   │   │       │   │   │   │   └── SharedSecretHandle.h
│   │   │   │       │   │   │   ├── cryptography/
│   │   │   │       │   │   │   │   ├── CryptoKeyExchange.h
│   │   │   │       │   │   │   │   ├── CryptoKeyFactory.h
│   │   │   │       │   │   │   │   ├── CryptoTransform.h
│   │   │   │       │   │   │   │   ├── CryptoTypes.h
│   │   │   │       │   │   │   │   └── Cryptography.h
│   │   │   │       │   │   │   ├── exceptions/
│   │   │   │       │   │   │   │   └── SecurityException.h
│   │   │   │       │   │   │   └── logging/
│   │   │   │       │   │   │       ├── BuiltinLoggingType.h
│   │   │   │       │   │   │       ├── LogOptions.h
│   │   │   │       │   │   │       ├── Logging.h
│   │   │   │       │   │   │       ├── LoggingLevel.h
│   │   │   │       │   │   │       └── NameValuePair.h
│   │   │   │       │   │   ├── transport/
│   │   │   │       │   │   │   ├── ChainingTransport.h
│   │   │   │       │   │   │   ├── ChainingTransportDescriptor.h
│   │   │   │       │   │   │   ├── PortBasedTransportDescriptor.hpp
│   │   │   │       │   │   │   ├── SenderResource.h
│   │   │   │       │   │   │   ├── SocketTransportDescriptor.h
│   │   │   │       │   │   │   ├── TCPTransportDescriptor.h
│   │   │   │       │   │   │   ├── TCPv4TransportDescriptor.h
│   │   │   │       │   │   │   ├── TCPv6TransportDescriptor.h
│   │   │   │       │   │   │   ├── TransportDescriptorInterface.h
│   │   │   │       │   │   │   ├── TransportInterface.h
│   │   │   │       │   │   │   ├── TransportReceiverInterface.h
│   │   │   │       │   │   │   ├── UDPTransportDescriptor.h
│   │   │   │       │   │   │   ├── UDPv4TransportDescriptor.h
│   │   │   │       │   │   │   ├── UDPv6TransportDescriptor.h
│   │   │   │       │   │   │   ├── shared_mem/
│   │   │   │       │   │   │   │   └── SharedMemTransportDescriptor.h
│   │   │   │       │   │   │   └── test_UDPv4TransportDescriptor.h
│   │   │   │       │   │   └── writer/
│   │   │   │       │   │       ├── ChangeForReader.h
│   │   │   │       │   │       ├── DeliveryRetCode.hpp
│   │   │   │       │   │       ├── IReaderDataFilter.hpp
│   │   │   │       │   │       ├── LivelinessData.h
│   │   │   │       │   │       ├── LivelinessManager.h
│   │   │   │       │   │       ├── LocatorSelectorSender.hpp
│   │   │   │       │   │       ├── PersistentWriter.h
│   │   │   │       │   │       ├── RTPSWriter.h
│   │   │   │       │   │       ├── ReaderLocator.h
│   │   │   │       │   │       ├── ReaderProxy.h
│   │   │   │       │   │       ├── StatefulPersistentWriter.h
│   │   │   │       │   │       ├── StatefulWriter.h
│   │   │   │       │   │       ├── StatelessPersistentWriter.h
│   │   │   │       │   │       ├── StatelessWriter.h
│   │   │   │       │   │       ├── WriterDiscoveryInfo.h
│   │   │   │       │   │       └── WriterListener.h
│   │   │   │       │   ├── statistics/
│   │   │   │       │   │   ├── IListeners.hpp
│   │   │   │       │   │   ├── dds/
│   │   │   │       │   │   │   ├── domain/
│   │   │   │       │   │   │   │   └── DomainParticipant.hpp
│   │   │   │       │   │   │   ├── publisher/
│   │   │   │       │   │   │   │   └── qos/
│   │   │   │       │   │   │   │       └── DataWriterQos.hpp
│   │   │   │       │   │   │   └── subscriber/
│   │   │   │       │   │   │       └── qos/
│   │   │   │       │   │   │           └── DataReaderQos.hpp
│   │   │   │       │   │   ├── monitorservice_types.idl
│   │   │   │       │   │   ├── rtps/
│   │   │   │       │   │   │   ├── StatisticsCommon.hpp
│   │   │   │       │   │   │   └── monitor_service/
│   │   │   │       │   │   │       ├── Interfaces.hpp
│   │   │   │       │   │   │       └── interfaces/
│   │   │   │       │   │   │           ├── IConnectionsObserver.hpp
│   │   │   │       │   │   │           ├── IConnectionsQueryable.hpp
│   │   │   │       │   │   │           ├── IProxyObserver.hpp
│   │   │   │       │   │   │           ├── IProxyQueryable.hpp
│   │   │   │       │   │   │           ├── IStatusObserver.hpp
│   │   │   │       │   │   │           └── IStatusQueryable.hpp
│   │   │   │       │   │   ├── topic_names.hpp
│   │   │   │       │   │   └── types.idl
│   │   │   │       │   ├── subscriber/
│   │   │   │       │   │   ├── DataReaderImpl/
│   │   │   │       │   │   │   ├── DataReaderLoanManager.hpp
│   │   │   │       │   │   │   ├── ReadTakeCommand.hpp
│   │   │   │       │   │   │   ├── SampleInfoPool.hpp
│   │   │   │       │   │   │   ├── SampleLoanManager.hpp
│   │   │   │       │   │   │   └── StateFilter.hpp
│   │   │   │       │   │   ├── DataReaderImpl.hpp
│   │   │   │       │   │   ├── ReadConditionImpl.hpp
│   │   │   │       │   │   ├── SubscriberImpl.hpp
│   │   │   │       │   │   └── history/
│   │   │   │       │   │       ├── DataReaderCacheChange.hpp
│   │   │   │       │   │       ├── DataReaderHistory.hpp
│   │   │   │       │   │       ├── DataReaderHistoryCounters.hpp
│   │   │   │       │   │       └── DataReaderInstance.hpp
│   │   │   │       │   ├── topic/
│   │   │   │       │   │   ├── ContentFilterInfo.hpp
│   │   │   │       │   │   ├── ContentFilterUtils.hpp
│   │   │   │       │   │   ├── ContentFilteredTopicImpl.hpp
│   │   │   │       │   │   ├── DDSSQLFilter/
│   │   │   │       │   │   │   ├── DDSFilterCompoundCondition.hpp
│   │   │   │       │   │   │   ├── DDSFilterCondition.hpp
│   │   │   │       │   │   │   ├── DDSFilterConditionState.hpp
│   │   │   │       │   │   │   ├── DDSFilterEmptyExpression.hpp
│   │   │   │       │   │   │   ├── DDSFilterExpression.hpp
│   │   │   │       │   │   │   ├── DDSFilterExpressionParser.hpp
│   │   │   │       │   │   │   ├── DDSFilterExpressionParserImpl/
│   │   │   │       │   │   │   │   ├── identifiers.hpp
│   │   │   │       │   │   │   │   ├── literal_values.hpp
│   │   │   │       │   │   │   │   ├── parameters.hpp
│   │   │   │       │   │   │   │   └── rearrange.hpp
│   │   │   │       │   │   │   ├── DDSFilterFactory.hpp
│   │   │   │       │   │   │   ├── DDSFilterField.hpp
│   │   │   │       │   │   │   ├── DDSFilterGrammar.hpp
│   │   │   │       │   │   │   ├── DDSFilterParameter.hpp
│   │   │   │       │   │   │   ├── DDSFilterParseNode.hpp
│   │   │   │       │   │   │   ├── DDSFilterPredicate.hpp
│   │   │   │       │   │   │   └── DDSFilterValue.hpp
│   │   │   │       │   │   ├── TopicDescriptionImpl.hpp
│   │   │   │       │   │   ├── TopicImpl.hpp
│   │   │   │       │   │   ├── TopicProxy.hpp
│   │   │   │       │   │   └── TopicProxyFactory.hpp
│   │   │   │       │   └── utils/
│   │   │   │       │       └── QosConverters.hpp
│   │   │   │       ├── fastrtps/
│   │   │   │       │   ├── Domain.h
│   │   │   │       │   ├── TopicDataType.h
│   │   │   │       │   ├── attributes/
│   │   │   │       │   │   ├── LibrarySettingsAttributes.h
│   │   │   │       │   │   ├── ParticipantAttributes.h
│   │   │   │       │   │   ├── PublisherAttributes.h
│   │   │   │       │   │   ├── ReplierAttributes.hpp
│   │   │   │       │   │   ├── RequesterAttributes.hpp
│   │   │   │       │   │   ├── SubscriberAttributes.h
│   │   │   │       │   │   ├── TopicAttributes.h
│   │   │   │       │   │   └── all_attributes.h
│   │   │   │       │   ├── common/
│   │   │   │       │   │   └── KeyedChanges.h
│   │   │   │       │   ├── config/
│   │   │   │       │   │   └── doxygen_modules.h
│   │   │   │       │   ├── config.h
│   │   │   │       │   ├── eProsima_auto_link.h
│   │   │   │       │   ├── fastrtps_all.h
│   │   │   │       │   ├── fastrtps_dll.h
│   │   │   │       │   ├── fastrtps_fwd.h
│   │   │   │       │   ├── log/
│   │   │   │       │   │   ├── Colors.h
│   │   │   │       │   │   ├── FileConsumer.h
│   │   │   │       │   │   ├── Log.h
│   │   │   │       │   │   └── StdoutConsumer.h
│   │   │   │       │   ├── participant/
│   │   │   │       │   │   ├── Participant.h
│   │   │   │       │   │   └── ParticipantListener.h
│   │   │   │       │   ├── publisher/
│   │   │   │       │   │   ├── Publisher.h
│   │   │   │       │   │   ├── PublisherHistory.h
│   │   │   │       │   │   └── PublisherListener.h
│   │   │   │       │   ├── qos/
│   │   │   │       │   │   ├── DeadlineMissedStatus.h
│   │   │   │       │   │   ├── IncompatibleQosStatus.hpp
│   │   │   │       │   │   ├── LivelinessChangedStatus.h
│   │   │   │       │   │   ├── LivelinessLostStatus.h
│   │   │   │       │   │   ├── ParameterTypes.h
│   │   │   │       │   │   ├── QosPolicies.h
│   │   │   │       │   │   ├── ReaderQos.h
│   │   │   │       │   │   ├── SampleRejectedStatus.hpp
│   │   │   │       │   │   └── WriterQos.h
│   │   │   │       │   ├── rtps/
│   │   │   │       │   │   ├── Endpoint.h
│   │   │   │       │   │   ├── RTPSDomain.h
│   │   │   │       │   │   ├── attributes/
│   │   │   │       │   │   │   ├── EndpointAttributes.h
│   │   │   │       │   │   │   ├── HistoryAttributes.h
│   │   │   │       │   │   │   ├── PropertyPolicy.h
│   │   │   │       │   │   │   ├── RTPSParticipantAllocationAttributes.hpp
│   │   │   │       │   │   │   ├── RTPSParticipantAttributes.h
│   │   │   │       │   │   │   ├── ReaderAttributes.h
│   │   │   │       │   │   │   ├── ServerAttributes.h
│   │   │   │       │   │   │   └── WriterAttributes.h
│   │   │   │       │   │   ├── builtin/
│   │   │   │       │   │   │   ├── BuiltinProtocols.h
│   │   │   │       │   │   │   ├── data/
│   │   │   │       │   │   │   │   ├── ParticipantProxyData.h
│   │   │   │       │   │   │   │   ├── ReaderProxyData.h
│   │   │   │       │   │   │   │   └── WriterProxyData.h
│   │   │   │       │   │   │   ├── discovery/
│   │   │   │       │   │   │   │   ├── endpoint/
│   │   │   │       │   │   │   │   │   ├── EDP.h
│   │   │   │       │   │   │   │   │   ├── EDPSimple.h
│   │   │   │       │   │   │   │   │   └── EDPStatic.h
│   │   │   │       │   │   │   │   └── participant/
│   │   │   │       │   │   │   │       ├── PDP.h
│   │   │   │       │   │   │   │       ├── PDPListener.h
│   │   │   │       │   │   │   │       └── PDPSimple.h
│   │   │   │       │   │   │   └── liveliness/
│   │   │   │       │   │   │       ├── WLP.h
│   │   │   │       │   │   │       └── WLPListener.h
│   │   │   │       │   │   ├── common/
│   │   │   │       │   │   │   ├── BinaryProperty.h
│   │   │   │       │   │   │   ├── CDRMessage_t.h
│   │   │   │       │   │   │   ├── CacheChange.h
│   │   │   │       │   │   │   ├── FragmentNumber.h
│   │   │   │       │   │   │   ├── Guid.h
│   │   │   │       │   │   │   ├── InstanceHandle.h
│   │   │   │       │   │   │   ├── Locator.h
│   │   │   │       │   │   │   ├── LocatorListComparisons.hpp
│   │   │   │       │   │   │   ├── LocatorSelector.hpp
│   │   │   │       │   │   │   ├── LocatorSelectorEntry.hpp
│   │   │   │       │   │   │   ├── MatchingInfo.h
│   │   │   │       │   │   │   ├── PortParameters.h
│   │   │   │       │   │   │   ├── Property.h
│   │   │   │       │   │   │   ├── RemoteLocators.hpp
│   │   │   │       │   │   │   ├── SampleIdentity.h
│   │   │   │       │   │   │   ├── SequenceNumber.h
│   │   │   │       │   │   │   ├── SerializedPayload.h
│   │   │   │       │   │   │   ├── Time_t.h
│   │   │   │       │   │   │   ├── Token.h
│   │   │   │       │   │   │   ├── Types.h
│   │   │   │       │   │   │   ├── WriteParams.h
│   │   │   │       │   │   │   └── all_common.h
│   │   │   │       │   │   ├── exceptions/
│   │   │   │       │   │   │   └── Exception.h
│   │   │   │       │   │   ├── flowcontrol/
│   │   │   │       │   │   │   └── ThroughputControllerDescriptor.h
│   │   │   │       │   │   ├── history/
│   │   │   │       │   │   │   ├── History.h
│   │   │   │       │   │   │   ├── ReaderHistory.h
│   │   │   │       │   │   │   └── WriterHistory.h
│   │   │   │       │   │   ├── messages/
│   │   │   │       │   │   │   ├── CDRMessage.h
│   │   │   │       │   │   │   ├── MessageReceiver.h
│   │   │   │       │   │   │   ├── RTPSMessageCreator.h
│   │   │   │       │   │   │   ├── RTPSMessageGroup.h
│   │   │   │       │   │   │   ├── RTPSMessageSenderInterface.hpp
│   │   │   │       │   │   │   └── RTPS_messages.h
│   │   │   │       │   │   ├── network/
│   │   │   │       │   │   │   └── SenderResource.h
│   │   │   │       │   │   ├── participant/
│   │   │   │       │   │   │   ├── ParticipantDiscoveryInfo.h
│   │   │   │       │   │   │   ├── RTPSParticipant.h
│   │   │   │       │   │   │   └── RTPSParticipantListener.h
│   │   │   │       │   │   ├── reader/
│   │   │   │       │   │   │   ├── RTPSReader.h
│   │   │   │       │   │   │   ├── ReaderDiscoveryInfo.h
│   │   │   │       │   │   │   ├── ReaderListener.h
│   │   │   │       │   │   │   ├── StatefulPersistentReader.h
│   │   │   │       │   │   │   ├── StatefulReader.h
│   │   │   │       │   │   │   ├── StatelessPersistentReader.h
│   │   │   │       │   │   │   └── StatelessReader.h
│   │   │   │       │   │   ├── resources/
│   │   │   │       │   │   │   ├── ResourceEvent.h
│   │   │   │       │   │   │   ├── ResourceManagement.h
│   │   │   │       │   │   │   └── TimedEvent.h
│   │   │   │       │   │   ├── rtps_all.h
│   │   │   │       │   │   ├── rtps_fwd.h
│   │   │   │       │   │   ├── security/
│   │   │   │       │   │   │   ├── accesscontrol/
│   │   │   │       │   │   │   │   ├── AccessControl.h
│   │   │   │       │   │   │   │   ├── EndpointSecurityAttributes.h
│   │   │   │       │   │   │   │   ├── ParticipantSecurityAttributes.h
│   │   │   │       │   │   │   │   └── SecurityMaskUtilities.h
│   │   │   │       │   │   │   ├── authentication/
│   │   │   │       │   │   │   │   ├── Authentication.h
│   │   │   │       │   │   │   │   └── Handshake.h
│   │   │   │       │   │   │   ├── common/
│   │   │   │       │   │   │   │   ├── Handle.h
│   │   │   │       │   │   │   │   ├── ParticipantGenericMessage.h
│   │   │   │       │   │   │   │   └── SharedSecretHandle.h
│   │   │   │       │   │   │   ├── cryptography/
│   │   │   │       │   │   │   │   ├── CryptoKeyExchange.h
│   │   │   │       │   │   │   │   ├── CryptoKeyFactory.h
│   │   │   │       │   │   │   │   ├── CryptoTransform.h
│   │   │   │       │   │   │   │   ├── CryptoTypes.h
│   │   │   │       │   │   │   │   └── Cryptography.h
│   │   │   │       │   │   │   └── exceptions/
│   │   │   │       │   │   │       └── SecurityException.h
│   │   │   │       │   │   └── writer/
│   │   │   │       │   │       ├── LivelinessData.h
│   │   │   │       │   │       ├── LivelinessManager.h
│   │   │   │       │   │       ├── PersistentWriter.h
│   │   │   │       │   │       ├── RTPSWriter.h
│   │   │   │       │   │       ├── ReaderLocator.h
│   │   │   │       │   │       ├── ReaderProxy.h
│   │   │   │       │   │       ├── StatefulPersistentWriter.h
│   │   │   │       │   │       ├── StatefulWriter.h
│   │   │   │       │   │       ├── StatelessPersistentWriter.h
│   │   │   │       │   │       ├── StatelessWriter.h
│   │   │   │       │   │       ├── WriterDiscoveryInfo.h
│   │   │   │       │   │       └── WriterListener.h
│   │   │   │       │   ├── subscriber/
│   │   │   │       │   │   ├── SampleInfo.h
│   │   │   │       │   │   ├── Subscriber.h
│   │   │   │       │   │   ├── SubscriberHistory.h
│   │   │   │       │   │   └── SubscriberListener.h
│   │   │   │       │   ├── transport/
│   │   │   │       │   │   ├── SocketTransportDescriptor.h
│   │   │   │       │   │   ├── TCPTransportDescriptor.h
│   │   │   │       │   │   ├── TCPv4TransportDescriptor.h
│   │   │   │       │   │   ├── TCPv6TransportDescriptor.h
│   │   │   │       │   │   ├── TransportDescriptorInterface.h
│   │   │   │       │   │   ├── TransportInterface.h
│   │   │   │       │   │   ├── TransportReceiverInterface.h
│   │   │   │       │   │   ├── UDPTransportDescriptor.h
│   │   │   │       │   │   ├── UDPv4TransportDescriptor.h
│   │   │   │       │   │   ├── UDPv6TransportDescriptor.h
│   │   │   │       │   │   └── test_UDPv4TransportDescriptor.h
│   │   │   │       │   ├── types/
│   │   │   │       │   │   ├── AnnotationDescriptor.h
│   │   │   │       │   │   ├── AnnotationParameterValue.h
│   │   │   │       │   │   ├── BuiltinAnnotationsTypeObject.h
│   │   │   │       │   │   ├── DynamicData.h
│   │   │   │       │   │   ├── DynamicDataFactory.h
│   │   │   │       │   │   ├── DynamicDataHelper.hpp
│   │   │   │       │   │   ├── DynamicDataPtr.h
│   │   │   │       │   │   ├── DynamicPubSubType.h
│   │   │   │       │   │   ├── DynamicType.h
│   │   │   │       │   │   ├── DynamicTypeBuilder.h
│   │   │   │       │   │   ├── DynamicTypeBuilderFactory.h
│   │   │   │       │   │   ├── DynamicTypeBuilderPtr.h
│   │   │   │       │   │   ├── DynamicTypeMember.h
│   │   │   │       │   │   ├── DynamicTypePtr.h
│   │   │   │       │   │   ├── MemberDescriptor.h
│   │   │   │       │   │   ├── TypeDescriptor.h
│   │   │   │       │   │   ├── TypeIdentifier.h
│   │   │   │       │   │   ├── TypeIdentifierTypes.h
│   │   │   │       │   │   ├── TypeNamesGenerator.h
│   │   │   │       │   │   ├── TypeObject.h
│   │   │   │       │   │   ├── TypeObjectFactory.h
│   │   │   │       │   │   ├── TypeObjectHashId.h
│   │   │   │       │   │   ├── TypesBase.h
│   │   │   │       │   │   ├── dds-builtin_types.idl
│   │   │   │       │   │   ├── dds-language_binding.idl
│   │   │   │       │   │   ├── dds-xtypes_discovery.idl
│   │   │   │       │   │   └── dds-xtypes_typeobject.idl
│   │   │   │       │   ├── utils/
│   │   │   │       │   │   ├── DBQueue.h
│   │   │   │       │   │   ├── IPFinder.h
│   │   │   │       │   │   ├── IPLocator.h
│   │   │   │       │   │   ├── ProxyPool.hpp
│   │   │   │       │   │   ├── Semaphore.h
│   │   │   │       │   │   ├── StringMatching.h
│   │   │   │       │   │   ├── System.h
│   │   │   │       │   │   ├── TimeConversion.h
│   │   │   │       │   │   ├── TimedConditionVariable.hpp
│   │   │   │       │   │   ├── TimedMutex.hpp
│   │   │   │       │   │   ├── collections/
│   │   │   │       │   │   │   ├── ResourceLimitedContainerConfig.hpp
│   │   │   │       │   │   │   ├── ResourceLimitedVector.hpp
│   │   │   │       │   │   │   └── foonathan_memory_helpers.hpp
│   │   │   │       │   │   ├── fixed_size_bitmap.hpp
│   │   │   │       │   │   ├── fixed_size_string.hpp
│   │   │   │       │   │   ├── md5.h
│   │   │   │       │   │   ├── shared_mutex.hpp
│   │   │   │       │   │   └── string_convert.hpp
│   │   │   │       │   └── xmlparser/
│   │   │   │       │       ├── XMLEndpointParser.h
│   │   │   │       │       ├── XMLParser.h
│   │   │   │       │       ├── XMLParserCommon.h
│   │   │   │       │       ├── XMLProfileManager.h
│   │   │   │       │       └── XMLTree.h
│   │   │   │       ├── foonathan/
│   │   │   │       │   ├── list_node_size_impl.hpp
│   │   │   │       │   ├── map_node_size_impl.hpp
│   │   │   │       │   ├── memory/
│   │   │   │       │   │   ├── aligned_allocator.hpp
│   │   │   │       │   │   ├── allocator_storage.hpp
│   │   │   │       │   │   ├── allocator_traits.hpp
│   │   │   │       │   │   ├── config.hpp
│   │   │   │       │   │   ├── config_impl.hpp
│   │   │   │       │   │   ├── container.hpp
│   │   │   │       │   │   ├── debugging.hpp
│   │   │   │       │   │   ├── default_allocator.hpp
│   │   │   │       │   │   ├── deleter.hpp
│   │   │   │       │   │   ├── detail/
│   │   │   │       │   │   │   ├── align.hpp
│   │   │   │       │   │   │   ├── assert.hpp
│   │   │   │       │   │   │   ├── container_node_sizes.hpp
│   │   │   │       │   │   │   ├── container_node_sizes_impl.hpp
│   │   │   │       │   │   │   ├── debug_helpers.hpp
│   │   │   │       │   │   │   ├── ebo_storage.hpp
│   │   │   │       │   │   │   ├── free_list.hpp
│   │   │   │       │   │   │   ├── free_list_array.hpp
│   │   │   │       │   │   │   ├── ilog2.hpp
│   │   │   │       │   │   │   ├── lowlevel_allocator.hpp
│   │   │   │       │   │   │   ├── memory_stack.hpp
│   │   │   │       │   │   │   ├── small_free_list.hpp
│   │   │   │       │   │   │   └── utility.hpp
│   │   │   │       │   │   ├── error.hpp
│   │   │   │       │   │   ├── fallback_allocator.hpp
│   │   │   │       │   │   ├── heap_allocator.hpp
│   │   │   │       │   │   ├── iteration_allocator.hpp
│   │   │   │       │   │   ├── joint_allocator.hpp
│   │   │   │       │   │   ├── malloc_allocator.hpp
│   │   │   │       │   │   ├── memory_arena.hpp
│   │   │   │       │   │   ├── memory_pool.hpp
│   │   │   │       │   │   ├── memory_pool_collection.hpp
│   │   │   │       │   │   ├── memory_pool_type.hpp
│   │   │   │       │   │   ├── memory_resource_adapter.hpp
│   │   │   │       │   │   ├── memory_stack.hpp
│   │   │   │       │   │   ├── namespace_alias.hpp
│   │   │   │       │   │   ├── new_allocator.hpp
│   │   │   │       │   │   ├── segregator.hpp
│   │   │   │       │   │   ├── smart_ptr.hpp
│   │   │   │       │   │   ├── static_allocator.hpp
│   │   │   │       │   │   ├── std_allocator.hpp
│   │   │   │       │   │   ├── temporary_allocator.hpp
│   │   │   │       │   │   ├── threading.hpp
│   │   │   │       │   │   ├── tracking.hpp
│   │   │   │       │   │   └── virtual_memory.hpp
│   │   │   │       │   ├── set_node_size_impl.hpp
│   │   │   │       │   └── unordered_map_node_size_impl.hpp
│   │   │   │       └── tinyxml2.h
│   │   │   ├── install.sh
│   │   │   └── lib/
│   │   │       ├── aarch64/
│   │   │       │   └── libbooster_robotics_sdk.a
│   │   │       └── x86_64/
│   │   │           └── libbooster_robotics_sdk.a
│   │   └── brainco_revo2/
│   │       ├── .gitignore
│   │       ├── README.md
│   │       ├── apt_requirements.txt
│   │       ├── requirements.txt
│   │       └── source-revisions.txt
│   ├── src/
│   │   └── core/
│   │       ├── action_sequence.cpp
│   │       ├── action_sequence_executor.cpp
│   │       ├── action_sequence_formatter.cpp
│   │       ├── action_sequence_store.cpp
│   │       ├── action_validation.cpp
│   │       ├── action_validation_formatter.cpp
│   │       ├── action_validation_service.cpp
│   │       ├── action_validation_store.cpp
│   │       ├── action_validator.cpp
│   │       ├── application.cpp
│   │       ├── application_state_formatter.cpp
│   │       ├── application_state_machine.cpp
│   │       ├── arm_state.cpp
│   │       ├── arm_state_formatter.cpp
│   │       ├── arm_state_monitor.cpp
│   │       ├── arm_state_service.cpp
│   │       ├── arm_state_store.cpp
│   │       ├── arm_state_validator.cpp
│   │       ├── booster_discovery.cpp
│   │       ├── booster_sdk_robot.cpp
│   │       ├── booster_t2_wrapper.cpp
│   │       ├── booster_t2_wrapper_formatter.cpp
│   │       ├── builtin_action.cpp
│   │       ├── builtin_action_formatter.cpp
│   │       ├── builtin_action_gate.cpp
│   │       ├── builtin_action_service.cpp
│   │       ├── builtin_action_store.cpp
│   │       ├── config_loader.cpp
│   │       ├── dexterous_hand.cpp
│   │       ├── dexterous_hand_formatter.cpp
│   │       ├── dexterous_hand_gate.cpp
│   │       ├── dexterous_hand_service.cpp
│   │       ├── dexterous_hand_store.cpp
│   │       ├── dexterous_hand_validator.cpp
│   │       ├── diagnostics.cpp
│   │       ├── discovery.cpp
│   │       ├── discovery_formatter.cpp
│   │       ├── discovery_service.cpp
│   │       ├── end_effector_capability.cpp
│   │       ├── end_effector_formatter.cpp
│   │       ├── end_effector_guard.cpp
│   │       ├── end_effector_service.cpp
│   │       ├── extended_action_capability.cpp
│   │       ├── extended_action_formatter.cpp
│   │       ├── gamepad_axis.cpp
│   │       ├── gamepad_teleop.cpp
│   │       ├── gamepad_teleop_evaluator.cpp
│   │       ├── gamepad_teleop_formatter.cpp
│   │       ├── gamepad_teleop_mapper.cpp
│   │       ├── gripper_control.cpp
│   │       ├── gripper_formatter.cpp
│   │       ├── gripper_gate.cpp
│   │       ├── gripper_service.cpp
│   │       ├── gripper_store.cpp
│   │       ├── gripper_validator.cpp
│   │       ├── head_control.cpp
│   │       ├── head_control_formatter.cpp
│   │       ├── head_control_gate.cpp
│   │       ├── head_control_service.cpp
│   │       ├── head_control_store.cpp
│   │       ├── head_control_validator.cpp
│   │       ├── health_monitor.cpp
│   │       ├── identity_store.cpp
│   │       ├── imu_formatter.cpp
│   │       ├── imu_monitor.cpp
│   │       ├── imu_service.cpp
│   │       ├── imu_state.cpp
│   │       ├── imu_store.cpp
│   │       ├── imu_validator.cpp
│   │       ├── keyboard_teleop.cpp
│   │       ├── keyboard_teleop_evaluator.cpp
│   │       ├── keyboard_teleop_formatter.cpp
│   │       ├── keyboard_teleop_mapper.cpp
│   │       ├── lateral_motion.cpp
│   │       ├── lateral_motion_formatter.cpp
│   │       ├── lateral_motion_gate.cpp
│   │       ├── lateral_motion_service.cpp
│   │       ├── lateral_motion_store.cpp
│   │       ├── lateral_motion_validator.cpp
│   │       ├── linear_motion.cpp
│   │       ├── linear_motion_formatter.cpp
│   │       ├── linear_motion_gate.cpp
│   │       ├── linear_motion_service.cpp
│   │       ├── linear_motion_store.cpp
│   │       ├── linear_motion_validator.cpp
│   │       ├── linux_gamepad.cpp
│   │       ├── locomotion_supervisor.cpp
│   │       ├── locomotion_supervisor_formatter.cpp
│   │       ├── locomotion_watchdog.cpp
│   │       ├── low_level_state.cpp
│   │       ├── low_level_state_formatter.cpp
│   │       ├── low_level_state_monitor.cpp
│   │       ├── low_level_state_service.cpp
│   │       ├── low_level_state_store.cpp
│   │       ├── mock_action_sequence_backend.cpp
│   │       ├── mock_arm_state_source.cpp
│   │       ├── mock_builtin_action_controller.cpp
│   │       ├── mock_dexterous_hand_controller.cpp
│   │       ├── mock_discovery.cpp
│   │       ├── mock_gripper_controller.cpp
│   │       ├── mock_head_controller.cpp
│   │       ├── mock_imu_source.cpp
│   │       ├── mock_lateral_motion_controller.cpp
│   │       ├── mock_linear_motion_controller.cpp
│   │       ├── mock_low_level_state_source.cpp
│   │       ├── mock_mode_status_provider.cpp
│   │       ├── mock_odometry_source.cpp
│   │       ├── mock_omni_motion_controller.cpp
│   │       ├── mock_posture_controller.cpp
│   │       ├── mock_remote_controller_source.cpp
│   │       ├── mock_robot.cpp
│   │       ├── mock_state_source.cpp
│   │       ├── mock_trained_trajectory_backend.cpp
│   │       ├── mock_turning_motion_controller.cpp
│   │       ├── mode_status_formatter.cpp
│   │       ├── mode_status_service.cpp
│   │       ├── mode_status_store.cpp
│   │       ├── odometry_continuity.cpp
│   │       ├── odometry_formatter.cpp
│   │       ├── odometry_monitor.cpp
│   │       ├── odometry_service.cpp
│   │       ├── odometry_state.cpp
│   │       ├── odometry_store.cpp
│   │       ├── odometry_validator.cpp
│   │       ├── omni_motion.cpp
│   │       ├── omni_motion_formatter.cpp
│   │       ├── omni_motion_gate.cpp
│   │       ├── omni_motion_service.cpp
│   │       ├── omni_motion_store.cpp
│   │       ├── omni_motion_validator.cpp
│   │       ├── posture_control.cpp
│   │       ├── posture_formatter.cpp
│   │       ├── posture_gate.cpp
│   │       ├── posture_service.cpp
│   │       ├── posture_store.cpp
│   │       ├── profile.cpp
│   │       ├── remote_controller_formatter.cpp
│   │       ├── remote_controller_monitor.cpp
│   │       ├── remote_controller_service.cpp
│   │       ├── remote_controller_state.cpp
│   │       ├── remote_controller_store.cpp
│   │       ├── remote_controller_validator.cpp
│   │       ├── replay_data.cpp
│   │       ├── replay_engine.cpp
│   │       ├── replay_formatter.cpp
│   │       ├── replay_loader.cpp
│   │       ├── replay_validator.cpp
│   │       ├── robot_mode_status.cpp
│   │       ├── state_store.cpp
│   │       ├── t2_end_effector_capabilities.cpp
│   │       ├── telemetry_formatter.cpp
│   │       ├── telemetry_logger.cpp
│   │       ├── telemetry_record.cpp
│   │       ├── telemetry_validator.cpp
│   │       ├── trained_trajectory.cpp
│   │       ├── trained_trajectory_formatter.cpp
│   │       ├── trained_trajectory_service.cpp
│   │       ├── trained_trajectory_validator.cpp
│   │       ├── turning_motion.cpp
│   │       ├── turning_motion_formatter.cpp
│   │       ├── turning_motion_gate.cpp
│   │       ├── turning_motion_service.cpp
│   │       ├── turning_motion_store.cpp
│   │       └── turning_motion_validator.cpp
│   ├── tests/
│   │   ├── check_environment.sh
│   │   ├── test_action_sequence.cpp
│   │   ├── test_action_validation.cpp
│   │   ├── test_application_factory.cpp
│   │   ├── test_application_state_machine.cpp
│   │   ├── test_arm_state.cpp
│   │   ├── test_booster_sdk_robot.cpp
│   │   ├── test_booster_t2_wrapper.cpp
│   │   ├── test_builtin_action.cpp
│   │   ├── test_config_loader.cpp
│   │   ├── test_dexterous_hand.cpp
│   │   ├── test_diagnostics.cpp
│   │   ├── test_discovery.cpp
│   │   ├── test_discovery_model.cpp
│   │   ├── test_end_effector_capability.cpp
│   │   ├── test_extended_action_capability.cpp
│   │   ├── test_gamepad_teleop.cpp
│   │   ├── test_gripper_control.cpp
│   │   ├── test_head_control.cpp
│   │   ├── test_health_monitor.cpp
│   │   ├── test_imu.cpp
│   │   ├── test_keyboard_teleop.cpp
│   │   ├── test_lateral_motion.cpp
│   │   ├── test_linear_motion.cpp
│   │   ├── test_locomotion_supervisor.cpp
│   │   ├── test_low_level_state.cpp
│   │   ├── test_mock_robot.cpp
│   │   ├── test_mode_status.cpp
│   │   ├── test_odometry.cpp
│   │   ├── test_omni_motion.cpp
│   │   ├── test_posture.cpp
│   │   ├── test_remote_controller.cpp
│   │   ├── test_replay_framework.cpp
│   │   ├── test_speed_limits.cpp
│   │   ├── test_state_store.cpp
│   │   ├── test_telemetry_logger.cpp
│   │   ├── test_trained_trajectory.cpp
│   │   ├── test_turning_motion.cpp
│   │   └── validation/
│   │       └── yolo/
│   │           ├── test_static_yolo.py
│   │           └── verify_production_yolo.py
│   └── tools/
│       ├── booster_action_sequence.cpp
│       ├── booster_action_validator.cpp
│       ├── booster_app.cpp
│       ├── booster_arm_state.cpp
│       ├── booster_builtin_action.cpp
│       ├── booster_dexterous_hand.cpp
│       ├── booster_diagnostics.cpp
│       ├── booster_discover.cpp
│       ├── booster_end_effector_capability.cpp
│       ├── booster_extended_action_catalog.cpp
│       ├── booster_gamepad_device_probe.cpp
│       ├── booster_gamepad_map.cpp
│       ├── booster_gripper.cpp
│       ├── booster_head_control.cpp
│       ├── booster_imu.cpp
│       ├── booster_keyboard_map.cpp
│       ├── booster_keyboard_teleop.cpp
│       ├── booster_lateral_motion.cpp
│       ├── booster_linear_motion.cpp
│       ├── booster_locomotion_supervisor.cpp
│       ├── booster_low_state.cpp
│       ├── booster_mic_reader.cpp
│       ├── booster_mode_status.cpp
│       ├── booster_odometry.cpp
│       ├── booster_omni_motion.cpp
│       ├── booster_posture.cpp
│       ├── booster_profile.cpp
│       ├── booster_real_action_sequence_probe.cpp
│       ├── booster_real_action_validation_probe.cpp
│       ├── booster_real_arm_state_probe.cpp
│       ├── booster_real_builtin_action_probe.cpp
│       ├── booster_real_dexterous_hand_probe.cpp
│       ├── booster_real_end_effector_probe.cpp
│       ├── booster_real_extended_action_probe.cpp
│       ├── booster_real_gripper_probe.cpp
│       ├── booster_real_head_control_probe.cpp
│       ├── booster_real_imu_probe.cpp
│       ├── booster_real_keyboard_teleop_probe.cpp
│       ├── booster_real_lateral_motion_probe.cpp
│       ├── booster_real_linear_motion_probe.cpp
│       ├── booster_real_low_state_probe.cpp
│       ├── booster_real_mode_status_probe.cpp
│       ├── booster_real_odometry_probe.cpp
│       ├── booster_real_omni_motion_probe.cpp
│       ├── booster_real_posture_probe.cpp
│       ├── booster_real_readonly_probe.cpp
│       ├── booster_real_remote_controller_probe.cpp
│       ├── booster_real_supervised_motion_probe.cpp
│       ├── booster_real_trained_trajectory_probe.cpp
│       ├── booster_real_turning_motion_probe.cpp
│       ├── booster_remote_controller.cpp
│       ├── booster_replay.cpp
│       ├── booster_state_machine.cpp
│       ├── booster_telemetry_logger.cpp
│       ├── booster_trained_trajectory.cpp
│       ├── booster_turning_motion.cpp
│       ├── booster_wrapper_status.cpp
│       ├── corridor_landmarks.py
│       ├── corridor_sports.py
│       ├── dashboard_simulation_capture.py
│       ├── dashboard_simulation_tasks.py
│       ├── dashboard_walk_control.py
│       ├── dashboard_walk_state.py
│       ├── gazebo_walk_goal/
│       │   ├── CMakeLists.txt
│       │   ├── GazeboWalkGoal.cc
│       │   ├── GazeboWalkGoal.qml
│       │   └── GazeboWalkGoal.qrc
│       ├── generate_gazebo_corridor.py
│       ├── inspect_booster_t2_interfaces.sh
│       ├── inspect_section20_signatures.sh
│       ├── onboard_arm64_preflight.sh
│       ├── run_t2_dashboard_rviz.sh
│       ├── run_t2_gazebo_preview.py
│       ├── run_t2_gazebo_walk.py
│       ├── run_t2_walk.py
│       ├── run_t2_walk.sh
│       ├── t2_corridor_course.py
│       ├── t2_corridor_stairs.py
│       ├── t2_frontier_explorer.py
│       ├── t2_revo2_model.py
│       ├── t2_revo2_motion.py
│       ├── t2_sensor_preflight.py
│       ├── t2_simulated_pickup.py
│       ├── t2_stair_physics_trial.py
│       ├── t2_stair_traversal.py
│       └── t2_steep_stair_preview.py
├── README.md
├── WSL_PACKAGE_INVENTORY.md
└── docs/
    ├── motion_retargeting/
    │   ├── 00_START_HERE.md
    │   ├── 01_EXISTING_PACKAGE_ANALYSIS.md
    │   ├── 02_BVH_FILE_FORMAT_GUIDE.md
    │   ├── 03_RETARGETING_MATHEMATICS.md
    │   ├── 04_CMU_DATASET_DOWNLOAD_AND_INSTALLATION.md
    │   ├── 05_CMU_COMPLETE_MOTION_CATALOG.md
    │   ├── 06_HUMAN_AND_BOOSTER_SKELETON.md
    │   ├── 07_JOINT_MAPPING_GUIDE.md
    │   ├── 08_COORDINATE_CONVERSION_GUIDE.md
    │   ├── 09_RETARGETING_ALGORITHM_GUIDE.md
    │   ├── 10_SOURCE_CODE_LINE_BY_LINE.md
    │   ├── 11_FILE_AND_FUNCTION_CONNECTIONS.md
    │   ├── 12_BATCH_PROCESSING_GUIDE.md
    │   ├── 13_MOTION_LIBRARY_GUIDE.md
    │   ├── 14_MUJOCO_PLAYBACK_GUIDE.md
    │   ├── 15_DYNAMIC_SIMULATION_GUIDE.md
    │   ├── 16_MOTION_VALIDATION_GUIDE.md
    │   ├── 17_CREATE_MOTION_FROM_KEYFRAMES.md
    │   ├── 18_CREATE_MOTION_USING_PYTHON.md
    │   ├── 19_EDIT_EXISTING_CMU_MOTION.md
    │   ├── 20_CREATE_MOTION_USING_DASHBOARD.md
    │   ├── 21_MOTION_BLENDING_AND_SEQUENCING.md
    │   ├── 22_PHYSICAL_BOOSTER_T2_INTERFACE.md
    │   ├── 23_PHYSICAL_MOTION_COMPATIBILITY.md
    │   ├── 24_SIM2REAL_INTEGRATION_GUIDE.md
    │   ├── 25_ROS2_INTEGRATION_GUIDE.md
    │   ├── 26_SAFETY_AND_MOTION_AUTHORIZATION.md
    │   ├── 27_OFFLINE_INSTALLATION_GUIDE.md
    │   ├── 28_TESTING_AND_VALIDATION_REPORT.md
    │   ├── 29_TROUBLESHOOTING_GUIDE.md
    │   ├── 30_COMPLETE_USER_MANUAL.md
    │   ├── 31_COMPLETE_COMMAND_REFERENCE.md
    │   ├── 32_DEVELOPMENT_PROGRESS.md
    │   ├── 33_FINAL_PROJECT_FILE_TREE.md
    │   ├── source/
    │   │   ├── __init___py.md
    │   │   ├── action_browser_py.md
    │   │   ├── batch_py.md
    │   │   ├── bvh_py.md
    │   │   ├── bvh_retarget_launch_py.md
    │   │   ├── bvh_retarget_node_py.md
    │   │   ├── catalog_py.md
    │   │   ├── human_pose_mujoco_launch_py.md
    │   │   ├── live_pose_py.md
    │   │   ├── live_pose_viewer_py.md
    │   │   ├── lower_body_py.md
    │   │   ├── setup_py.md
    │   │   ├── test_batch_preview_py.md
    │   │   ├── upper_body_py.md
    │   │   └── whole_body_py.md
    │   └── tutorials/
    │       ├── 01_KEYFRAME_WAVE.md
    │       ├── 02_EDIT_AND_COMPARE.md
    │       └── 03_PYTHON_NUMERICAL_KEYFRAMES.md
    ├── physical_robot_development_requirements/
    │   ├── 00_README.md
    │   ├── 01_COMPLETE_PROJECT_GAP_ANALYSIS.md
    │   ├── 02_CURRENT_AND_REQUIRED_ARCHITECTURE.md
    │   ├── 03_PHYSICAL_ROBOT_INTERFACE_REQUIREMENTS.md
    │   ├── 04_ADDITIONAL_COMMUNICATION_CODE.md
    │   ├── 05_ADDITIONAL_ROS2_INTERFACE_CODE.md
    │   ├── 06_ADDITIONAL_BOOSTER_SDK_CODE.md
    │   ├── 07_DASHBOARD_ADDITIONAL_DEVELOPMENT.md
    │   ├── 08_SLAM_ADDITIONAL_DEVELOPMENT.md
    │   ├── 09_PERCEPTION_ADDITIONAL_DEVELOPMENT.md
    │   ├── 10_MOTION_RETARGETING_ADDITIONAL_DEVELOPMENT.md
    │   ├── 11_SIM2REAL_ADDITIONAL_DEVELOPMENT.md
    │   ├── 12_AUTONOMOUS_EXPLORATION_ADDITIONAL_DEVELOPMENT.md
    │   ├── 13_TF_AND_KINEMATICS_ADDITIONAL_DEVELOPMENT.md
    │   ├── 14_SAFETY_ADDITIONAL_DEVELOPMENT.md
    │   ├── 15_INTERPACKAGE_INTEGRATION_REQUIREMENTS.md
    │   ├── 16_ADDITIONAL_LAUNCH_AND_CONFIG_FILES.md
    │   ├── 17_ADDITIONAL_OFFLINE_DEPENDENCIES.md
    │   ├── 18_ADDITIONAL_TEST_REQUIREMENTS.md
    │   ├── 19_IMPLEMENTATION_PRIORITY_AND_ROADMAP.md
    │   ├── 20_PROPOSED_PROJECT_FILE_TREE.md
    │   ├── 21_PHYSICAL_ROBOT_INTERFACE_CONTRACT.md
    │   ├── 22_DEVELOPMENT_ACCEPTANCE_CHECKLIST.md
    │   ├── 23_PROPOSED_CODE_AND_PATCHES.md
    │   ├── 24_PHYSICAL_OPERATING_CASES.md
    │   └── requirements/
    │       ├── COM-ADD-001_DISCOVER_ORIGINAL_PRODUCERS.md
    │       ├── DASH-ADD-001_DEFAULT_ROS_WRAPPER_TO_EXECUTION_OFF.md
    │       ├── DASH-ADD-002_ADD_COMMAND_FREE_DASHBOARD_OBSERVATION_PROFILE.md
    │       ├── DASH-ADD-003_DISPLAY_STALE_STATE_SEPARATELY_FROM_BACKEND_REACHABILITY.md
    │       ├── EXP-ADD-001_REJECT_MALFORMED_OCCUPANCY_PAYLOADS.md
    │       ├── EXP-ADD-002_REUSE_PLANNER_AND_EXISTING_ROUTE_INTERFACES.md
    │       ├── EXP-ADD-003_SEPARATE_HAZARD_ASSURANCE_FROM_DEPTH_WINDOW_GATE.md
    │       ├── EXP-ADD-004_CLEAR_RETAINED_PATHS_WHEN_VALIDITY_IS_LOST.md
    │       ├── INT-ADD-001_ENFORCE_PASSIVE_PROFILE_AND_SIMULATION_ISOLATION.md
    │       ├── OFF-ADD-001_QUALIFY_COMPLETE_OFFLINE_ARM64_ARTIFACT_SET.md
    │       ├── PER-ADD-001_USE_VERIFIED_PERCEPTION_RGB_TRANSPORT.md
    │       ├── RET-ADD-001_QUALIFY_JOINT_MODEL_MAPPING_BEFORE_PHYSICAL_USE.md
    │       ├── ROS-ADD-001_NORMALIZE_MISSING_NATIVE_FEEDBACK.md
    │       ├── ROS-ADD-002_MONITOR_RGB_D_READINESS.md
    │       ├── SAFE-ADD-001_CENTRALIZE_SOURCE_BOUND_MOTION_OWNERSHIP.md
    │       ├── SDK-ADD-001_RETAIN_HIGH_LEVEL_SDK_BRIDGE.md
    │       ├── SDK-ADD-002_BOUND_SDK_CALL_AND_INDEPENDENT_STOP_LATENCY.md
    │       ├── SIM-ADD-001_QUALIFY_PHYSICAL_SHADOW_STATE_FRESHNESS.md
    │       ├── SIM-ADD-002_ADD_ISOLATED_EDUCATIONAL_MOCK_AUDIT.md
    │       ├── SLAM-ADD-001_USE_UPSTREAM_MAPPING_AND_SYNCHRONIZATION.md
    │       ├── SLAM-ADD-002_VERIFY_ALIGNED_DEPTH_AND_CAMERAINFO.md
    │       ├── SLAM-ADD-003_SELECT_A_VERIFIED_ODOMETRY_PROFILE.md
    │       ├── SLAM-ADD-004_SURFACE_MAPPER_FAILURE_AND_MAP_FRESHNESS.md
    │       ├── TEST-ADD-001_ADD_END_TO_END_DRY_RUN_FAULT_FIXTURES.md
    │       └── TF-ADD-001_CALIBRATE_STAMPED_HEAD_AND_OPTICAL_TF.md
    ├── physical_robot_troubleshooting/
    │   ├── 00_README.md
    │   ├── 01_COMPLETE_PROJECT_FAULT_REPORT.md
    │   ├── 02_ENVIRONMENT_AND_DEPENDENCY_GUIDE.md
    │   ├── 03_OFFLINE_INSTALLATION_GUIDE.md
    │   ├── 04_NETWORK_AND_DDS_TROUBLESHOOTING.md
    │   ├── 05_ROS2_COMMUNICATION_TROUBLESHOOTING.md
    │   ├── 06_BOOSTER_SDK_TROUBLESHOOTING.md
    │   ├── 07_DASHBOARD_TROUBLESHOOTING.md
    │   ├── 08_SLAM_TROUBLESHOOTING.md
    │   ├── 09_PERCEPTION_TROUBLESHOOTING.md
    │   ├── 10_MOTION_RETARGETING_TROUBLESHOOTING.md
    │   ├── 11_SIM2REAL_TROUBLESHOOTING.md
    │   ├── 12_AUTONOMOUS_EXPLORATION_TROUBLESHOOTING.md
    │   ├── 13_TF_AND_ROBOT_DESCRIPTION_TROUBLESHOOTING.md
    │   ├── 14_ROBOT_SAFETY_TROUBLESHOOTING.md
    │   ├── 15_PERFORMANCE_AND_RESOURCE_TROUBLESHOOTING.md
    │   ├── 16_INTERPACKAGE_INTEGRATION_TROUBLESHOOTING.md
    │   ├── 17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md
    │   ├── 18_COMPLETE_DIAGNOSTIC_COMMAND_REFERENCE.md
    │   ├── 19_FAULT_INDEX_AND_DECISION_TREE.md
    │   ├── 20_FINAL_DEPLOYMENT_CHECKLIST.md
    │   ├── 21_RECOVERY_AND_ROLLBACK_GUIDE.md
    │   └── faults/
    │       ├── BLD-001_SOURCED_OVERLAY_SELECTS_STALE_PACKAGE.md
    │       ├── BLD-002_SDK_ARCHIVE_OR_LOADER_DEPENDENCY_MISMATCH.md
    │       ├── DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md
    │       ├── DASH-002_LOCAL_DASHBOARD_PORT_ALREADY_BOUND.md
    │       ├── DASH-003_MOCK_UI_BADGE_MISTAKEN_FOR_LIVE_TELEMETRY.md
    │       ├── DASH-004_RVIZ_STREAM_HAS_NO_FRESH_CAPTURE.md
    │       ├── DASH-005_BACKEND_ONLY_STILL_REGISTERS_COMMAND_PUBLISHERS.md
    │       ├── DDS-001_ROS_AND_NATIVE_SDK_DISCOVERY_SETTINGS_DISAGREE.md
    │       ├── DDS-002_CYCLONEDDS_PARTICIPANT_INDEX_ALLOCATION_FAILED.md
    │       ├── ENV-001_WRONG_CPU_OR_OS_TARGET.md
    │       ├── ENV-002_PYTHON_EXTENSION_OR_WHEEL_ABI_MISMATCH.md
    │       ├── EXP-001_FORWARD_DEPTH_GATE_CANNOT_VERIFY_FALLS_OR_BLIND_SPOTS.md
    │       ├── EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md
    │       ├── EXP-003_STALLED_EXPLORATION_STAYS_HALTED.md
    │       ├── EXP-004_MALFORMED_GRID_CAN_RAISE_IN_MAP_CALLBACK.md
    │       ├── EXP-005_STOPPED_EXPLORER_CAN_LEAVE_RETAINED_ROUTE_VISIBLE.md
    │       ├── INT-001_INTEGRATED_REAL_IS_OBSERVATION_ONLY.md
    │       ├── INT-002_INTEGRATED_PROFILE_IS_MISSING_ITS_AUTHORITATIVE_INPUT_PROVIDER.md
    │       ├── INT-003_PRODUCER_EXITS_WHILE_PANEL_STAYS_ONLINE.md
    │       ├── NET-001_ETHERNET_USES_THE_WRONG_ROUTE_OR_INTERFACE.md
    │       ├── NET-002_WIN10_WSL2_DISCOVERY_DIFFERS_FROM_NATIVE_ETHERNET.md
    │       ├── OFF-001_OFFLINE_APT_BUNDLE_MISSING_DEPENDENCY_CLOSURE.md
    │       ├── OFF-002_OFFLINE_MODELS_OR_CALIBRATION_FILES_OMITTED.md
    │       ├── PER-001_CUDA_INFERENCE_BACKEND_INCOMPATIBLE_WITH_JETPACK.md
    │       ├── PER-002_YOLO_OR_OCR_WIRED_TO_WRONG_RGB_SOURCE.md
    │       ├── PER-003_MODEL_STARTS_BUT_DETECTIONS_REMAIN_EMPTY_OR_MISLABELED.md
    │       ├── PERF-001_SLAM_PLUS_PERCEPTION_SATURATION_DEGRADES_FRESHNESS.md
    │       ├── PERF-002_DISK_EXHAUSTION_OR_PERMISSIONS_PREVENT_MAP_PERSISTENCE.md
    │       ├── RET-001_BVH_INPUT_OR_MUJOCO_ASSET_IS_MISSING.md
    │       ├── RET-002_SIMULATED_AXES_OR_LIMITS_DIVERGE_FROM_HARDWARE.md
    │       ├── ROS-001_DISCOVERED_MESSAGE_TYPE_IS_UNAVAILABLE_LOCALLY.md
    │       ├── ROS-002_QOS_INCOMPATIBLE_FOR_A_DISCOVERED_STREAM.md
    │       ├── ROS-003_SIMULATION_AND_HARDWARE_SHARE_AN_AUTHORITATIVE_GRAPH.md
    │       ├── ROS-004_JOYSTICK_DEVICE_OR_TOPIC_SUPPLIES_NO_USABLE_SAMPLES.md
    │       ├── SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md
    │       ├── SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md
    │       ├── SAFE-003_RESTART_OR_RECONNECT_RETAINS_UNEXPECTED_MOTION_AUTHORITY.md
    │       ├── SAFE-004_EXECUTE_AND_DEADMAN_STATE_HAVE_NO_INDEPENDENT_EXPIRY.md
    │       ├── SAFE-005_SDK_CALL_CAN_DELAY_BRIDGE_WATCHDOG.md
    │       ├── SDK-001_NATIVE_DDS_FEEDBACK_MISTAKEN_FOR_NORMALIZED_ROS_STREAMS.md
    │       ├── SDK-002_VENDOR_MODE_OR_EXECUTION_GATE_BLOCKS_CONTROL.md
    │       ├── SIM-001_SIM2REAL_FILES_ARE_VISUALIZATION_OBSERVATIONS_ONLY.md
    │       ├── SIM-002_SHADOW_WATCHES_RECEIPT_AGE_RATHER_THAN_SOURCE_AGE.md
    │       ├── SLAM-001_RTAB_MAP_HAS_NO_SYNCHRONIZED_RGB_D_FRAMES.md
    │       ├── SLAM-002_WRONG_CAMERA_CALIBRATION_OR_DEPTH_ALIGNMENT.md
    │       ├── SLAM-003_BLANK_DATABASE_PATH_MADE_RVIZ_GLOBAL_FRAME_UNAVAILABLE.md
    │       ├── SLAM-004_ODOMETRY_PROFILE_MISMATCHES_AVAILABLE_INPUTS.md
    │       ├── SLAM-005_RVIZ_FIXED_FRAME_OR_CLOUD_QOS_DOES_NOT_MATCH.md
    │       ├── SLAM-006_LOCALIZATION_DATABASE_ABSENT_OR_INCOMPATIBLE.md
    │       ├── TF-001_HEAD_EXTRINSICS_OR_TF_AUTHORITY_ARE_INCORRECT.md
    │       └── TF-002_PHYSICAL_SENSORS_USE_MIXED_SIMULATED_OR_WALL_CLOCK.md
    └── sim2real/
        ├── 00_START_HERE.md
        ├── 01_EXISTING_SIM2REAL_PACKAGE_ANALYSIS.md
        ├── 02_SIM2REAL_FUNDAMENTALS.md
        ├── 03_SIM2REAL_IMPLEMENTATION_METHODS.md
        ├── 04_COMPLETE_SYSTEM_ARCHITECTURE.md
        ├── 05_SIMULATION_AND_PHYSICAL_COMPARISON.md
        ├── 06_SOURCE_CODE_LINE_BY_LINE.md
        ├── 07_FILE_AND_FUNCTION_CONNECTIONS.md
        ├── 08_ROS2_TOPICS_SERVICES_AND_ACTIONS.md
        ├── 09_BOOSTER_SDK_INTERFACE_GUIDE.md
        ├── 10_PHYSICAL_ROBOT_STATE_RECEPTION.md
        ├── 11_JOINT_MAPPING_AND_COORDINATE_CONVERSION.md
        ├── 12_OBSERVATION_CONSTRUCTION_GUIDE.md
        ├── 13_ACTION_CONVERSION_GUIDE.md
        ├── 14_POLICY_INFERENCE_GUIDE.md
        ├── 15_CONTROL_LOOP_AND_TIMING_GUIDE.md
        ├── 16_MOTION_RETARGETING_INTEGRATION.md
        ├── 17_AUTONOMOUS_EXPLORATION_INTEGRATION.md
        ├── 18_SIM2REAL_NODE_DEVELOPMENT_STEP_BY_STEP.md
        ├── 19_COMPLETE_PYTHON_IMPLEMENTATION.md
        ├── 20_CPP_IMPLEMENTATION_AND_COMPARISON.md
        ├── 21_LAUNCH_AND_CONFIGURATION_GUIDE.md
        ├── 22_SAFETY_AND_COMMAND_AUTHORIZATION.md
        ├── 23_MOCK_SDK_TESTING_GUIDE.md
        ├── 24_MUJOCO_VALIDATION_GUIDE.md
        ├── 25_PHYSICAL_ROBOT_INTEGRATION_GUIDE.md
        ├── 26_COMPLETE_PHYSICAL_STARTUP_GUIDE.md
        ├── 27_DASHBOARD_INTEGRATION_GUIDE.md
        ├── 28_OFFLINE_INSTALLATION_GUIDE.md
        ├── 29_MISSING_FUNCTIONALITY_ANALYSIS.md
        ├── 30_TROUBLESHOOTING_GUIDE.md
        ├── 31_COMPLETE_COMMAND_REFERENCE.md
        ├── 32_CREATE_YOUR_OWN_SIM2REAL_NODE.md
        ├── 33_TESTING_AND_ACCEPTANCE_REPORT.md
        ├── 34_FINAL_PROJECT_FILE_TREE.md
        ├── algorithms/
        │   └── 01_MATHEMATICAL_CHECKS.md
        ├── faults/
        │   └── 01_SIM2REAL_FAILURE_TRIAGE.md
        ├── operating_cases/
        │   └── 01_OPERATING_CASES.md
        └── source_files/
            ├── PROPOSED_CMakeLists_txt.md
            ├── PROPOSED_cpp_mock_audit_cpp.md
            ├── PROPOSED_mock_audit_launch_py.md
            ├── PROPOSED_mock_audit_py.md
            ├── PROPOSED_mock_audit_yaml.md
            ├── PROPOSED_test_mock_audit_py.md
            ├── __init___py.md
            ├── booster_t2_sim2real.md
            ├── capture_py.md
            ├── full_system_launch_py.md
            ├── motion_file_py.md
            ├── package_xml.md
            ├── run_t2_walk_py.md
            ├── setup_cfg.md
            ├── setup_py.md
            └── stationary_scan_py.md
```

## Annotated core reading paths

- [Booster_T2/dashboard/backend/app/main.py](../../../Booster_T2/dashboard/backend/app/main.py) · Dashboard. [Source laboratory](../dashboard/source/main_py.md)
- [Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx](../../../Booster_T2/dashboard/frontend/src/components/navigation/SimulationNavigation.tsx) · Dashboard. [Source laboratory](../dashboard/source/SimulationNavigation_tsx.md)
- [Booster_T2/dashboard/backend/app/api/simulation.py](../../../Booster_T2/dashboard/backend/app/api/simulation.py) · Dashboard. [Source laboratory](../dashboard/source/simulation_py.md)
- [Booster_T2/tools/dashboard_simulation_tasks.py](../../../Booster_T2/tools/dashboard_simulation_tasks.py) · Dashboard. [Source laboratory](../dashboard/source/dashboard_simulation_tasks_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · RGB-D SLAM. [Source laboratory](../slam/source/slam_launch_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · RGB-D SLAM. [Source laboratory](../slam/source/rgbd_mapping_launch_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py) · RGB-D SLAM. [Source laboratory](../slam/source/sim_cart_pose_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py) · RGB-D SLAM. [Source laboratory](../slam/source/validate_slam_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py) · Perception. [Source laboratory](../perception/source/ocr_perception_launch_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) · Perception. [Source laboratory](../perception/source/ocr_node_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py) · Perception. [Source laboratory](../perception/source/yolo_node_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py) · Perception. [Source laboratory](../perception/source/face_recognition_node_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py) · Motion retargeting. [Source laboratory](../motion_retargeting/source/bvh_retarget_launch_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py) · Motion retargeting. [Source laboratory](../motion_retargeting/source/bvh_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) · Motion retargeting. [Source laboratory](../motion_retargeting/source/bvh_retarget_node_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py) · Motion retargeting. [Source laboratory](../motion_retargeting/source/batch_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py) · Sim-to-Real. [Source laboratory](../sim2real/source/sim2real_setup_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py) · Sim-to-Real. [Source laboratory](../sim2real/source/capture_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py) · Sim-to-Real. [Source laboratory](../sim2real/source/stationary_scan_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py) · Sim-to-Real. [Source laboratory](../sim2real/source/setup_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · Autonomous exploration. [Source laboratory](../autonomous_exploration/source/physical_exploration_launch_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · Autonomous exploration. [Source laboratory](../autonomous_exploration/source/physical_frontier_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · Autonomous exploration. [Source laboratory](../autonomous_exploration/source/frontier_route_py.md)
- [Booster_T2/tools/t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py) · Autonomous exploration. [Source laboratory](../autonomous_exploration/source/t2_frontier_explorer_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py) · Interfaces, bringup and SDK bridge. [Source laboratory](../supporting_packages/source/full_system_launch_py.md)
- [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · Interfaces, bringup and SDK bridge. [Source laboratory](../supporting_packages/source/booster_t2_teleop_node_cpp.md)
- [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · Interfaces, bringup and SDK bridge. [Source laboratory](../supporting_packages/source/booster_sdk_locomotion_backend_cpp.md)
- [Booster_T2/ros2_ws/src/booster_ros2_interface/CMakeLists.txt](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/CMakeLists.txt) · Interfaces, bringup and SDK bridge. [Source laboratory](../supporting_packages/source/CMakeLists_txt.md)
