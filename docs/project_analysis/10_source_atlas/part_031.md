# Source atlas · Part 31

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_030.md) · [Next part](part_032.md)

<a id="f-aaa4df8f2fadb4"></a>

#### 10.223 Booster_T2/assets/booster_assets/robots/T2/T2_31dof_Revo2Hand/T2_31dof_Revo2Hand.xml

- Package and format — · xml · mode depends on caller. 497 lines.
- Role T2 31dof Revo2Hand — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <mujoco model="T2_31dof">
    2    <compiler angle="radian" meshdir="meshes/" autolimits="true" />
    3    <option timestep="0.001" tolerance="1e-6" impratio="10" solver="Newton" />
    4    <default>
    5      <default class="T2_31dof">
    6        <default class="visual">
    7          <geom group="1" type="mesh" density="0" contype="0" conaffinity="0" rgba="0.75294 0.75294 0.75294 1" />
    8        </default>
    9        <default class="collision">
   10          <geom group="3" contype="1" conaffinity="1" rgba="0.4549 0.7294 0.9569 0.9" />
   11        </default>
   12      </default>
   13    </default>
   14    <asset>
   15      <mesh name="trunk" file="trunk.STL" />
   16      <mesh name="head_yaw_link" file="head_yaw_link.STL" />
   17      <mesh name="head_pitch_link" file="head_pitch_link.STL" />
   18      <mesh name="head_pitch_link_collision" file="head_pitch_link_collision.STL" />
   19      <mesh name="left_shoulder_pitch_link" file="left_shoulder_pitch_link.STL" />
   20      <mesh name="left_shoulder_roll_link" file="left_shoulder_roll_link.STL" />
   21      <mesh name="left_elbow_pitch_link" file="left_elbow_pitch_link.STL" />
   22      <mesh name="left_elbow_yaw_link" file="left_elbow_yaw_link.STL" />
   23      <mesh name="left_wrist_pitch_link" file="left_wrist_pitch_link.STL" />
   24      <mesh name="left_wrist_yaw_link" file="left_wrist_yaw_link.STL" />
   25      <mesh name="left_wrist_roll_link" file="left_wrist_roll_link.STL" />
   26      <mesh name="right_shoulder_pitch_link" file="right_shoulder_pitch_link.STL" />
   27      <mesh name="right_shoulder_roll_link" file="right_shoulder_roll_link.STL" />
   28      <mesh name="right_elbow_pitch_link" file="right_elbow_pitch_link.STL" />
   29      <mesh name="right_elbow_yaw_link" file="right_elbow_yaw_link.STL" />
   30      <mesh name="right_wrist_pitch_link" file="right_wrist_pitch_link.STL" />
   31      <mesh name="right_wrist_yaw_link" file="right_wrist_yaw_link.STL" />
   32      <mesh name="right_wrist_roll_link" file="right_wrist_roll_link.STL" />
   33      <mesh name="waist_pitch_link" file="waist_pitch_link.STL" />
   34      <mesh name="waist_roll_link" file="waist_roll_link.STL" />
   35      <mesh name="waist_yaw_link" file="waist_yaw_link.STL" />
   36      <mesh name="waist_yaw_link_collision" file="waist_yaw_link_collision.STL" />
   37      <mesh name="left_hip_pitch_link" file="left_hip_pitch_link.STL" />
   38      <mesh name="left_hip_roll_link" file="left_hip_roll_link.STL" />
   39      <mesh name="left_hip_yaw_link" file="left_hip_yaw_link.STL" />
   40      <mesh name="left_knee_pitch_link" file="left_knee_pitch_link.STL" />
   41      <mesh name="left_ankle_pitch_link" file="left_ankle_pitch_link.STL" />
   42      <mesh name="left_ankle_roll_link" file="left_ankle_roll_link.STL" />
   43      <mesh name="right_hip_pitch_link" file="right_hip_pitch_link.STL" />
   44      <mesh name="right_hip_roll_link" file="right_hip_roll_link.STL" />
   45      <mesh name="right_hip_yaw_link" file="right_hip_yaw_link.STL" />
   46      <mesh name="right_knee_pitch_link" file="right_knee_pitch_link.STL" />
   47      <mesh name="right_ankle_pitch_link" file="right_ankle_pitch_link.STL" />
   48      <mesh name="right_ankle_roll_link" file="right_ankle_roll_link.STL" />
   49      <mesh name="logo" file="logo.STL" />
   50      <mesh name="left_base_link" content_type="model/stl" file="left_base_link.STL" />
   51      <mesh name="left_base_visual_link" content_type="model/stl" file="left_base_visual_link.STL" />
   52      <mesh name="left_thumb_metacarpal_link" content_type="model/stl" file="left_thumb_metacarpal_link.STL" />
   53      <mesh name="left_thumb_proximal_link" content_type="model/stl" file="left_thumb_proximal_link.STL" />
   54      <mesh name="left_thumb_proximal_visual_link" content_type="model/stl" file="left_thumb_proximal_visual_link.STL" />
   55      <mesh name="left_thumb_distal_link" content_type="model/stl" file="left_thumb_distal_link.STL" />
   56      <mesh name="left_thumb_touch_link" content_type="model/stl" file="left_thumb_touch_link.STL" />
   57      <mesh name="left_index_proximal_link" content_type="model/stl" file="left_index_proximal_link.STL" />
   58      <mesh name="left_index_distal_link" content_type="model/stl" file="left_index_distal_link.STL" />
   59      <mesh name="left_index_touch_link" content_type="model/stl" file="left_index_touch_link.STL" />
   60      <mesh name="left_middle_proximal_link" content_type="model/stl" file="left_middle_proximal_link.STL" />
   61      <mesh name="left_middle_distal_link" content_type="model/stl" file="left_middle_distal_link.STL" />
   62      <mesh name="left_middle_touch_link" content_type="model/stl" file="left_middle_touch_link.STL" />
   63      <mesh name="left_ring_proximal_link" content_type="model/stl" file="left_ring_proximal_link.STL" />
   64      <mesh name="left_ring_distal_link" content_type="model/stl" file="left_ring_distal_link.STL" />
   65      <mesh name="left_ring_touch_link" content_type="model/stl" file="left_ring_touch_link.STL" />
   66      <mesh name="left_pinky_proximal_link" content_type="model/stl" file="left_pinky_proximal_link.STL" />
   67      <mesh name="left_pinky_distal_link" content_type="model/stl" file="left_pinky_distal_link.STL" />
   68      <mesh name="left_pinky_touch_link" content_type="model/stl" file="left_pinky_touch_link.STL" />
   69      <mesh name="right_base_link" content_type="model/stl" file="right_base_link.STL" />
   70      <mesh name="right_base_visual_link" content_type="model/stl" file="right_base_visual_link.STL" />
   71      <mesh name="right_thumb_metacarpal_link" content_type="model/stl" file="right_thumb_metacarpal_link.STL" />
   72      <mesh name="right_thumb_proximal_visual_link" content_type="model/stl" file="right_thumb_proximal_visual_link.STL" />
   73      <mesh name="right_thumb_proximal_link" content_type="model/stl" file="right_thumb_proximal_link.STL" />
   74      <mesh name="right_thumb_distal_link" content_type="model/stl" file="right_thumb_distal_link.STL" />
   75      <mesh name="right_thumb_touch_link" content_type="model/stl" file="right_thumb_touch_link.STL" />
   76      <mesh name="right_index_proximal_link" content_type="model/stl" file="right_index_proximal_link.STL" />
   77      <mesh name="right_index_distal_link" content_type="model/stl" file="right_index_distal_link.STL" />
   78      <mesh name="right_index_touch_link" content_type="model/stl" file="right_index_touch_link.STL" />
   79      <mesh name="right_middle_proximal_link" content_type="model/stl" file="right_middle_proximal_link.STL" />
   80      <mesh name="right_middle_distal_link" content_type="model/stl" file="right_middle_distal_link.STL" />
   81      <mesh name="right_middle_touch_link" content_type="model/stl" file="right_middle_touch_link.STL" />
   82      <mesh name="right_ring_proximal_link" content_type="model/stl" file="right_ring_proximal_link.STL" />
   83      <mesh name="right_ring_distal_link" content_type="model/stl" file="right_ring_distal_link.STL" />
   84      <mesh name="right_ring_touch_link" content_type="model/stl" file="right_ring_touch_link.STL" />
   85      <mesh name="right_pinky_proximal_link" content_type="model/stl" file="right_pinky_proximal_link.STL" />
   86      <mesh name="right_pinky_distal_link" content_type="model/stl" file="right_pinky_distal_link.STL" />
   87      <mesh name="right_pinky_touch_link" content_type="model/stl" file="right_pinky_touch_link.STL" />
   88      <texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" />
   89      <texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" />
   90      <material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" />
   91    </asset>
   92    <worldbody>
   93      <light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" />
   94      <geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" />
   95      <body name="trunk" pos="0 0 0.979">
   96        <inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" />
   97        <site name="imu" size="0.01" pos="0.0 0.0 0.0" />
   98        <joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" />
   99        <geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" />
  100        <geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" />
  101        <geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" />
  102        <body name="head_yaw_link" pos="0.0537 0 0.2174">
  103          <inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" />
  104          <joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" />
  105          <geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" />
  106          <body name="head_pitch_link" pos="0 0 0.08506">
  107            <inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" />
  108            <joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" />
  109            <geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" />
  110            <geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" />
  111          </body>
  112        </body>
  113        <body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0">
  114          <inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
  115          <joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
  116          <geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
  117          <body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0">
  118            <inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
  119            <joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
  120            <geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
  121            <body name="left_elbow_pitch_link" pos="0.00662 0.1084 0">
  122              <inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
  123              <joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
  124              <geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
  125              <geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" />
  126              <body name="left_elbow_yaw_link" pos="0.0059 0.109 0">
  127                <inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
  128                <joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" />
  129                <geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
  130                <geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
  131                <body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0">
  132                  <inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
  133                  <joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
  134                  <geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
  135                  <geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  136                  <body name="left_wrist_yaw_link" pos="0 0.118 0">
  137                    <inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  138                    <joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" />
  139                    <geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  140                    <body name="left_wrist_roll_link">
  141                      <inertial pos="-0.000472847 0.0552271 0.0383774" quat="0.518289 -0.232423 0.220653 0.792886" mass="0.394254" diaginertia="0.000767853 0.00070188 0.000209422" />
  142                      <joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" />
  143                      <geom class="visual" mesh="left_wrist_roll_link" rgba="0.847 0.847 0.847 1" />
  144                      <geom class="visual" pos="0 0.07 0" quat="0.499998 -0.5 0.5 0.500002" mesh="left_base_link" rgba="0.2078 0.2078 0.2078 1" />
  145                      <geom class="visual" pos="0 0.07 0" quat="0.499998 -0.5 0.5 0.500002" mesh="left_base_visual_link" rgba="0.2078 0.2078 0.2078 1" />
  146                      <geom name="left_wrist_roll_link_collision" class="collision" type="mesh" pos="0 0.07 0" quat="0.499998 -0.5 0.5 0.500002" mesh="left_base_link" />
  147                      <body name="left_thumb_metacarpal_link" pos="0.0189999 0.0978251 -0.00450007" quat="0.45632 -0.456322 0.540158 0.54016">
  148                        <inertial pos="1.52304e-05 -0.0070724 -0.0042084" quat="0.882814 0.0586739 -0.0302438 0.465061" mass="0.01" diaginertia="1.66114e-07 1.56005e-07 4.93864e-08" />
  149                        <joint name="left_thumb_metacarpal_joint" pos="0 0 0" axis="0 0 1" range="0 1.57" actuatorfrcrange="-0.5 0.5" />
  150                        <geom class="visual" mesh="left_thumb_metacarpal_link" rgba="0.2078 0.2078 0.2078 1" />
  151                        <geom name="left_thumb_metacarpal_link_collision" class="collision" type="mesh" mesh="left_thumb_metacarpal_link" />
  152                        <body name="left_thumb_proximal_link" pos="0 -0.014227 0" quat="0.986557 -0.0765206 0.124804 -0.0726253">
  153                          <inertial pos="-3.69149e-07 -0.0277016 -0.00202668" quat="0.503512 0.49651 -0.496419 0.50351" mass="0.05" diaginertia="2.56296e-06 2.40451e-06 5.11892e-07" />
  154                          <joint name="left_thumb_proximal_joint" pos="0 0 0" axis="-1 0 0" range="0 1.03" actuatorfrcrange="-1.1 1.1" />
  155                          <geom class="visual" mesh="left_thumb_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  156                          <geom class="visual" mesh="left_thumb_proximal_visual_link" rgba="0.2078 0.2078 0.2078 1" />
  157                          <geom name="left_thumb_proximal_link_collision" class="collision" type="mesh" mesh="left_thumb_proximal_link" />
  158                          <body name="left_thumb_distal_link" pos="0 -0.052 0">
  159                            <inertial pos="0.00230662 -0.0109516 -0.00123487" quat="-0.154022 0.817907 0.119609 0.541294" mass="0.012" diaginertia="8.71937e-07 6.92661e-07 3.43083e-07" />
  160                            <joint name="left_thumb_distal_joint" pos="0 0 0" axis="-1 0 0" range="0 1.03" actuatorfrcrange="-1.1 1.1" />
  161                            <geom class="visual" mesh="left_thumb_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  162                            <geom name="left_thumb_distal_link_collision" class="collision" type="mesh" mesh="left_thumb_distal_link" />
  163                            <geom class="visual" pos="0 -0.013836 0.0076686" quat="0.99618 0.0873286 0 0" mesh="left_thumb_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  164                            <geom name="left_thumb_distal_link_collision_1" class="collision" type="mesh" pos="0 -0.013836 0.0076686" quat="0.99618 0.0873286 0 0" mesh="left_thumb_touch_link" />
  165                          </body>
  166                        </body>
  167                      </body>
  168                      <body name="left_index_proximal_link" pos="0.0295777 0.150876 0.00213479" quat="0.44189 -0.467977 0.602536 0.471892">
  169                        <inertial pos="-0.00223539 -3.80545e-06 0.0176439" quat="0.999799 -0.000616966 0.0200059 -0.000754874" mass="0.009" diaginertia="2.52119e-07 2.36343e-07 9.27846e-08" />
  170                        <joint name="left_index_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" />
  171                        <geom class="visual" mesh="left_index_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  172                        <geom name="left_index_proximal_link_collision" class="collision" type="mesh" mesh="left_index_proximal_link" />
  173                        <body name="left_index_distal_link" pos="0 0 0.032">
  174                          <inertial pos="0.00317525 5.29762e-08 0.0169679" quat="0.706084 0.0380162 0.0380125 0.706084" mass="0.011" diaginertia="7.45606e-07 7.31321e-07 8.7596e-08" />
  175                          <joint name="left_index_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" />
  176                          <geom class="visual" mesh="left_index_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  177                          <geom name="left_index_distal_link_collision" class="collision" type="mesh" mesh="left_index_distal_link" />
  178                          <geom class="visual" pos="0.014497 0 0.023303" quat="0.971859 0 0.235565 0" mesh="left_index_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  179                          <geom name="left_index_distal_link_collision_1" class="collision" type="mesh" pos="0.014497 0 0.023303" quat="0.971859 0 0.235565 0" mesh="left_index_touch_link" />
  180                        </body>
  181                      </body>
  182                      <body name="left_middle_proximal_link" pos="0.0100607 0.154993 0.00459346" quat="0.456079 -0.513164 0.558124 0.465996">
  183                        <inertial pos="-0.00222419 -3.61991e-06 0.020305" quat="0.999816 -0.000555887 0.019164 -0.000888931" mass="0.009" diaginertia="3.6726e-07 3.52522e-07 1.11867e-07" />
  184                        <joint name="left_middle_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" />
  185                        <geom class="visual" mesh="left_middle_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  186                        <geom name="left_middle_proximal_link_collision" class="collision" type="mesh" mesh="left_middle_proximal_link" />
  187                        <body name="left_middle_distal_link" pos="0 0 0.037" quat="0.997999 0 0.0632278 0">
  188                          <inertial pos="0.00140097 -2.38806e-08 0.0199686" quat="0.707156 0.00218065 0.00218097 0.707051" mass="0.011" diaginertia="1.04502e-06 1.02556e-06 1.1198e-07" />
  189                          <joint name="left_middle_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" />
  190                          <geom class="visual" mesh="left_middle_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  191                          <geom name="left_middle_distal_link_collision" class="collision" type="mesh" mesh="left_middle_distal_link" />
  192                          <geom class="visual" pos="0.012493 0 0.028393" quat="0.984807 0 0.17365 0" mesh="left_middle_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  193                          <geom name="left_middle_distal_link_collision_1" class="collision" type="mesh" pos="0.012493 0 0.028393" quat="0.984807 0 0.17365 0" mesh="left_middle_touch_link" />
  194                        </body>
  195                      </body>
  196                      <body name="left_ring_proximal_link" pos="-0.0100263 0.153982 0.00468774" quat="0.466272 -0.557876 0.512909 0.456387">
  197                        <inertial pos="-0.00234461 -5.32058e-06 0.0191786" quat="0.999832 -0.00064229 0.0183097 -0.000744974" mass="0.009" diaginertia="3.14467e-07 2.97624e-07 1.01836e-07" />
  198                        <joint name="left_ring_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" />
  199                        <geom class="visual" mesh="left_ring_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  200                        <geom name="left_ring_proximal_link_collision" class="collision" type="mesh" mesh="left_ring_proximal_link" />
  201                        <body name="left_ring_distal_link" pos="0 0 0.035" quat="0.997999 0 0.0632278 0">
  202                          <inertial pos="0.00129034 4.53539e-08 0.0194548" quat="0.707085 0.0014799 0.00147981 0.707126" mass="0.011" diaginertia="9.89389e-07 9.71389e-07 1.04668e-07" />
  203                          <joint name="left_ring_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" />
  204                          <geom class="visual" mesh="left_ring_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  205                          <geom name="left_ring_distal_link_collision" class="collision" type="mesh" mesh="left_ring_distal_link" />
  206                          <geom class="visual" pos="0.012028 0 0.027796" quat="0.984807 0 0.17365 0" mesh="left_ring_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  207                          <geom name="left_ring_distal_link_collision_1" class="collision" type="mesh" pos="0.012028 0 0.027796" quat="0.984807 0 0.17365 0" mesh="left_ring_touch_link" />
  208                        </body>
  209                      </body>
  210                      <body name="left_pinky_proximal_link" pos="-0.0293563 0.148694 0.00237341" quat="0.472481 -0.601976 0.467376 0.442658">
  211                        <inertial pos="-0.00213267 -7.0226e-06 0.016068" quat="0.999803 -0.000517111 0.0198307 -0.000287779" mass="0.009" diaginertia="1.97736e-07 1.82023e-07 8.19937e-08" />
  212                        <joint name="left_pinky_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" />
  213                        <geom class="visual" mesh="left_pinky_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  214                        <geom name="left_pinky_proximal_link_collision" class="collision" type="mesh" mesh="left_pinky_proximal_link" />
  215                        <body name="left_pinky_distal_link" pos="0 0 0.029">
  216                          <inertial pos="0.00314664 -1.39005e-07 0.0154188" quat="0.705138 0.0527333 0.0527275 0.705138" mass="0.011" diaginertia="5.74708e-07 5.71908e-07 7.15109e-08" />
  217                          <joint name="left_pinky_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" />
  218                          <geom class="visual" mesh="left_pinky_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  219                          <geom name="left_pinky_distal_link_collision" class="collision" type="mesh" mesh="left_pinky_distal_link" />
  220                          <geom class="visual" pos="0.01401 0 0.021124" quat="0.971859 0 0.235565 0" mesh="left_pinky_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  221                          <geom name="left_pinky_distal_link_collision_1" class="collision" type="mesh" pos="0.01401 0 0.021124" quat="0.971859 0 0.235565 0" mesh="left_pinky_touch_link" />
  222                        </body>
  223                      </body>
  224                    </body>
  225                  </body>
  226                </body>
  227              </body>
  228            </body>
  229          </body>
  230        </body>
  231        <body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0">
  232          <inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
  233          <joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
  234          <geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
  235          <body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0">
  236            <inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
  237            <joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
  238            <geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
  239            <body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0">
  240              <inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
  241              <joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
  242              <geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
  243              <geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" />
  244              <body name="right_elbow_yaw_link" pos="0.0059 -0.109 0">
  245                <inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
  246                <joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" />
  247                <geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
  248                <geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
  249                <body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0">
  250                  <inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
  251                  <joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
  252                  <geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
  253                  <geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  254                  <body name="right_wrist_yaw_link" pos="0 -0.118 0">
  255                    <inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  256                    <joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" />
  257                    <geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  258                    <body name="right_wrist_roll_link">
  259                      <inertial pos="-0.000466032 -0.0552384 0.0383435" quat="0.792725 0.220921 -0.232584 0.518349" mass="0.394254" diaginertia="0.000767336 0.000701344 0.00020939" />
  260                      <joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" />
  261                      <geom class="visual" mesh="right_wrist_roll_link" rgba="0.847 0.847 0.847 1" />
  262                      <geom class="visual" pos="0 -0.07 0" quat="0.499998 0.5 0.5 -0.500002" mesh="right_base_link" rgba="0.2078 0.2078 0.2078 1" />
  263                      <geom class="visual" pos="0 -0.07 0" quat="0.499998 0.5 0.5 -0.500002" mesh="right_base_visual_link" rgba="0.2078 0.2078 0.2078 1" />
  264                      <geom name="right_wrist_roll_link_collision" class="collision" type="mesh" pos="0 -0.07 0" quat="0.499998 0.5 0.5 -0.500002" mesh="right_base_link" />
  265                      <body name="right_thumb_metacarpal_link" pos="0.0198669 -0.0978251 -0.00561907" quat="0.45632 0.456322 0.540158 -0.54016">
  266                        <inertial pos="1.51106e-05 0.00707243 -0.00420847" quat="0.465075 -0.0302438 0.0586743 0.882807" mass="0.01" diaginertia="1.66115e-07 1.56006e-07 4.9387e-08" />
  267                        <joint name="right_thumb_metacarpal_joint" pos="0 0 0" axis="0 0 -1" range="0 1.57" actuatorfrcrange="-0.5 0.5" />
  268                        <geom class="visual" mesh="right_thumb_metacarpal_link" rgba="0.2078 0.2078 0.2078 1" />
  269                        <geom name="right_thumb_metacarpal_link_collision" class="collision" type="mesh" mesh="right_thumb_metacarpal_link" />
  270                        <body name="right_thumb_proximal_link" pos="0 0.014227 0" quat="0.986557 0.0765206 0.124804 0.0726253">
  271                          <inertial pos="-4.6972e-07 0.0277015 -0.00202656" quat="0.496496 0.503512 -0.503514 0.496429" mass="0.05" diaginertia="2.56295e-06 2.40452e-06 5.11916e-07" />
  272                          <joint name="right_thumb_proximal_joint" pos="0 0 0" axis="1 0 0" range="0 1.03" actuatorfrcrange="-1.1 1.1" />
  273                          <geom class="visual" mesh="right_thumb_proximal_visual_link" rgba="0.2078 0.2078 0.2078 1" />
  274                          <geom name="right_thumb_proximal_link_collision" class="collision" type="mesh" mesh="right_thumb_proximal_link" />
  275                          <body name="right_thumb_distal_link" pos="0 0.052 0">
  276                            <inertial pos="-0.00229861 0.00826353 -0.00122274" quat="0.507739 0.321773 -0.717314 0.352313" mass="0.012" diaginertia="1.5641e-06 1.44108e-06 2.79429e-07" />
  277                            <joint name="right_thumb_distal_joint" pos="0 0 0" axis="1 0 0" range="0 1.03" actuatorfrcrange="-1.1 1.1" />
  278                            <geom class="visual" mesh="right_thumb_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  279                            <geom name="right_thumb_distal_link_collision" class="collision" type="mesh" mesh="right_thumb_distal_link" />
  280                            <geom class="visual" pos="0 0.0137928 0.0076766" quat="0.999443 -0.033369 0 0" mesh="right_thumb_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  281                            <geom name="right_thumb_distal_link_collision_1" class="collision" type="mesh" pos="0 0.0137928 0.0076766" quat="0.999443 -0.033369 0 0" mesh="right_thumb_touch_link" />
  282                          </body>
  283                        </body>
  284                      </body>
  285                      <body name="right_index_proximal_link" pos="0.0295677 -0.150876 0.00211799" quat="0.44189 0.467977 0.602536 -0.471892">
  286                        <inertial pos="-0.00223495 3.15875e-06 0.0176402" quat="0.9998 0.000578854 0.0200071 0.00015863" mass="0.009" diaginertia="2.52201e-07 2.36436e-07 9.27798e-08" />
  287                        <joint name="right_index_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" />
  288                        <geom class="visual" mesh="right_index_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  289                        <geom name="right_index_proximal_link_collision" class="collision" type="mesh" mesh="right_index_proximal_link" />
  290                        <body name="right_index_distal_link" pos="0 0 0.032">
  291                          <inertial pos="0.0060876 -0.0025871 0.0119976" quat="0.432161 0.781 0.433372 0.124357" mass="0.011" diaginertia="1.3275e-06 1.06042e-06 3.35326e-07" />
  292                          <joint name="right_index_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" />
  293                          <geom class="visual" mesh="right_index_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  294                          <geom name="right_index_distal_link_collision" class="collision" type="mesh" mesh="right_index_distal_link" />
  295                          <geom class="visual" pos="0.014497 0 0.023303" quat="0.6361 0.734769 0.154182 -0.178098" mesh="right_index_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  296                          <geom name="right_index_distal_link_collision_1" class="collision" type="mesh" pos="0.014497 0 0.023303" quat="0.6361 0.734769 0.154182 -0.178098" mesh="right_index_touch_link" />
  297                        </body>
  298                      </body>
  299                      <body name="right_middle_proximal_link" pos="0.0100507 -0.154993 0.00457666" quat="0.456079 0.513164 0.558124 -0.465996">
  300                        <inertial pos="-0.00222511 5.25632e-06 0.0203008" quat="0.999816 0.00054813 0.0191911 0.000563992" mass="0.009" diaginertia="3.67373e-07 3.52646e-07 1.11857e-07" />
  301                        <joint name="right_middle_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" />
  302                        <geom class="visual" mesh="right_middle_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  303                        <geom name="right_middle_proximal_link_collision" class="collision" type="mesh" mesh="right_middle_proximal_link" />
  304                        <body name="right_middle_distal_link" pos="0 0 0.037">
  305                          <inertial pos="0.00383673 -2.75379e-08 0.0195634" quat="0.705794 0.043657 0.0436614 0.705722" mass="0.011" diaginertia="1.02484e-06 1.00137e-06 1.15978e-07" />
  306                          <joint name="right_middle_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" />
  307                          <geom class="visual" mesh="right_middle_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  308                          <geom name="right_middle_distal_link_collision" class="collision" type="mesh" mesh="right_middle_distal_link" />
  309                          <geom class="visual" pos="0.0159759 0 0.0265894" quat="0.971858 0 0.235566 0" mesh="right_middle_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  310                          <geom name="right_middle_distal_link_collision_1" class="collision" type="mesh" pos="0.0159759 0 0.0265894" quat="0.971858 0 0.235566 0" mesh="right_middle_touch_link" />
  311                        </body>
  312                      </body>
  313                      <body name="right_ring_proximal_link" pos="-0.0100373 -0.153982 0.00467094" quat="0.466272 0.557876 0.512909 -0.456387">
  314                        <inertial pos="-0.00234495 5.87955e-06 0.0191774" quat="0.999831 0.000632097 0.0183324 0.000717657" mass="0.009" diaginertia="3.14463e-07 2.97613e-07 1.01829e-07" />
  315                        <joint name="right_ring_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" />
  316                        <geom class="visual" mesh="right_ring_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  317                        <geom name="right_ring_proximal_link_collision" class="collision" type="mesh" mesh="right_ring_proximal_link" />
  318                        <body name="right_ring_distal_link" pos="0 0 0.035">
  319                          <inertial pos="0.0036609 5.57858e-08 0.0190714" quat="0.705818 0.0426796 0.0426796 0.705818" mass="0.011" diaginertia="9.70588e-07 9.48747e-07 1.08509e-07" />
  320                          <joint name="right_ring_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" />
  321                          <geom class="visual" mesh="right_ring_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  322                          <geom name="right_ring_distal_link_collision" class="collision" type="mesh" mesh="right_ring_distal_link" />
  323                          <geom class="visual" pos="0.0154392 0 0.0260561" quat="0.971858 0 0.235566 0" mesh="right_ring_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  324                          <geom name="right_ring_distal_link_collision_1" class="collision" type="mesh" pos="0.0154392 0 0.0260561" quat="0.971858 0 0.235566 0" mesh="right_ring_touch_link" />
  325                        </body>
  326                      </body>
  327                      <body name="right_pinky_proximal_link" pos="-0.0293663 -0.148694 0.00235671" quat="0.472481 0.601976 0.467376 -0.442658">
  328                        <inertial pos="-0.00213212 7.75039e-06 0.0160672" quat="0.999803 0.000555178 0.0198191 0.000562874" mass="0.009" diaginertia="1.97745e-07 1.82023e-07 8.19805e-08" />
  329                        <joint name="right_pinky_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" />
  330                        <geom class="visual" mesh="right_pinky_proximal_link" rgba="0.2078 0.2078 0.2078 1" />
  331                        <geom name="right_pinky_proximal_link_collision" class="collision" type="mesh" mesh="right_pinky_proximal_link" />
  332                        <body name="right_pinky_distal_link" pos="0 0 0.029">
  333                          <inertial pos="0.00314681 -1.62934e-07 0.0154194" quat="0.705138 0.0527383 0.0527295 0.705137" mass="0.011" diaginertia="5.74716e-07 5.71914e-07 7.1515e-08" />
  334                          <joint name="right_pinky_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" />
  335                          <geom class="visual" mesh="right_pinky_distal_link" rgba="0.2078 0.2078 0.2078 1" />
  336                          <geom name="right_pinky_distal_link_collision" class="collision" type="mesh" mesh="right_pinky_distal_link" />
  337                          <geom class="visual" pos="0.01401 0 0.021124" quat="0.971859 0 0.235565 0" mesh="right_pinky_touch_link" rgba="0.2078 0.2078 0.2078 1" />
  338                          <geom name="right_pinky_distal_link_collision_1" class="collision" type="mesh" pos="0.01401 0 0.021124" quat="0.971859 0 0.235565 0" mesh="right_pinky_touch_link" />
  339                        </body>
  340                      </body>
  341                    </body>
  342                  </body>
  343                </body>
  344              </body>
  345            </body>
  346          </body>
  347        </body>
  348        <body name="waist_pitch_link" pos="0.0583 0 -0.0745">
  349          <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  350          <joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" actuatorfrcrange="-138 138" armature="0.039514279799999996" />
  351          <geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" />
  352          <body name="waist_roll_link" pos="0.0027 0 -0.008">
  353            <inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" />
  354            <joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" actuatorfrcrange="-144 144" armature="0.0524116653" />
  355            <geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  356            <body name="waist_yaw_link" pos="0 0 -0.0832">
  357              <inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" />
  358              <joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" />
  359              <geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" />
  360              <geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" />
  361              <body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0">
  362                <inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  363                <joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  364                <geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  365                <geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  366                <body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0">
  367                  <inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  368                  <joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" />
  369                  <geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  370                  <geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  371                  <body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095">
  372                    <inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  373                    <joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  374                    <geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  375                    <geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" />
  376                    <body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868">
  377                      <inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  378                      <joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  379                      <geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  380                      <geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  381                      <body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515">
  382                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  383                        <joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" />
  384                        <geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  385                        <body name="left_ankle_roll_link" pos="0 0 -0.008">
  386                          <inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  387                          <joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" />
  388                          <geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  389                          <geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  390                        </body>
  391                      </body>
  392                    </body>
  393                  </body>
  394                </body>
  395              </body>
  396              <body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0">
  397                <inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  398                <joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  399                <geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  400                <geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  401                <body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0">
  402                  <inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  403                  <joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" />
  404                  <geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  405                  <geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  406                  <body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095">
  407                    <inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  408                    <joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  409                    <geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  410                    <geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" />
  411                    <body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868">
  412                      <inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  413                      <joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  414                      <geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  415                      <geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  416                      <body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515">
  417                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  418                        <joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" />
  419                        <geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  420                        <body name="right_ankle_roll_link" pos="0 0 -0.008">
  421                          <inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  422                          <joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" />
  423                          <geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  424                          <geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  425                        </body>
  426                      </body>
  427                    </body>
  428                  </body>
  429                </body>
  430              </body>
  431            </body>
  432          </body>
  433        </body>
  434      </body>
  435    </worldbody>
  436    <actuator>
  437      <motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  438      <motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  439      <motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  440      <motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  441      <motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  442      <motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  443      <motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  444      <motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  445      <motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  446      <motor name="left_thumb_metacarpal_joint" joint="left_thumb_metacarpal_joint" ctrlrange="-0.5 0.5" ctrllimited="true" />
  447      <motor name="left_thumb_proximal_joint" joint="left_thumb_proximal_joint" ctrlrange="-1.1 1.1" ctrllimited="true" />
  448      <motor name="left_thumb_distal_joint" joint="left_thumb_distal_joint" ctrlrange="-1.1 1.1" ctrllimited="true" />
  449      <motor name="left_index_proximal_joint" joint="left_index_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  450      <motor name="left_index_distal_joint" joint="left_index_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  451      <motor name="left_middle_proximal_joint" joint="left_middle_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  452      <motor name="left_middle_distal_joint" joint="left_middle_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  453      <motor name="left_ring_proximal_joint" joint="left_ring_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  454      <motor name="left_ring_distal_joint" joint="left_ring_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  455      <motor name="left_pinky_proximal_joint" joint="left_pinky_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  456      <motor name="left_pinky_distal_joint" joint="left_pinky_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  457      <motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  458      <motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  459      <motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  460      <motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  461      <motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  462      <motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  463      <motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  464      <motor name="right_thumb_metacarpal_joint" joint="right_thumb_metacarpal_joint" ctrlrange="-0.5 0.5" ctrllimited="true" />
  465      <motor name="right_thumb_proximal_joint" joint="right_thumb_proximal_joint" ctrlrange="-1.1 1.1" ctrllimited="true" />
  466      <motor name="right_thumb_distal_joint" joint="right_thumb_distal_joint" ctrlrange="-1.1 1.1" ctrllimited="true" />
  467      <motor name="right_index_proximal_joint" joint="right_index_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  468      <motor name="right_index_distal_joint" joint="right_index_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  469      <motor name="right_middle_proximal_joint" joint="right_middle_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  470      <motor name="right_middle_distal_joint" joint="right_middle_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  471      <motor name="right_ring_proximal_joint" joint="right_ring_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  472      <motor name="right_ring_distal_joint" joint="right_ring_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  473      <motor name="right_pinky_proximal_joint" joint="right_pinky_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  474      <motor name="right_pinky_distal_joint" joint="right_pinky_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" />
  475      <motor name="waist_pitch_joint" joint="waist_pitch_joint" ctrlrange="-138.0 138.0" ctrllimited="true" />
  476      <motor name="waist_roll_joint" joint="waist_roll_joint" ctrlrange="-144.0 144.0" ctrllimited="true" />
  477      <motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  478      <motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  479      <motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  480      <motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  481      <motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  482      <motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" />
  483      <motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" />
  484      <motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  485      <motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  486      <motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  487      <motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  488      <motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" />
  489      <motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" />
  490    </actuator>
  491    <sensor>
  492      <framepos name="position" objtype="site" noise="0.001" objname="imu" />
  493      <framequat name="orientation" objtype="site" noise="0.001" objname="imu" />
  494      <velocimeter name="linear-velocity" site="imu" noise="0.001" />
  495      <gyro name="angular-velocity" site="imu" noise="0.1" />
  496    </sensor>
  497  </mujoco>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;mujoco model="T2_31dof"&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |
| 2 | &lt;compiler angle="radian" meshdir="meshes/" autolimits="true" /&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 3 | &lt;option timestep="0.001" tolerance="1e-6" impratio="10" solver="Newton" /&gt; | Markup element | Defines or closes the option element. | Parsed by the owning manifest, model or markup loader. | option |
| 4 | &lt;default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 5 | &lt;default class="T2_31dof"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 6 | &lt;default class="visual"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 7 | &lt;geom group="1" type="mesh" density="0" contype="0" conaffinity="0" rgba="0.75294 0.75294 0.75294 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 8 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 9 | &lt;default class="collision"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 10 | &lt;geom group="3" contype="1" conaffinity="1" rgba="0.4549 0.7294 0.9569 0.9" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 11 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 12 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 13 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 14 | &lt;asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 15 | &lt;mesh name="trunk" file="trunk.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 16 | &lt;mesh name="head_yaw_link" file="head_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 17 | &lt;mesh name="head_pitch_link" file="head_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 18 | &lt;mesh name="head_pitch_link_collision" file="head_pitch_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 19 | &lt;mesh name="left_shoulder_pitch_link" file="left_shoulder_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 20 | &lt;mesh name="left_shoulder_roll_link" file="left_shoulder_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 21 | &lt;mesh name="left_elbow_pitch_link" file="left_elbow_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 22 | &lt;mesh name="left_elbow_yaw_link" file="left_elbow_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 23 | &lt;mesh name="left_wrist_pitch_link" file="left_wrist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 24 | &lt;mesh name="left_wrist_yaw_link" file="left_wrist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 25 | &lt;mesh name="left_wrist_roll_link" file="left_wrist_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 26 | &lt;mesh name="right_shoulder_pitch_link" file="right_shoulder_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 27 | &lt;mesh name="right_shoulder_roll_link" file="right_shoulder_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 28 | &lt;mesh name="right_elbow_pitch_link" file="right_elbow_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 29 | &lt;mesh name="right_elbow_yaw_link" file="right_elbow_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 30 | &lt;mesh name="right_wrist_pitch_link" file="right_wrist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 31 | &lt;mesh name="right_wrist_yaw_link" file="right_wrist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 32 | &lt;mesh name="right_wrist_roll_link" file="right_wrist_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 33 | &lt;mesh name="waist_pitch_link" file="waist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 34 | &lt;mesh name="waist_roll_link" file="waist_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 35 | &lt;mesh name="waist_yaw_link" file="waist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 36 | &lt;mesh name="waist_yaw_link_collision" file="waist_yaw_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 37 | &lt;mesh name="left_hip_pitch_link" file="left_hip_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 38 | &lt;mesh name="left_hip_roll_link" file="left_hip_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 39 | &lt;mesh name="left_hip_yaw_link" file="left_hip_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 40 | &lt;mesh name="left_knee_pitch_link" file="left_knee_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 41 | &lt;mesh name="left_ankle_pitch_link" file="left_ankle_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 42 | &lt;mesh name="left_ankle_roll_link" file="left_ankle_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 43 | &lt;mesh name="right_hip_pitch_link" file="right_hip_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 44 | &lt;mesh name="right_hip_roll_link" file="right_hip_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 45 | &lt;mesh name="right_hip_yaw_link" file="right_hip_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 46 | &lt;mesh name="right_knee_pitch_link" file="right_knee_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 47 | &lt;mesh name="right_ankle_pitch_link" file="right_ankle_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 48 | &lt;mesh name="right_ankle_roll_link" file="right_ankle_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 49 | &lt;mesh name="logo" file="logo.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 50 | &lt;mesh name="left_base_link" content_type="model/stl" file="left_base_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 51 | &lt;mesh name="left_base_visual_link" content_type="model/stl" file="left_base_visual_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 52 | &lt;mesh name="left_thumb_metacarpal_link" content_type="model/stl" file="left_thumb_metacarpal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 53 | &lt;mesh name="left_thumb_proximal_link" content_type="model/stl" file="left_thumb_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 54 | &lt;mesh name="left_thumb_proximal_visual_link" content_type="model/stl" file="left_thumb_proximal_visual_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 55 | &lt;mesh name="left_thumb_distal_link" content_type="model/stl" file="left_thumb_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 56 | &lt;mesh name="left_thumb_touch_link" content_type="model/stl" file="left_thumb_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 57 | &lt;mesh name="left_index_proximal_link" content_type="model/stl" file="left_index_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 58 | &lt;mesh name="left_index_distal_link" content_type="model/stl" file="left_index_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 59 | &lt;mesh name="left_index_touch_link" content_type="model/stl" file="left_index_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 60 | &lt;mesh name="left_middle_proximal_link" content_type="model/stl" file="left_middle_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 61 | &lt;mesh name="left_middle_distal_link" content_type="model/stl" file="left_middle_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 62 | &lt;mesh name="left_middle_touch_link" content_type="model/stl" file="left_middle_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 63 | &lt;mesh name="left_ring_proximal_link" content_type="model/stl" file="left_ring_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 64 | &lt;mesh name="left_ring_distal_link" content_type="model/stl" file="left_ring_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 65 | &lt;mesh name="left_ring_touch_link" content_type="model/stl" file="left_ring_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 66 | &lt;mesh name="left_pinky_proximal_link" content_type="model/stl" file="left_pinky_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 67 | &lt;mesh name="left_pinky_distal_link" content_type="model/stl" file="left_pinky_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 68 | &lt;mesh name="left_pinky_touch_link" content_type="model/stl" file="left_pinky_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 69 | &lt;mesh name="right_base_link" content_type="model/stl" file="right_base_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 70 | &lt;mesh name="right_base_visual_link" content_type="model/stl" file="right_base_visual_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 71 | &lt;mesh name="right_thumb_metacarpal_link" content_type="model/stl" file="right_thumb_metacarpal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 72 | &lt;mesh name="right_thumb_proximal_visual_link" content_type="model/stl" file="right_thumb_proximal_visual_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 73 | &lt;mesh name="right_thumb_proximal_link" content_type="model/stl" file="right_thumb_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 74 | &lt;mesh name="right_thumb_distal_link" content_type="model/stl" file="right_thumb_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 75 | &lt;mesh name="right_thumb_touch_link" content_type="model/stl" file="right_thumb_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 76 | &lt;mesh name="right_index_proximal_link" content_type="model/stl" file="right_index_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 77 | &lt;mesh name="right_index_distal_link" content_type="model/stl" file="right_index_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 78 | &lt;mesh name="right_index_touch_link" content_type="model/stl" file="right_index_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 79 | &lt;mesh name="right_middle_proximal_link" content_type="model/stl" file="right_middle_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 80 | &lt;mesh name="right_middle_distal_link" content_type="model/stl" file="right_middle_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 81 | &lt;mesh name="right_middle_touch_link" content_type="model/stl" file="right_middle_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 82 | &lt;mesh name="right_ring_proximal_link" content_type="model/stl" file="right_ring_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 83 | &lt;mesh name="right_ring_distal_link" content_type="model/stl" file="right_ring_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 84 | &lt;mesh name="right_ring_touch_link" content_type="model/stl" file="right_ring_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 85 | &lt;mesh name="right_pinky_proximal_link" content_type="model/stl" file="right_pinky_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 86 | &lt;mesh name="right_pinky_distal_link" content_type="model/stl" file="right_pinky_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 87 | &lt;mesh name="right_pinky_touch_link" content_type="model/stl" file="right_pinky_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 88 | &lt;texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 89 | &lt;texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 90 | &lt;material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" /&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 91 | &lt;/asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 92 | &lt;worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 93 | &lt;light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 94 | &lt;geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 95 | &lt;body name="trunk" pos="0 0 0.979"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 96 | &lt;inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 97 | &lt;site name="imu" size="0.01" pos="0.0 0.0 0.0" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 98 | &lt;joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 99 | &lt;geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 100 | &lt;geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 101 | &lt;geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 102 | &lt;body name="head_yaw_link" pos="0.0537 0 0.2174"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 103 | &lt;inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 104 | &lt;joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 105 | &lt;geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 106 | &lt;body name="head_pitch_link" pos="0 0 0.08506"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 107 | &lt;inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 108 | &lt;joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 109 | &lt;geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 110 | &lt;geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 111 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 112 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 113 | &lt;body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 114 | &lt;inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 115 | &lt;joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 116 | &lt;geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 117 | &lt;body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 118 | &lt;inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 119 | &lt;joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 120 | &lt;geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 121 | &lt;body name="left_elbow_pitch_link" pos="0.00662 0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 122 | &lt;inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 123 | &lt;joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 124 | &lt;geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 125 | &lt;geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 126 | &lt;body name="left_elbow_yaw_link" pos="0.0059 0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 127 | &lt;inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 128 | &lt;joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 129 | &lt;geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 130 | &lt;geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 131 | &lt;body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 132 | &lt;inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 133 | &lt;joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 134 | &lt;geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 135 | &lt;geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 136 | &lt;body name="left_wrist_yaw_link" pos="0 0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 137 | &lt;inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 138 | &lt;joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 139 | &lt;geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 140 | &lt;body name="left_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 141 | &lt;inertial pos="-0.000472847 0.0552271 0.0383774" quat="0.518289 -0.232423 0.220653 0.792886" mass="0.394254" diaginertia="0.000767853 0.00070188 0.000209422" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 142 | &lt;joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 143 | &lt;geom class="visual" mesh="left_wrist_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 144 | &lt;geom class="visual" pos="0 0.07 0" quat="0.499998 -0.5 0.5 0.500002" mesh="left_base_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 145 | &lt;geom class="visual" pos="0 0.07 0" quat="0.499998 -0.5 0.5 0.500002" mesh="left_base_visual_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 146 | &lt;geom name="left_wrist_roll_link_collision" class="collision" type="mesh" pos="0 0.07 0" quat="0.499998 -0.5 0.5 0.500002" mesh="left_base_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 147 | &lt;body name="left_thumb_metacarpal_link" pos="0.0189999 0.0978251 -0.00450007" quat="0.45632 -0.456322 0.540158 0.54016"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 148 | &lt;inertial pos="1.52304e-05 -0.0070724 -0.0042084" quat="0.882814 0.0586739 -0.0302438 0.465061" mass="0.01" diaginertia="1.66114e-07 1.56005e-07 4.93864e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 149 | &lt;joint name="left_thumb_metacarpal_joint" pos="0 0 0" axis="0 0 1" range="0 1.57" actuatorfrcrange="-0.5 0.5" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 150 | &lt;geom class="visual" mesh="left_thumb_metacarpal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 151 | &lt;geom name="left_thumb_metacarpal_link_collision" class="collision" type="mesh" mesh="left_thumb_metacarpal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 152 | &lt;body name="left_thumb_proximal_link" pos="0 -0.014227 0" quat="0.986557 -0.0765206 0.124804 -0.0726253"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 153 | &lt;inertial pos="-3.69149e-07 -0.0277016 -0.00202668" quat="0.503512 0.49651 -0.496419 0.50351" mass="0.05" diaginertia="2.56296e-06 2.40451e-06 5.11892e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 154 | &lt;joint name="left_thumb_proximal_joint" pos="0 0 0" axis="-1 0 0" range="0 1.03" actuatorfrcrange="-1.1 1.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 155 | &lt;geom class="visual" mesh="left_thumb_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 156 | &lt;geom class="visual" mesh="left_thumb_proximal_visual_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 157 | &lt;geom name="left_thumb_proximal_link_collision" class="collision" type="mesh" mesh="left_thumb_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 158 | &lt;body name="left_thumb_distal_link" pos="0 -0.052 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 159 | &lt;inertial pos="0.00230662 -0.0109516 -0.00123487" quat="-0.154022 0.817907 0.119609 0.541294" mass="0.012" diaginertia="8.71937e-07 6.92661e-07 3.43083e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 160 | &lt;joint name="left_thumb_distal_joint" pos="0 0 0" axis="-1 0 0" range="0 1.03" actuatorfrcrange="-1.1 1.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 161 | &lt;geom class="visual" mesh="left_thumb_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 162 | &lt;geom name="left_thumb_distal_link_collision" class="collision" type="mesh" mesh="left_thumb_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 163 | &lt;geom class="visual" pos="0 -0.013836 0.0076686" quat="0.99618 0.0873286 0 0" mesh="left_thumb_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 164 | &lt;geom name="left_thumb_distal_link_collision_1" class="collision" type="mesh" pos="0 -0.013836 0.0076686" quat="0.99618 0.0873286 0 0" mesh="left_thumb_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 165 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 166 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 167 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 168 | &lt;body name="left_index_proximal_link" pos="0.0295777 0.150876 0.00213479" quat="0.44189 -0.467977 0.602536 0.471892"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 169 | &lt;inertial pos="-0.00223539 -3.80545e-06 0.0176439" quat="0.999799 -0.000616966 0.0200059 -0.000754874" mass="0.009" diaginertia="2.52119e-07 2.36343e-07 9.27846e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 170 | &lt;joint name="left_index_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 171 | &lt;geom class="visual" mesh="left_index_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 172 | &lt;geom name="left_index_proximal_link_collision" class="collision" type="mesh" mesh="left_index_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 173 | &lt;body name="left_index_distal_link" pos="0 0 0.032"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 174 | &lt;inertial pos="0.00317525 5.29762e-08 0.0169679" quat="0.706084 0.0380162 0.0380125 0.706084" mass="0.011" diaginertia="7.45606e-07 7.31321e-07 8.7596e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 175 | &lt;joint name="left_index_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 176 | &lt;geom class="visual" mesh="left_index_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 177 | &lt;geom name="left_index_distal_link_collision" class="collision" type="mesh" mesh="left_index_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 178 | &lt;geom class="visual" pos="0.014497 0 0.023303" quat="0.971859 0 0.235565 0" mesh="left_index_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 179 | &lt;geom name="left_index_distal_link_collision_1" class="collision" type="mesh" pos="0.014497 0 0.023303" quat="0.971859 0 0.235565 0" mesh="left_index_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 180 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 181 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 182 | &lt;body name="left_middle_proximal_link" pos="0.0100607 0.154993 0.00459346" quat="0.456079 -0.513164 0.558124 0.465996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 183 | &lt;inertial pos="-0.00222419 -3.61991e-06 0.020305" quat="0.999816 -0.000555887 0.019164 -0.000888931" mass="0.009" diaginertia="3.6726e-07 3.52522e-07 1.11867e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 184 | &lt;joint name="left_middle_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 185 | &lt;geom class="visual" mesh="left_middle_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 186 | &lt;geom name="left_middle_proximal_link_collision" class="collision" type="mesh" mesh="left_middle_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 187 | &lt;body name="left_middle_distal_link" pos="0 0 0.037" quat="0.997999 0 0.0632278 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 188 | &lt;inertial pos="0.00140097 -2.38806e-08 0.0199686" quat="0.707156 0.00218065 0.00218097 0.707051" mass="0.011" diaginertia="1.04502e-06 1.02556e-06 1.1198e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 189 | &lt;joint name="left_middle_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 190 | &lt;geom class="visual" mesh="left_middle_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 191 | &lt;geom name="left_middle_distal_link_collision" class="collision" type="mesh" mesh="left_middle_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 192 | &lt;geom class="visual" pos="0.012493 0 0.028393" quat="0.984807 0 0.17365 0" mesh="left_middle_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 193 | &lt;geom name="left_middle_distal_link_collision_1" class="collision" type="mesh" pos="0.012493 0 0.028393" quat="0.984807 0 0.17365 0" mesh="left_middle_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 194 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 195 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 196 | &lt;body name="left_ring_proximal_link" pos="-0.0100263 0.153982 0.00468774" quat="0.466272 -0.557876 0.512909 0.456387"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 197 | &lt;inertial pos="-0.00234461 -5.32058e-06 0.0191786" quat="0.999832 -0.00064229 0.0183097 -0.000744974" mass="0.009" diaginertia="3.14467e-07 2.97624e-07 1.01836e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 198 | &lt;joint name="left_ring_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 199 | &lt;geom class="visual" mesh="left_ring_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 200 | &lt;geom name="left_ring_proximal_link_collision" class="collision" type="mesh" mesh="left_ring_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 201 | &lt;body name="left_ring_distal_link" pos="0 0 0.035" quat="0.997999 0 0.0632278 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 202 | &lt;inertial pos="0.00129034 4.53539e-08 0.0194548" quat="0.707085 0.0014799 0.00147981 0.707126" mass="0.011" diaginertia="9.89389e-07 9.71389e-07 1.04668e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 203 | &lt;joint name="left_ring_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 204 | &lt;geom class="visual" mesh="left_ring_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 205 | &lt;geom name="left_ring_distal_link_collision" class="collision" type="mesh" mesh="left_ring_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 206 | &lt;geom class="visual" pos="0.012028 0 0.027796" quat="0.984807 0 0.17365 0" mesh="left_ring_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 207 | &lt;geom name="left_ring_distal_link_collision_1" class="collision" type="mesh" pos="0.012028 0 0.027796" quat="0.984807 0 0.17365 0" mesh="left_ring_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 208 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 209 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 210 | &lt;body name="left_pinky_proximal_link" pos="-0.0293563 0.148694 0.00237341" quat="0.472481 -0.601976 0.467376 0.442658"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 211 | &lt;inertial pos="-0.00213267 -7.0226e-06 0.016068" quat="0.999803 -0.000517111 0.0198307 -0.000287779" mass="0.009" diaginertia="1.97736e-07 1.82023e-07 8.19937e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 212 | &lt;joint name="left_pinky_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 213 | &lt;geom class="visual" mesh="left_pinky_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 214 | &lt;geom name="left_pinky_proximal_link_collision" class="collision" type="mesh" mesh="left_pinky_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 215 | &lt;body name="left_pinky_distal_link" pos="0 0 0.029"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 216 | &lt;inertial pos="0.00314664 -1.39005e-07 0.0154188" quat="0.705138 0.0527333 0.0527275 0.705138" mass="0.011" diaginertia="5.74708e-07 5.71908e-07 7.15109e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 217 | &lt;joint name="left_pinky_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 218 | &lt;geom class="visual" mesh="left_pinky_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 219 | &lt;geom name="left_pinky_distal_link_collision" class="collision" type="mesh" mesh="left_pinky_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 220 | &lt;geom class="visual" pos="0.01401 0 0.021124" quat="0.971859 0 0.235565 0" mesh="left_pinky_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 221 | &lt;geom name="left_pinky_distal_link_collision_1" class="collision" type="mesh" pos="0.01401 0 0.021124" quat="0.971859 0 0.235565 0" mesh="left_pinky_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 222 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 223 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 224 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 225 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 226 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 227 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 228 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 229 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 230 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 231 | &lt;body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 232 | &lt;inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 233 | &lt;joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 234 | &lt;geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 235 | &lt;body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 236 | &lt;inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 237 | &lt;joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 238 | &lt;geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 239 | &lt;body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 240 | &lt;inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 241 | &lt;joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 242 | &lt;geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 243 | &lt;geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 244 | &lt;body name="right_elbow_yaw_link" pos="0.0059 -0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 245 | &lt;inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 246 | &lt;joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 247 | &lt;geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 248 | &lt;geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 249 | &lt;body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 250 | &lt;inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 251 | &lt;joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 252 | &lt;geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 253 | &lt;geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 254 | &lt;body name="right_wrist_yaw_link" pos="0 -0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 255 | &lt;inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 256 | &lt;joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 257 | &lt;geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 258 | &lt;body name="right_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 259 | &lt;inertial pos="-0.000466032 -0.0552384 0.0383435" quat="0.792725 0.220921 -0.232584 0.518349" mass="0.394254" diaginertia="0.000767336 0.000701344 0.00020939" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 260 | &lt;joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 261 | &lt;geom class="visual" mesh="right_wrist_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 262 | &lt;geom class="visual" pos="0 -0.07 0" quat="0.499998 0.5 0.5 -0.500002" mesh="right_base_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 263 | &lt;geom class="visual" pos="0 -0.07 0" quat="0.499998 0.5 0.5 -0.500002" mesh="right_base_visual_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 264 | &lt;geom name="right_wrist_roll_link_collision" class="collision" type="mesh" pos="0 -0.07 0" quat="0.499998 0.5 0.5 -0.500002" mesh="right_base_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 265 | &lt;body name="right_thumb_metacarpal_link" pos="0.0198669 -0.0978251 -0.00561907" quat="0.45632 0.456322 0.540158 -0.54016"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 266 | &lt;inertial pos="1.51106e-05 0.00707243 -0.00420847" quat="0.465075 -0.0302438 0.0586743 0.882807" mass="0.01" diaginertia="1.66115e-07 1.56006e-07 4.9387e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 267 | &lt;joint name="right_thumb_metacarpal_joint" pos="0 0 0" axis="0 0 -1" range="0 1.57" actuatorfrcrange="-0.5 0.5" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 268 | &lt;geom class="visual" mesh="right_thumb_metacarpal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 269 | &lt;geom name="right_thumb_metacarpal_link_collision" class="collision" type="mesh" mesh="right_thumb_metacarpal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 270 | &lt;body name="right_thumb_proximal_link" pos="0 0.014227 0" quat="0.986557 0.0765206 0.124804 0.0726253"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 271 | &lt;inertial pos="-4.6972e-07 0.0277015 -0.00202656" quat="0.496496 0.503512 -0.503514 0.496429" mass="0.05" diaginertia="2.56295e-06 2.40452e-06 5.11916e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 272 | &lt;joint name="right_thumb_proximal_joint" pos="0 0 0" axis="1 0 0" range="0 1.03" actuatorfrcrange="-1.1 1.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 273 | &lt;geom class="visual" mesh="right_thumb_proximal_visual_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 274 | &lt;geom name="right_thumb_proximal_link_collision" class="collision" type="mesh" mesh="right_thumb_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 275 | &lt;body name="right_thumb_distal_link" pos="0 0.052 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 276 | &lt;inertial pos="-0.00229861 0.00826353 -0.00122274" quat="0.507739 0.321773 -0.717314 0.352313" mass="0.012" diaginertia="1.5641e-06 1.44108e-06 2.79429e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 277 | &lt;joint name="right_thumb_distal_joint" pos="0 0 0" axis="1 0 0" range="0 1.03" actuatorfrcrange="-1.1 1.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 278 | &lt;geom class="visual" mesh="right_thumb_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 279 | &lt;geom name="right_thumb_distal_link_collision" class="collision" type="mesh" mesh="right_thumb_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 280 | &lt;geom class="visual" pos="0 0.0137928 0.0076766" quat="0.999443 -0.033369 0 0" mesh="right_thumb_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 281 | &lt;geom name="right_thumb_distal_link_collision_1" class="collision" type="mesh" pos="0 0.0137928 0.0076766" quat="0.999443 -0.033369 0 0" mesh="right_thumb_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 282 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 283 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 284 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 285 | &lt;body name="right_index_proximal_link" pos="0.0295677 -0.150876 0.00211799" quat="0.44189 0.467977 0.602536 -0.471892"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 286 | &lt;inertial pos="-0.00223495 3.15875e-06 0.0176402" quat="0.9998 0.000578854 0.0200071 0.00015863" mass="0.009" diaginertia="2.52201e-07 2.36436e-07 9.27798e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 287 | &lt;joint name="right_index_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 288 | &lt;geom class="visual" mesh="right_index_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 289 | &lt;geom name="right_index_proximal_link_collision" class="collision" type="mesh" mesh="right_index_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 290 | &lt;body name="right_index_distal_link" pos="0 0 0.032"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 291 | &lt;inertial pos="0.0060876 -0.0025871 0.0119976" quat="0.432161 0.781 0.433372 0.124357" mass="0.011" diaginertia="1.3275e-06 1.06042e-06 3.35326e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 292 | &lt;joint name="right_index_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 293 | &lt;geom class="visual" mesh="right_index_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 294 | &lt;geom name="right_index_distal_link_collision" class="collision" type="mesh" mesh="right_index_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 295 | &lt;geom class="visual" pos="0.014497 0 0.023303" quat="0.6361 0.734769 0.154182 -0.178098" mesh="right_index_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 296 | &lt;geom name="right_index_distal_link_collision_1" class="collision" type="mesh" pos="0.014497 0 0.023303" quat="0.6361 0.734769 0.154182 -0.178098" mesh="right_index_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 297 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 298 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 299 | &lt;body name="right_middle_proximal_link" pos="0.0100507 -0.154993 0.00457666" quat="0.456079 0.513164 0.558124 -0.465996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 300 | &lt;inertial pos="-0.00222511 5.25632e-06 0.0203008" quat="0.999816 0.00054813 0.0191911 0.000563992" mass="0.009" diaginertia="3.67373e-07 3.52646e-07 1.11857e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 301 | &lt;joint name="right_middle_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 302 | &lt;geom class="visual" mesh="right_middle_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 303 | &lt;geom name="right_middle_proximal_link_collision" class="collision" type="mesh" mesh="right_middle_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 304 | &lt;body name="right_middle_distal_link" pos="0 0 0.037"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 305 | &lt;inertial pos="0.00383673 -2.75379e-08 0.0195634" quat="0.705794 0.043657 0.0436614 0.705722" mass="0.011" diaginertia="1.02484e-06 1.00137e-06 1.15978e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 306 | &lt;joint name="right_middle_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 307 | &lt;geom class="visual" mesh="right_middle_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 308 | &lt;geom name="right_middle_distal_link_collision" class="collision" type="mesh" mesh="right_middle_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 309 | &lt;geom class="visual" pos="0.0159759 0 0.0265894" quat="0.971858 0 0.235566 0" mesh="right_middle_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 310 | &lt;geom name="right_middle_distal_link_collision_1" class="collision" type="mesh" pos="0.0159759 0 0.0265894" quat="0.971858 0 0.235566 0" mesh="right_middle_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 311 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 312 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 313 | &lt;body name="right_ring_proximal_link" pos="-0.0100373 -0.153982 0.00467094" quat="0.466272 0.557876 0.512909 -0.456387"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 314 | &lt;inertial pos="-0.00234495 5.87955e-06 0.0191774" quat="0.999831 0.000632097 0.0183324 0.000717657" mass="0.009" diaginertia="3.14463e-07 2.97613e-07 1.01829e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 315 | &lt;joint name="right_ring_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 316 | &lt;geom class="visual" mesh="right_ring_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 317 | &lt;geom name="right_ring_proximal_link_collision" class="collision" type="mesh" mesh="right_ring_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 318 | &lt;body name="right_ring_distal_link" pos="0 0 0.035"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 319 | &lt;inertial pos="0.0036609 5.57858e-08 0.0190714" quat="0.705818 0.0426796 0.0426796 0.705818" mass="0.011" diaginertia="9.70588e-07 9.48747e-07 1.08509e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 320 | &lt;joint name="right_ring_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 321 | &lt;geom class="visual" mesh="right_ring_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 322 | &lt;geom name="right_ring_distal_link_collision" class="collision" type="mesh" mesh="right_ring_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 323 | &lt;geom class="visual" pos="0.0154392 0 0.0260561" quat="0.971858 0 0.235566 0" mesh="right_ring_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 324 | &lt;geom name="right_ring_distal_link_collision_1" class="collision" type="mesh" pos="0.0154392 0 0.0260561" quat="0.971858 0 0.235566 0" mesh="right_ring_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 325 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 326 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 327 | &lt;body name="right_pinky_proximal_link" pos="-0.0293663 -0.148694 0.00235671" quat="0.472481 0.601976 0.467376 -0.442658"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 328 | &lt;inertial pos="-0.00213212 7.75039e-06 0.0160672" quat="0.999803 0.000555178 0.0198191 0.000562874" mass="0.009" diaginertia="1.97745e-07 1.82023e-07 8.19805e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 329 | &lt;joint name="right_pinky_proximal_joint" pos="0 0 0" axis="0 1 0" range="0 1.41" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 330 | &lt;geom class="visual" mesh="right_pinky_proximal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 331 | &lt;geom name="right_pinky_proximal_link_collision" class="collision" type="mesh" mesh="right_pinky_proximal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 332 | &lt;body name="right_pinky_distal_link" pos="0 0 0.029"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 333 | &lt;inertial pos="0.00314681 -1.62934e-07 0.0154194" quat="0.705138 0.0527383 0.0527295 0.705137" mass="0.011" diaginertia="5.74716e-07 5.71914e-07 7.1515e-08" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 334 | &lt;joint name="right_pinky_distal_joint" pos="0 0 0" axis="0 1 0" range="0 1.63" actuatorfrcrange="-2 2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 335 | &lt;geom class="visual" mesh="right_pinky_distal_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 336 | &lt;geom name="right_pinky_distal_link_collision" class="collision" type="mesh" mesh="right_pinky_distal_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 337 | &lt;geom class="visual" pos="0.01401 0 0.021124" quat="0.971859 0 0.235565 0" mesh="right_pinky_touch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 338 | &lt;geom name="right_pinky_distal_link_collision_1" class="collision" type="mesh" pos="0.01401 0 0.021124" quat="0.971859 0 0.235565 0" mesh="right_pinky_touch_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 339 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 340 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 341 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 342 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 343 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 344 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 345 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 346 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 347 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 348 | &lt;body name="waist_pitch_link" pos="0.0583 0 -0.0745"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 349 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 350 | &lt;joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" actuatorfrcrange="-138 138" armature="0.039514279799999996" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 351 | &lt;geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 352 | &lt;body name="waist_roll_link" pos="0.0027 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 353 | &lt;inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 354 | &lt;joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" actuatorfrcrange="-144 144" armature="0.0524116653" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 355 | &lt;geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 356 | &lt;body name="waist_yaw_link" pos="0 0 -0.0832"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 357 | &lt;inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 358 | &lt;joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 359 | &lt;geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 360 | &lt;geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 361 | &lt;body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 362 | &lt;inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 363 | &lt;joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 364 | &lt;geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 365 | &lt;geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 366 | &lt;body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 367 | &lt;inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 368 | &lt;joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 369 | &lt;geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 370 | &lt;geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 371 | &lt;body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 372 | &lt;inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 373 | &lt;joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 374 | &lt;geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 375 | &lt;geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 376 | &lt;body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 377 | &lt;inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 378 | &lt;joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 379 | &lt;geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 380 | &lt;geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 381 | &lt;body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 382 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 383 | &lt;joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 384 | &lt;geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 385 | &lt;body name="left_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 386 | &lt;inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 387 | &lt;joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 388 | &lt;geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 389 | &lt;geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 390 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 391 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 392 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 393 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 394 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 395 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 396 | &lt;body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 397 | &lt;inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 398 | &lt;joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 399 | &lt;geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 400 | &lt;geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 401 | &lt;body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 402 | &lt;inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 403 | &lt;joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 404 | &lt;geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 405 | &lt;geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 406 | &lt;body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 407 | &lt;inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 408 | &lt;joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 409 | &lt;geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 410 | &lt;geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 411 | &lt;body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 412 | &lt;inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 413 | &lt;joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 414 | &lt;geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 415 | &lt;geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 416 | &lt;body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 417 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 418 | &lt;joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 419 | &lt;geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 420 | &lt;body name="right_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 421 | &lt;inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 422 | &lt;joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 423 | &lt;geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 424 | &lt;geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 425 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 426 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 427 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 428 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 429 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 430 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 431 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 432 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 433 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 434 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 435 | &lt;/worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 436 | &lt;actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 437 | &lt;motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 438 | &lt;motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 439 | &lt;motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 440 | &lt;motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 441 | &lt;motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 442 | &lt;motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 443 | &lt;motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 444 | &lt;motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 445 | &lt;motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 446 | &lt;motor name="left_thumb_metacarpal_joint" joint="left_thumb_metacarpal_joint" ctrlrange="-0.5 0.5" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 447 | &lt;motor name="left_thumb_proximal_joint" joint="left_thumb_proximal_joint" ctrlrange="-1.1 1.1" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 448 | &lt;motor name="left_thumb_distal_joint" joint="left_thumb_distal_joint" ctrlrange="-1.1 1.1" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 449 | &lt;motor name="left_index_proximal_joint" joint="left_index_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 450 | &lt;motor name="left_index_distal_joint" joint="left_index_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 451 | &lt;motor name="left_middle_proximal_joint" joint="left_middle_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 452 | &lt;motor name="left_middle_distal_joint" joint="left_middle_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 453 | &lt;motor name="left_ring_proximal_joint" joint="left_ring_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 454 | &lt;motor name="left_ring_distal_joint" joint="left_ring_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 455 | &lt;motor name="left_pinky_proximal_joint" joint="left_pinky_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 456 | &lt;motor name="left_pinky_distal_joint" joint="left_pinky_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 457 | &lt;motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 458 | &lt;motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 459 | &lt;motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 460 | &lt;motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 461 | &lt;motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 462 | &lt;motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 463 | &lt;motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 464 | &lt;motor name="right_thumb_metacarpal_joint" joint="right_thumb_metacarpal_joint" ctrlrange="-0.5 0.5" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 465 | &lt;motor name="right_thumb_proximal_joint" joint="right_thumb_proximal_joint" ctrlrange="-1.1 1.1" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 466 | &lt;motor name="right_thumb_distal_joint" joint="right_thumb_distal_joint" ctrlrange="-1.1 1.1" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 467 | &lt;motor name="right_index_proximal_joint" joint="right_index_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 468 | &lt;motor name="right_index_distal_joint" joint="right_index_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 469 | &lt;motor name="right_middle_proximal_joint" joint="right_middle_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 470 | &lt;motor name="right_middle_distal_joint" joint="right_middle_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 471 | &lt;motor name="right_ring_proximal_joint" joint="right_ring_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 472 | &lt;motor name="right_ring_distal_joint" joint="right_ring_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 473 | &lt;motor name="right_pinky_proximal_joint" joint="right_pinky_proximal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 474 | &lt;motor name="right_pinky_distal_joint" joint="right_pinky_distal_joint" ctrlrange="-2.0 2.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 475 | &lt;motor name="waist_pitch_joint" joint="waist_pitch_joint" ctrlrange="-138.0 138.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 476 | &lt;motor name="waist_roll_joint" joint="waist_roll_joint" ctrlrange="-144.0 144.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 477 | &lt;motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 478 | &lt;motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 479 | &lt;motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 480 | &lt;motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 481 | &lt;motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 482 | &lt;motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 483 | &lt;motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 484 | &lt;motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 485 | &lt;motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 486 | &lt;motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 487 | &lt;motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 488 | &lt;motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 489 | &lt;motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 490 | &lt;/actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 491 | &lt;sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 492 | &lt;framepos name="position" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framepos element. | Parsed by the owning manifest, model or markup loader. | framepos |
| 493 | &lt;framequat name="orientation" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framequat element. | Parsed by the owning manifest, model or markup loader. | framequat |
| 494 | &lt;velocimeter name="linear-velocity" site="imu" noise="0.001" /&gt; | Markup element | Defines or closes the velocimeter element. | Parsed by the owning manifest, model or markup loader. | velocimeter |
| 495 | &lt;gyro name="angular-velocity" site="imu" noise="0.1" /&gt; | Markup element | Defines or closes the gyro element. | Parsed by the owning manifest, model or markup loader. | gyro |
| 496 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 497 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |

