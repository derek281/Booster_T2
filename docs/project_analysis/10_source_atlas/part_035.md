# Source atlas · Part 35

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_034.md) · [Next part](part_036.md)

<a id="f-5e2f53ed665779"></a>

#### 10.227 Booster_T2/assets/booster_assets/robots/T2/T2_31dof_YSgripper/T2_31dof_YSgripper.xml

- Package and format — · xml · mode depends on caller. 416 lines.
- Role T2 31dof YSgripper — Robot descriptions, meshes and simulation assets.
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
   50      <mesh name="left_gripper_base" content_type="model/stl" file="left_gripper_base.STL" />
   51      <mesh name="left_right_link_base" content_type="model/stl" file="left_right_link_base.STL" />
   52      <mesh name="left_right_driving_link" content_type="model/stl" file="left_right_driving_link.STL" />
   53      <mesh name="left_right_finger" content_type="model/stl" file="left_right_finger.STL" />
   54      <mesh name="left_right_finger_force_sensor" content_type="model/stl" file="left_right_finger_force_sensor.STL" />
   55      <mesh name="left_left_link_base" content_type="model/stl" file="left_left_link_base.STL" />
   56      <mesh name="left_left_driving_link" content_type="model/stl" file="left_left_driving_link.STL" />
   57      <mesh name="left_left_finger" content_type="model/stl" file="left_left_finger.STL" />
   58      <mesh name="left_left_finger_force_sensor" content_type="model/stl" file="left_left_finger_force_sensor.STL" />
   59      <mesh name="left_right_follower_base" content_type="model/stl" file="left_right_follower_base.STL" />
   60      <mesh name="left_right_follower_link" content_type="model/stl" file="left_right_follower_link.STL" />
   61      <mesh name="left_left_follower_base" content_type="model/stl" file="left_left_follower_base.STL" />
   62      <mesh name="left_left_follower_link" content_type="model/stl" file="left_left_follower_link.STL" />
   63      <mesh name="right_gripper_base" content_type="model/stl" file="right_gripper_base.STL" />
   64      <mesh name="right_right_link_base" content_type="model/stl" file="right_right_link_base.STL" />
   65      <mesh name="right_right_driving_link" content_type="model/stl" file="right_right_driving_link.STL" />
   66      <mesh name="right_right_finger" content_type="model/stl" file="right_right_finger.STL" />
   67      <mesh name="right_right_finger_force_sensor" content_type="model/stl" file="right_right_finger_force_sensor.STL" />
   68      <mesh name="right_left_link_base" content_type="model/stl" file="right_left_link_base.STL" />
   69      <mesh name="right_left_driving_link" content_type="model/stl" file="right_left_driving_link.STL" />
   70      <mesh name="right_left_finger" content_type="model/stl" file="right_left_finger.STL" />
   71      <mesh name="right_left_finger_force_sensor" content_type="model/stl" file="right_left_finger_force_sensor.STL" />
   72      <mesh name="right_right_follower_base" content_type="model/stl" file="right_right_follower_base.STL" />
   73      <mesh name="right_right_follower_link" content_type="model/stl" file="right_right_follower_link.STL" />
   74      <mesh name="right_left_follower_base" content_type="model/stl" file="right_left_follower_base.STL" />
   75      <mesh name="right_left_follower_link" content_type="model/stl" file="right_left_follower_link.STL" />
   76      <texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" />
   77      <texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" />
   78      <material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" />
   79    </asset>
   80    <worldbody>
   81      <light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" />
   82      <geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" />
   83      <body name="trunk" pos="0 0 0.979">
   84        <inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" />
   85        <site name="imu" size="0.01" pos="0.0 0.0 0.0" />
   86        <joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" />
   87        <geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" />
   88        <geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" />
   89        <geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" />
   90        <body name="head_yaw_link" pos="0.0537 0 0.2174">
   91          <inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" />
   92          <joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" />
   93          <geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" />
   94          <body name="head_pitch_link" pos="0 0 0.08506">
   95            <inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" />
   96            <joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" />
   97            <geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" />
   98            <geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" />
   99          </body>
  100        </body>
  101        <body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0">
  102          <inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
  103          <joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
  104          <geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
  105          <body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0">
  106            <inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
  107            <joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
  108            <geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
  109            <body name="left_elbow_pitch_link" pos="0.00662 0.1084 0">
  110              <inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
  111              <joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
  112              <geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
  113              <geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" />
  114              <body name="left_elbow_yaw_link" pos="0.0059 0.109 0">
  115                <inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
  116                <joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" />
  117                <geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
  118                <geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
  119                <body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0">
  120                  <inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
  121                  <joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
  122                  <geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
  123                  <geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  124                  <body name="left_wrist_yaw_link" pos="0 0.118 0">
  125                    <inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  126                    <joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" />
  127                    <geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  128                    <body name="left_wrist_roll_link">
  129                      <inertial pos="0.00239333 0.0515662 0.0346636" quat="0.961499 -0.2673 -0.0462573 -0.0439438" mass="0.372759" diaginertia="0.000875986 0.000776343 0.000360496" />
  130                      <joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" />
  131                      <geom class="visual" mesh="left_wrist_roll_link" rgba="0.847 0.847 0.847 1" />
  132                      <geom class="visual" pos="0 0.065 0" quat="-2.59734e-06 2.59735e-06 0.707105 0.707108" mesh="left_gripper_base" rgba="0.2078 0.2078 0.2078 1" />
  133                      <geom name="left_wrist_roll_link_collision" class="collision" type="mesh" pos="0 0.065 0" quat="-2.59734e-06 2.59735e-06 0.707105 0.707108" mesh="left_gripper_base" />
  134                      <geom class="visual" pos="-0.0124997 0.172 0.0385005" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_right_link_base" rgba="0.2078 0.2078 0.2078 1" />
  135                      <geom name="left_wrist_roll_link_collision_1" class="collision" type="mesh" pos="-0.0124997 0.172 0.0385005" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_right_link_base" />
  136                      <geom class="visual" pos="-0.0125003 0.172 -0.0384995" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_left_link_base" rgba="0.2078 0.2078 0.2078 1" />
  137                      <geom name="left_wrist_roll_link_collision_2" class="collision" type="mesh" pos="-0.0125003 0.172 -0.0384995" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_left_link_base" />
  138                      <geom class="visual" pos="-0.0124996 0.17 0.0495005" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_right_follower_base" rgba="0.2078 0.2078 0.2078 1" />
  139                      <geom name="left_wrist_roll_link_collision_3" class="collision" type="mesh" pos="-0.0124996 0.17 0.0495005" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_right_follower_base" />
  140                      <geom class="visual" pos="-0.0125004 0.17 -0.0494995" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_left_follower_base" rgba="0.2078 0.2078 0.2078 1" />
  141                      <geom name="left_wrist_roll_link_collision_4" class="collision" type="mesh" pos="-0.0125004 0.17 -0.0494995" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_left_follower_base" />
  142                      <body name="left_right_driving_link" pos="-0.0124997 0.172 0.0385005" quat="0.499596 0.500402 0.500402 0.4996">
  143                        <inertial pos="0.0161465 0.00900458 0.0121998" quat="0.346071 0.346071 0.616632 0.616632" mass="0.0154359" diaginertia="2.09361e-06 1.70818e-06 4.77514e-07" />
  144                        <joint name="left_gripper_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" />
  145                        <geom class="visual" mesh="left_right_driving_link" rgba="0.2078 0.2078 0.2078 1" />
  146                        <geom name="left_right_driving_link_collision" class="collision" type="mesh" mesh="left_right_driving_link" />
  147                        <body name="left_right_finger" pos="0.035855 0.021873 0.0035">
  148                          <inertial pos="0.0185222 0.00367227 0.0133983" quat="0.530121 0.52821 0.644076 0.15853" mass="0.0236957" diaginertia="7.20082e-06 5.68488e-06 2.33004e-06" />
  149                          <joint name="left_right_finger_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" />
  150                          <geom class="visual" mesh="left_right_finger" rgba="0.2078 0.2078 0.2078 1" />
  151                          <geom name="left_right_finger_collision" class="collision" type="mesh" mesh="left_right_finger" />
  152                          <geom class="visual" pos="0.024225 -0.0145 0.009" quat="0.707105 -0.707108 0 0" mesh="left_right_finger_force_sensor" rgba="0.2078 0.2078 0.2078 1" />
  153                          <geom name="left_right_finger_collision_1" class="collision" type="mesh" pos="0.024225 -0.0145 0.009" quat="0.707105 -0.707108 0 0" mesh="left_right_finger_force_sensor" />
  154                        </body>
  155                      </body>
  156                      <body name="left_left_driving_link" pos="-0.0125003 0.172 -0.0384995" quat="0.499596 0.500402 0.500402 0.4996">
  157                        <inertial pos="0.015303 -0.00845385 0.012301" quat="0.616632 0.616632 0.346071 0.346071" mass="0.0148024" diaginertia="2.08229e-06 1.70696e-06 4.66191e-07" />
  158                        <joint name="left_left_driving_link_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" />
  159                        <geom class="visual" mesh="left_left_driving_link" rgba="0.2078 0.2078 0.2078 1" />
  160                        <geom name="left_left_driving_link_collision" class="collision" type="mesh" mesh="left_left_driving_link" />
  161                        <body name="left_left_finger" pos="0.035855 -0.021873 0.0035">
  162                          <inertial pos="0.018521 -0.00368373 0.0133996" quat="0.15755 0.644396 0.528018 0.530216" mass="0.0236957" diaginertia="7.20821e-06 5.68955e-06 2.33269e-06" />
  163                          <joint name="left_left_finger_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" />
  164                          <geom class="visual" mesh="left_left_finger" rgba="0.2078 0.2078 0.2078 1" />
  165                          <geom name="left_left_finger_collision" class="collision" type="mesh" mesh="left_left_finger" />
  166                          <geom class="visual" pos="0.024225 0.0145 0.009" quat="0.707105 0.707108 0 0" mesh="left_left_finger_force_sensor" rgba="0.2078 0.2078 0.2078 1" />
  167                          <geom name="left_left_finger_collision_1" class="collision" type="mesh" pos="0.024225 0.0145 0.009" quat="0.707105 0.707108 0 0" mesh="left_left_finger_force_sensor" />
  168                        </body>
  169                      </body>
  170                      <body name="left_right_follower_link" pos="-0.0124996 0.17 0.0495005" quat="0.499596 0.500402 0.500402 0.4996">
  171                        <inertial pos="0.0156768 0.00956363 0.0118639" quat="0.346151 0.346098 0.616555 0.616649" mass="0.00711417" diaginertia="1.66093e-06 1.40647e-06 3.01187e-07" />
  172                        <joint name="left_right_follower_link_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" />
  173                        <geom class="visual" mesh="left_right_follower_link" rgba="0.2078 0.2078 0.2078 1" />
  174                        <geom name="left_right_follower_link_collision" class="collision" type="mesh" mesh="left_right_follower_link" />
  175                      </body>
  176                      <body name="left_left_follower_link" pos="-0.0125004 0.17 -0.0494995" quat="0.499596 0.500402 0.500402 0.4996">
  177                        <inertial pos="0.0156768 -0.00956363 0.0118526" quat="0.616555 0.616649 0.346151 0.346098" mass="0.00711417" diaginertia="1.66093e-06 1.40647e-06 3.01187e-07" />
  178                        <joint name="left_left_follower_link_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" />
  179                        <geom class="visual" mesh="left_left_follower_link" rgba="0.2078 0.2078 0.2078 1" />
  180                        <geom name="left_left_follower_link_collision" class="collision" type="mesh" mesh="left_left_follower_link" />
  181                      </body>
  182                    </body>
  183                  </body>
  184                </body>
  185              </body>
  186            </body>
  187          </body>
  188        </body>
  189        <body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0">
  190          <inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
  191          <joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
  192          <geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
  193          <body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0">
  194            <inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
  195            <joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
  196            <geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
  197            <body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0">
  198              <inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
  199              <joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
  200              <geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
  201              <geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" />
  202              <body name="right_elbow_yaw_link" pos="0.0059 -0.109 0">
  203                <inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
  204                <joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" />
  205                <geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
  206                <geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
  207                <body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0">
  208                  <inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
  209                  <joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
  210                  <geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
  211                  <geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  212                  <body name="right_wrist_yaw_link" pos="0 -0.118 0">
  213                    <inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  214                    <joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" />
  215                    <geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  216                    <body name="right_wrist_roll_link">
  217                      <inertial pos="0.00275713 -0.051235 0.0347239" quat="0.957734 0.259474 -0.0582898 0.109641" mass="0.372759" diaginertia="0.00087835 0.000767652 0.000361064" />
  218                      <joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" />
  219                      <geom class="visual" mesh="right_wrist_roll_link" rgba="0.847 0.847 0.847 1" />
  220                      <geom class="visual" pos="0 -0.065 0" quat="0.707105 0.707108 0 0" mesh="right_gripper_base" rgba="0.2078 0.2078 0.2078 1" />
  221                      <geom name="right_wrist_roll_link_collision" class="collision" type="mesh" pos="0 -0.065 0" quat="0.707105 0.707108 0 0" mesh="right_gripper_base" />
  222                      <geom class="visual" pos="0.0125 -0.172 0.0384996" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_right_link_base" rgba="0.2078 0.2078 0.2078 1" />
  223                      <geom name="right_wrist_roll_link_collision_1" class="collision" type="mesh" pos="0.0125 -0.172 0.0384996" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_right_link_base" />
  224                      <geom class="visual" pos="0.0125 -0.172 -0.0385004" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_left_link_base" rgba="0.2078 0.2078 0.2078 1" />
  225                      <geom name="right_wrist_roll_link_collision_2" class="collision" type="mesh" pos="0.0125 -0.172 -0.0385004" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_left_link_base" />
  226                      <geom class="visual" pos="0.0125 -0.17 0.0494996" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_right_follower_base" rgba="0.2078 0.2078 0.2078 1" />
  227                      <geom name="right_wrist_roll_link_collision_3" class="collision" type="mesh" pos="0.0125 -0.17 0.0494996" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_right_follower_base" />
  228                      <geom class="visual" pos="0.0125 -0.17 -0.0495004" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_left_follower_base" rgba="0.2078 0.2078 0.2078 1" />
  229                      <geom name="right_wrist_roll_link_collision_4" class="collision" type="mesh" pos="0.0125 -0.17 -0.0495004" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_left_follower_base" />
  230                      <body name="right_right_driving_link" pos="0.0125 -0.172 0.0384996" quat="0.4996 0.500402 -0.500398 -0.4996">
  231                        <inertial pos="0.0161465 0.00900458 0.0121998" quat="0.346071 0.346071 0.616632 0.616632" mass="0.0154359" diaginertia="2.09361e-06 1.70818e-06 4.77514e-07" />
  232                        <joint name="right_gripper_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" />
  233                        <geom class="visual" mesh="right_right_driving_link" rgba="0.2078 0.2078 0.2078 1" />
  234                        <geom name="right_right_driving_link_collision" class="collision" type="mesh" mesh="right_right_driving_link" />
  235                        <body name="right_right_finger" pos="0.035855 0.021873 0.0035">
  236                          <inertial pos="0.0185222 0.00367227 0.0133983" quat="0.530121 0.52821 0.644076 0.15853" mass="0.0236957" diaginertia="7.20082e-06 5.68488e-06 2.33004e-06" />
  237                          <joint name="right_right_finger_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" />
  238                          <geom class="visual" mesh="right_right_finger" rgba="0.2078 0.2078 0.2078 1" />
  239                          <geom name="right_right_finger_collision" class="collision" type="mesh" mesh="right_right_finger" />
  240                          <geom class="visual" pos="0.024225 -0.0145 0.009" quat="0.707105 -0.707108 0 0" mesh="right_right_finger_force_sensor" rgba="0.2078 0.2078 0.2078 1" />
  241                          <geom name="right_right_finger_collision_1" class="collision" type="mesh" pos="0.024225 -0.0145 0.009" quat="0.707105 -0.707108 0 0" mesh="right_right_finger_force_sensor" />
  242                        </body>
  243                      </body>
  244                      <body name="right_left_driving_link" pos="0.0125 -0.172 -0.0385004" quat="0.4996 0.500402 -0.500398 -0.4996">
  245                        <inertial pos="0.015303 -0.00845385 0.012301" quat="0.616632 0.616632 0.346071 0.346071" mass="0.0148024" diaginertia="2.08229e-06 1.70696e-06 4.66191e-07" />
  246                        <joint name="right_left_driving_link_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" />
  247                        <geom class="visual" mesh="right_left_driving_link" rgba="0.2078 0.2078 0.2078 1" />
  248                        <geom name="right_left_driving_link_collision" class="collision" type="mesh" mesh="right_left_driving_link" />
  249                        <body name="right_left_finger" pos="0.035855 -0.021873 0.0035">
  250                          <inertial pos="0.018521 -0.00368373 0.0133996" quat="0.15755 0.644396 0.528018 0.530216" mass="0.0236957" diaginertia="7.20821e-06 5.68955e-06 2.33269e-06" />
  251                          <joint name="right_left_finger_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" />
  252                          <geom class="visual" mesh="right_left_finger" rgba="0.2078 0.2078 0.2078 1" />
  253                          <geom name="right_left_finger_collision" class="collision" type="mesh" mesh="right_left_finger" />
  254                          <geom class="visual" pos="0.024225 0.0145 0.009" quat="0.707105 0.707108 0 0" mesh="right_left_finger_force_sensor" rgba="0.2078 0.2078 0.2078 1" />
  255                          <geom name="right_left_finger_collision_1" class="collision" type="mesh" pos="0.024225 0.0145 0.009" quat="0.707105 0.707108 0 0" mesh="right_left_finger_force_sensor" />
  256                        </body>
  257                      </body>
  258                      <body name="right_right_follower_link" pos="0.0125 -0.17 0.0494996" quat="0.4996 0.500402 -0.500398 -0.4996">
  259                        <inertial pos="0.0156768 0.00956363 0.0118639" quat="0.346151 0.346098 0.616555 0.616649" mass="0.00711417" diaginertia="1.66093e-06 1.40647e-06 3.01187e-07" />
  260                        <joint name="right_right_follower_link_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" />
  261                        <geom class="visual" mesh="right_right_follower_link" rgba="0.2078 0.2078 0.2078 1" />
  262                        <geom name="right_right_follower_link_collision" class="collision" type="mesh" mesh="right_right_follower_link" />
  263                      </body>
  264                      <body name="right_left_follower_link" pos="0.0125 -0.17 -0.0495004" quat="0.4996 0.500402 -0.500398 -0.4996">
  265                        <inertial pos="0.0156768 -0.00956363 0.0118526" quat="0.616555 0.616649 0.346151 0.346098" mass="0.00711417" diaginertia="1.66093e-06 1.40647e-06 3.01187e-07" />
  266                        <joint name="right_left_follower_link_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" />
  267                        <geom class="visual" mesh="right_left_follower_link" rgba="0.2078 0.2078 0.2078 1" />
  268                        <geom name="right_left_follower_link_collision" class="collision" type="mesh" mesh="right_left_follower_link" />
  269                      </body>
  270                    </body>
  271                  </body>
  272                </body>
  273              </body>
  274            </body>
  275          </body>
  276        </body>
  277        <body name="waist_pitch_link" pos="0.0583 0 -0.0745">
  278          <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  279          <joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" actuatorfrcrange="-138 138" armature="0.039514279799999996" />
  280          <geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" />
  281          <body name="waist_roll_link" pos="0.0027 0 -0.008">
  282            <inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" />
  283            <joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" actuatorfrcrange="-144 144" armature="0.0524116653" />
  284            <geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  285            <body name="waist_yaw_link" pos="0 0 -0.0832">
  286              <inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" />
  287              <joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" />
  288              <geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" />
  289              <geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" />
  290              <body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0">
  291                <inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  292                <joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  293                <geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  294                <geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  295                <body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0">
  296                  <inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  297                  <joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" />
  298                  <geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  299                  <geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  300                  <body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095">
  301                    <inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  302                    <joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  303                    <geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  304                    <geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" />
  305                    <body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868">
  306                      <inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  307                      <joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  308                      <geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  309                      <geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  310                      <body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515">
  311                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  312                        <joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" />
  313                        <geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  314                        <body name="left_ankle_roll_link" pos="0 0 -0.008">
  315                          <inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  316                          <joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" />
  317                          <geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  318                          <geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  319                        </body>
  320                      </body>
  321                    </body>
  322                  </body>
  323                </body>
  324              </body>
  325              <body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0">
  326                <inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  327                <joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  328                <geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  329                <geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  330                <body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0">
  331                  <inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  332                  <joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" />
  333                  <geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  334                  <geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  335                  <body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095">
  336                    <inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  337                    <joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  338                    <geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  339                    <geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" />
  340                    <body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868">
  341                      <inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  342                      <joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  343                      <geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  344                      <geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  345                      <body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515">
  346                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  347                        <joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" />
  348                        <geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  349                        <body name="right_ankle_roll_link" pos="0 0 -0.008">
  350                          <inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  351                          <joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" />
  352                          <geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  353                          <geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  354                        </body>
  355                      </body>
  356                    </body>
  357                  </body>
  358                </body>
  359              </body>
  360            </body>
  361          </body>
  362        </body>
  363      </body>
  364    </worldbody>
  365    <actuator>
  366      <motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  367      <motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  368      <motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  369      <motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  370      <motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  371      <motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  372      <motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  373      <motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  374      <motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  375      <motor name="left_gripper_joint" joint="left_gripper_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  376      <motor name="left_right_finger_joint" joint="left_right_finger_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  377      <motor name="left_left_driving_link_joint" joint="left_left_driving_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  378      <motor name="left_left_finger_joint" joint="left_left_finger_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  379      <motor name="left_right_follower_link_joint" joint="left_right_follower_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  380      <motor name="left_left_follower_link_joint" joint="left_left_follower_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  381      <motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  382      <motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  383      <motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  384      <motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  385      <motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  386      <motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  387      <motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  388      <motor name="right_gripper_joint" joint="right_gripper_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  389      <motor name="right_right_finger_joint" joint="right_right_finger_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  390      <motor name="right_left_driving_link_joint" joint="right_left_driving_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  391      <motor name="right_left_finger_joint" joint="right_left_finger_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  392      <motor name="right_right_follower_link_joint" joint="right_right_follower_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  393      <motor name="right_left_follower_link_joint" joint="right_left_follower_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" />
  394      <motor name="waist_pitch_joint" joint="waist_pitch_joint" ctrlrange="-138.0 138.0" ctrllimited="true" />
  395      <motor name="waist_roll_joint" joint="waist_roll_joint" ctrlrange="-144.0 144.0" ctrllimited="true" />
  396      <motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  397      <motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  398      <motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  399      <motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  400      <motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  401      <motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" />
  402      <motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" />
  403      <motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  404      <motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  405      <motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  406      <motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  407      <motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" />
  408      <motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" />
  409    </actuator>
  410    <sensor>
  411      <framepos name="position" objtype="site" noise="0.001" objname="imu" />
  412      <framequat name="orientation" objtype="site" noise="0.001" objname="imu" />
  413      <velocimeter name="linear-velocity" site="imu" noise="0.001" />
  414      <gyro name="angular-velocity" site="imu" noise="0.1" />
  415    </sensor>
  416  </mujoco>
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
| 50 | &lt;mesh name="left_gripper_base" content_type="model/stl" file="left_gripper_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 51 | &lt;mesh name="left_right_link_base" content_type="model/stl" file="left_right_link_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 52 | &lt;mesh name="left_right_driving_link" content_type="model/stl" file="left_right_driving_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 53 | &lt;mesh name="left_right_finger" content_type="model/stl" file="left_right_finger.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 54 | &lt;mesh name="left_right_finger_force_sensor" content_type="model/stl" file="left_right_finger_force_sensor.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 55 | &lt;mesh name="left_left_link_base" content_type="model/stl" file="left_left_link_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 56 | &lt;mesh name="left_left_driving_link" content_type="model/stl" file="left_left_driving_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 57 | &lt;mesh name="left_left_finger" content_type="model/stl" file="left_left_finger.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 58 | &lt;mesh name="left_left_finger_force_sensor" content_type="model/stl" file="left_left_finger_force_sensor.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 59 | &lt;mesh name="left_right_follower_base" content_type="model/stl" file="left_right_follower_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 60 | &lt;mesh name="left_right_follower_link" content_type="model/stl" file="left_right_follower_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 61 | &lt;mesh name="left_left_follower_base" content_type="model/stl" file="left_left_follower_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 62 | &lt;mesh name="left_left_follower_link" content_type="model/stl" file="left_left_follower_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 63 | &lt;mesh name="right_gripper_base" content_type="model/stl" file="right_gripper_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 64 | &lt;mesh name="right_right_link_base" content_type="model/stl" file="right_right_link_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 65 | &lt;mesh name="right_right_driving_link" content_type="model/stl" file="right_right_driving_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 66 | &lt;mesh name="right_right_finger" content_type="model/stl" file="right_right_finger.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 67 | &lt;mesh name="right_right_finger_force_sensor" content_type="model/stl" file="right_right_finger_force_sensor.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 68 | &lt;mesh name="right_left_link_base" content_type="model/stl" file="right_left_link_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 69 | &lt;mesh name="right_left_driving_link" content_type="model/stl" file="right_left_driving_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 70 | &lt;mesh name="right_left_finger" content_type="model/stl" file="right_left_finger.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 71 | &lt;mesh name="right_left_finger_force_sensor" content_type="model/stl" file="right_left_finger_force_sensor.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 72 | &lt;mesh name="right_right_follower_base" content_type="model/stl" file="right_right_follower_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 73 | &lt;mesh name="right_right_follower_link" content_type="model/stl" file="right_right_follower_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 74 | &lt;mesh name="right_left_follower_base" content_type="model/stl" file="right_left_follower_base.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 75 | &lt;mesh name="right_left_follower_link" content_type="model/stl" file="right_left_follower_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 76 | &lt;texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 77 | &lt;texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 78 | &lt;material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" /&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 79 | &lt;/asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 80 | &lt;worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 81 | &lt;light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 82 | &lt;geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 83 | &lt;body name="trunk" pos="0 0 0.979"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 84 | &lt;inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 85 | &lt;site name="imu" size="0.01" pos="0.0 0.0 0.0" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 86 | &lt;joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 87 | &lt;geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 88 | &lt;geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 89 | &lt;geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 90 | &lt;body name="head_yaw_link" pos="0.0537 0 0.2174"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 91 | &lt;inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 92 | &lt;joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 93 | &lt;geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 94 | &lt;body name="head_pitch_link" pos="0 0 0.08506"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 95 | &lt;inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 96 | &lt;joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 97 | &lt;geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 98 | &lt;geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 99 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 100 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 101 | &lt;body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 102 | &lt;inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 103 | &lt;joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 104 | &lt;geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 105 | &lt;body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 106 | &lt;inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 107 | &lt;joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 108 | &lt;geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 109 | &lt;body name="left_elbow_pitch_link" pos="0.00662 0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 110 | &lt;inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 111 | &lt;joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 112 | &lt;geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 113 | &lt;geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 114 | &lt;body name="left_elbow_yaw_link" pos="0.0059 0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 115 | &lt;inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 116 | &lt;joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 117 | &lt;geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 118 | &lt;geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 119 | &lt;body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 120 | &lt;inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 121 | &lt;joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 122 | &lt;geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 123 | &lt;geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 124 | &lt;body name="left_wrist_yaw_link" pos="0 0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 125 | &lt;inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 126 | &lt;joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 127 | &lt;geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 128 | &lt;body name="left_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 129 | &lt;inertial pos="0.00239333 0.0515662 0.0346636" quat="0.961499 -0.2673 -0.0462573 -0.0439438" mass="0.372759" diaginertia="0.000875986 0.000776343 0.000360496" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 130 | &lt;joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 131 | &lt;geom class="visual" mesh="left_wrist_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 132 | &lt;geom class="visual" pos="0 0.065 0" quat="-2.59734e-06 2.59735e-06 0.707105 0.707108" mesh="left_gripper_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 133 | &lt;geom name="left_wrist_roll_link_collision" class="collision" type="mesh" pos="0 0.065 0" quat="-2.59734e-06 2.59735e-06 0.707105 0.707108" mesh="left_gripper_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 134 | &lt;geom class="visual" pos="-0.0124997 0.172 0.0385005" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_right_link_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 135 | &lt;geom name="left_wrist_roll_link_collision_1" class="collision" type="mesh" pos="-0.0124997 0.172 0.0385005" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_right_link_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 136 | &lt;geom class="visual" pos="-0.0125003 0.172 -0.0384995" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_left_link_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 137 | &lt;geom name="left_wrist_roll_link_collision_2" class="collision" type="mesh" pos="-0.0125003 0.172 -0.0384995" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_left_link_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 138 | &lt;geom class="visual" pos="-0.0124996 0.17 0.0495005" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_right_follower_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 139 | &lt;geom name="left_wrist_roll_link_collision_3" class="collision" type="mesh" pos="-0.0124996 0.17 0.0495005" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_right_follower_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 140 | &lt;geom class="visual" pos="-0.0125004 0.17 -0.0494995" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_left_follower_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 141 | &lt;geom name="left_wrist_roll_link_collision_4" class="collision" type="mesh" pos="-0.0125004 0.17 -0.0494995" quat="0.499596 0.500402 0.500402 0.4996" mesh="left_left_follower_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 142 | &lt;body name="left_right_driving_link" pos="-0.0124997 0.172 0.0385005" quat="0.499596 0.500402 0.500402 0.4996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 143 | &lt;inertial pos="0.0161465 0.00900458 0.0121998" quat="0.346071 0.346071 0.616632 0.616632" mass="0.0154359" diaginertia="2.09361e-06 1.70818e-06 4.77514e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 144 | &lt;joint name="left_gripper_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 145 | &lt;geom class="visual" mesh="left_right_driving_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 146 | &lt;geom name="left_right_driving_link_collision" class="collision" type="mesh" mesh="left_right_driving_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 147 | &lt;body name="left_right_finger" pos="0.035855 0.021873 0.0035"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 148 | &lt;inertial pos="0.0185222 0.00367227 0.0133983" quat="0.530121 0.52821 0.644076 0.15853" mass="0.0236957" diaginertia="7.20082e-06 5.68488e-06 2.33004e-06" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 149 | &lt;joint name="left_right_finger_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 150 | &lt;geom class="visual" mesh="left_right_finger" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 151 | &lt;geom name="left_right_finger_collision" class="collision" type="mesh" mesh="left_right_finger" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 152 | &lt;geom class="visual" pos="0.024225 -0.0145 0.009" quat="0.707105 -0.707108 0 0" mesh="left_right_finger_force_sensor" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 153 | &lt;geom name="left_right_finger_collision_1" class="collision" type="mesh" pos="0.024225 -0.0145 0.009" quat="0.707105 -0.707108 0 0" mesh="left_right_finger_force_sensor" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 154 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 155 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 156 | &lt;body name="left_left_driving_link" pos="-0.0125003 0.172 -0.0384995" quat="0.499596 0.500402 0.500402 0.4996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 157 | &lt;inertial pos="0.015303 -0.00845385 0.012301" quat="0.616632 0.616632 0.346071 0.346071" mass="0.0148024" diaginertia="2.08229e-06 1.70696e-06 4.66191e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 158 | &lt;joint name="left_left_driving_link_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 159 | &lt;geom class="visual" mesh="left_left_driving_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 160 | &lt;geom name="left_left_driving_link_collision" class="collision" type="mesh" mesh="left_left_driving_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 161 | &lt;body name="left_left_finger" pos="0.035855 -0.021873 0.0035"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 162 | &lt;inertial pos="0.018521 -0.00368373 0.0133996" quat="0.15755 0.644396 0.528018 0.530216" mass="0.0236957" diaginertia="7.20821e-06 5.68955e-06 2.33269e-06" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 163 | &lt;joint name="left_left_finger_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 164 | &lt;geom class="visual" mesh="left_left_finger" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 165 | &lt;geom name="left_left_finger_collision" class="collision" type="mesh" mesh="left_left_finger" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 166 | &lt;geom class="visual" pos="0.024225 0.0145 0.009" quat="0.707105 0.707108 0 0" mesh="left_left_finger_force_sensor" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 167 | &lt;geom name="left_left_finger_collision_1" class="collision" type="mesh" pos="0.024225 0.0145 0.009" quat="0.707105 0.707108 0 0" mesh="left_left_finger_force_sensor" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 168 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 169 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 170 | &lt;body name="left_right_follower_link" pos="-0.0124996 0.17 0.0495005" quat="0.499596 0.500402 0.500402 0.4996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 171 | &lt;inertial pos="0.0156768 0.00956363 0.0118639" quat="0.346151 0.346098 0.616555 0.616649" mass="0.00711417" diaginertia="1.66093e-06 1.40647e-06 3.01187e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 172 | &lt;joint name="left_right_follower_link_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 173 | &lt;geom class="visual" mesh="left_right_follower_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 174 | &lt;geom name="left_right_follower_link_collision" class="collision" type="mesh" mesh="left_right_follower_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 175 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 176 | &lt;body name="left_left_follower_link" pos="-0.0125004 0.17 -0.0494995" quat="0.499596 0.500402 0.500402 0.4996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 177 | &lt;inertial pos="0.0156768 -0.00956363 0.0118526" quat="0.616555 0.616649 0.346151 0.346098" mass="0.00711417" diaginertia="1.66093e-06 1.40647e-06 3.01187e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 178 | &lt;joint name="left_left_follower_link_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 179 | &lt;geom class="visual" mesh="left_left_follower_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 180 | &lt;geom name="left_left_follower_link_collision" class="collision" type="mesh" mesh="left_left_follower_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 181 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 182 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 183 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 184 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 185 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 186 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 187 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 188 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 189 | &lt;body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 190 | &lt;inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 191 | &lt;joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 192 | &lt;geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 193 | &lt;body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 194 | &lt;inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 195 | &lt;joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 196 | &lt;geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 197 | &lt;body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 198 | &lt;inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 199 | &lt;joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 200 | &lt;geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 201 | &lt;geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 202 | &lt;body name="right_elbow_yaw_link" pos="0.0059 -0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 203 | &lt;inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 204 | &lt;joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 205 | &lt;geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 206 | &lt;geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 207 | &lt;body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 208 | &lt;inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 209 | &lt;joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 210 | &lt;geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 211 | &lt;geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 212 | &lt;body name="right_wrist_yaw_link" pos="0 -0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 213 | &lt;inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 214 | &lt;joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 215 | &lt;geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 216 | &lt;body name="right_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 217 | &lt;inertial pos="0.00275713 -0.051235 0.0347239" quat="0.957734 0.259474 -0.0582898 0.109641" mass="0.372759" diaginertia="0.00087835 0.000767652 0.000361064" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 218 | &lt;joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 219 | &lt;geom class="visual" mesh="right_wrist_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 220 | &lt;geom class="visual" pos="0 -0.065 0" quat="0.707105 0.707108 0 0" mesh="right_gripper_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 221 | &lt;geom name="right_wrist_roll_link_collision" class="collision" type="mesh" pos="0 -0.065 0" quat="0.707105 0.707108 0 0" mesh="right_gripper_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 222 | &lt;geom class="visual" pos="0.0125 -0.172 0.0384996" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_right_link_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 223 | &lt;geom name="right_wrist_roll_link_collision_1" class="collision" type="mesh" pos="0.0125 -0.172 0.0384996" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_right_link_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 224 | &lt;geom class="visual" pos="0.0125 -0.172 -0.0385004" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_left_link_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 225 | &lt;geom name="right_wrist_roll_link_collision_2" class="collision" type="mesh" pos="0.0125 -0.172 -0.0385004" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_left_link_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 226 | &lt;geom class="visual" pos="0.0125 -0.17 0.0494996" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_right_follower_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 227 | &lt;geom name="right_wrist_roll_link_collision_3" class="collision" type="mesh" pos="0.0125 -0.17 0.0494996" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_right_follower_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 228 | &lt;geom class="visual" pos="0.0125 -0.17 -0.0495004" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_left_follower_base" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 229 | &lt;geom name="right_wrist_roll_link_collision_4" class="collision" type="mesh" pos="0.0125 -0.17 -0.0495004" quat="0.4996 0.500402 -0.500398 -0.4996" mesh="right_left_follower_base" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 230 | &lt;body name="right_right_driving_link" pos="0.0125 -0.172 0.0384996" quat="0.4996 0.500402 -0.500398 -0.4996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 231 | &lt;inertial pos="0.0161465 0.00900458 0.0121998" quat="0.346071 0.346071 0.616632 0.616632" mass="0.0154359" diaginertia="2.09361e-06 1.70818e-06 4.77514e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 232 | &lt;joint name="right_gripper_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 233 | &lt;geom class="visual" mesh="right_right_driving_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 234 | &lt;geom name="right_right_driving_link_collision" class="collision" type="mesh" mesh="right_right_driving_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 235 | &lt;body name="right_right_finger" pos="0.035855 0.021873 0.0035"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 236 | &lt;inertial pos="0.0185222 0.00367227 0.0133983" quat="0.530121 0.52821 0.644076 0.15853" mass="0.0236957" diaginertia="7.20082e-06 5.68488e-06 2.33004e-06" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 237 | &lt;joint name="right_right_finger_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 238 | &lt;geom class="visual" mesh="right_right_finger" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 239 | &lt;geom name="right_right_finger_collision" class="collision" type="mesh" mesh="right_right_finger" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 240 | &lt;geom class="visual" pos="0.024225 -0.0145 0.009" quat="0.707105 -0.707108 0 0" mesh="right_right_finger_force_sensor" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 241 | &lt;geom name="right_right_finger_collision_1" class="collision" type="mesh" pos="0.024225 -0.0145 0.009" quat="0.707105 -0.707108 0 0" mesh="right_right_finger_force_sensor" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 242 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 243 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 244 | &lt;body name="right_left_driving_link" pos="0.0125 -0.172 -0.0385004" quat="0.4996 0.500402 -0.500398 -0.4996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 245 | &lt;inertial pos="0.015303 -0.00845385 0.012301" quat="0.616632 0.616632 0.346071 0.346071" mass="0.0148024" diaginertia="2.08229e-06 1.70696e-06 4.66191e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 246 | &lt;joint name="right_left_driving_link_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 247 | &lt;geom class="visual" mesh="right_left_driving_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 248 | &lt;geom name="right_left_driving_link_collision" class="collision" type="mesh" mesh="right_left_driving_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 249 | &lt;body name="right_left_finger" pos="0.035855 -0.021873 0.0035"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 250 | &lt;inertial pos="0.018521 -0.00368373 0.0133996" quat="0.15755 0.644396 0.528018 0.530216" mass="0.0236957" diaginertia="7.20821e-06 5.68955e-06 2.33269e-06" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 251 | &lt;joint name="right_left_finger_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 252 | &lt;geom class="visual" mesh="right_left_finger" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 253 | &lt;geom name="right_left_finger_collision" class="collision" type="mesh" mesh="right_left_finger" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 254 | &lt;geom class="visual" pos="0.024225 0.0145 0.009" quat="0.707105 0.707108 0 0" mesh="right_left_finger_force_sensor" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 255 | &lt;geom name="right_left_finger_collision_1" class="collision" type="mesh" pos="0.024225 0.0145 0.009" quat="0.707105 0.707108 0 0" mesh="right_left_finger_force_sensor" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 256 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 257 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 258 | &lt;body name="right_right_follower_link" pos="0.0125 -0.17 0.0494996" quat="0.4996 0.500402 -0.500398 -0.4996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 259 | &lt;inertial pos="0.0156768 0.00956363 0.0118639" quat="0.346151 0.346098 0.616555 0.616649" mass="0.00711417" diaginertia="1.66093e-06 1.40647e-06 3.01187e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 260 | &lt;joint name="right_right_follower_link_joint" pos="0 0 0" axis="0 0 -1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 261 | &lt;geom class="visual" mesh="right_right_follower_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 262 | &lt;geom name="right_right_follower_link_collision" class="collision" type="mesh" mesh="right_right_follower_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 263 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 264 | &lt;body name="right_left_follower_link" pos="0.0125 -0.17 -0.0495004" quat="0.4996 0.500402 -0.500398 -0.4996"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 265 | &lt;inertial pos="0.0156768 -0.00956363 0.0118526" quat="0.616555 0.616649 0.346151 0.346098" mass="0.00711417" diaginertia="1.66093e-06 1.40647e-06 3.01187e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 266 | &lt;joint name="right_left_follower_link_joint" pos="0 0 0" axis="0 0 1" range="0 1.155" actuatorfrcrange="-1 1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 267 | &lt;geom class="visual" mesh="right_left_follower_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 268 | &lt;geom name="right_left_follower_link_collision" class="collision" type="mesh" mesh="right_left_follower_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 269 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 270 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 271 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 272 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 273 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 274 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 275 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 276 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 277 | &lt;body name="waist_pitch_link" pos="0.0583 0 -0.0745"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 278 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 279 | &lt;joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" actuatorfrcrange="-138 138" armature="0.039514279799999996" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 280 | &lt;geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 281 | &lt;body name="waist_roll_link" pos="0.0027 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 282 | &lt;inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 283 | &lt;joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" actuatorfrcrange="-144 144" armature="0.0524116653" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 284 | &lt;geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 285 | &lt;body name="waist_yaw_link" pos="0 0 -0.0832"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 286 | &lt;inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 287 | &lt;joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 288 | &lt;geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 289 | &lt;geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 290 | &lt;body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 291 | &lt;inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 292 | &lt;joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 293 | &lt;geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 294 | &lt;geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 295 | &lt;body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 296 | &lt;inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 297 | &lt;joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 298 | &lt;geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 299 | &lt;geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 300 | &lt;body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 301 | &lt;inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 302 | &lt;joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 303 | &lt;geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 304 | &lt;geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 305 | &lt;body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 306 | &lt;inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 307 | &lt;joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 308 | &lt;geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 309 | &lt;geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 310 | &lt;body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 311 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 312 | &lt;joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 313 | &lt;geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 314 | &lt;body name="left_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 315 | &lt;inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 316 | &lt;joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 317 | &lt;geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 318 | &lt;geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 319 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 320 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 321 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 322 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 323 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 324 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 325 | &lt;body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 326 | &lt;inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 327 | &lt;joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 328 | &lt;geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 329 | &lt;geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 330 | &lt;body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 331 | &lt;inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 332 | &lt;joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 333 | &lt;geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 334 | &lt;geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 335 | &lt;body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 336 | &lt;inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 337 | &lt;joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 338 | &lt;geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 339 | &lt;geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 340 | &lt;body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 341 | &lt;inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 342 | &lt;joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 343 | &lt;geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 344 | &lt;geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 345 | &lt;body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 346 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 347 | &lt;joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 348 | &lt;geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 349 | &lt;body name="right_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 350 | &lt;inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 351 | &lt;joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 352 | &lt;geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 353 | &lt;geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 354 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 355 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 356 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 357 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 358 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 359 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 360 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 361 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 362 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 363 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 364 | &lt;/worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 365 | &lt;actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 366 | &lt;motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 367 | &lt;motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 368 | &lt;motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 369 | &lt;motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 370 | &lt;motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 371 | &lt;motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 372 | &lt;motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 373 | &lt;motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 374 | &lt;motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 375 | &lt;motor name="left_gripper_joint" joint="left_gripper_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 376 | &lt;motor name="left_right_finger_joint" joint="left_right_finger_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 377 | &lt;motor name="left_left_driving_link_joint" joint="left_left_driving_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 378 | &lt;motor name="left_left_finger_joint" joint="left_left_finger_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 379 | &lt;motor name="left_right_follower_link_joint" joint="left_right_follower_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 380 | &lt;motor name="left_left_follower_link_joint" joint="left_left_follower_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 381 | &lt;motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 382 | &lt;motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 383 | &lt;motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 384 | &lt;motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 385 | &lt;motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 386 | &lt;motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 387 | &lt;motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 388 | &lt;motor name="right_gripper_joint" joint="right_gripper_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 389 | &lt;motor name="right_right_finger_joint" joint="right_right_finger_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 390 | &lt;motor name="right_left_driving_link_joint" joint="right_left_driving_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 391 | &lt;motor name="right_left_finger_joint" joint="right_left_finger_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 392 | &lt;motor name="right_right_follower_link_joint" joint="right_right_follower_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 393 | &lt;motor name="right_left_follower_link_joint" joint="right_left_follower_link_joint" ctrlrange="-1.0 1.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 394 | &lt;motor name="waist_pitch_joint" joint="waist_pitch_joint" ctrlrange="-138.0 138.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 395 | &lt;motor name="waist_roll_joint" joint="waist_roll_joint" ctrlrange="-144.0 144.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 396 | &lt;motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 397 | &lt;motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 398 | &lt;motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 399 | &lt;motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 400 | &lt;motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 401 | &lt;motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 402 | &lt;motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 403 | &lt;motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 404 | &lt;motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 405 | &lt;motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 406 | &lt;motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 407 | &lt;motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 408 | &lt;motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 409 | &lt;/actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 410 | &lt;sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 411 | &lt;framepos name="position" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framepos element. | Parsed by the owning manifest, model or markup loader. | framepos |
| 412 | &lt;framequat name="orientation" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framequat element. | Parsed by the owning manifest, model or markup loader. | framequat |
| 413 | &lt;velocimeter name="linear-velocity" site="imu" noise="0.001" /&gt; | Markup element | Defines or closes the velocimeter element. | Parsed by the owning manifest, model or markup loader. | velocimeter |
| 414 | &lt;gyro name="angular-velocity" site="imu" noise="0.1" /&gt; | Markup element | Defines or closes the gyro element. | Parsed by the owning manifest, model or markup loader. | gyro |
| 415 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 416 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |

<a id="f-613163d336406b"></a>

#### 10.228 Booster_T2/assets/booster_assets/setup.cfg

- Package and format — · ini · mode depends on caller. 22 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```ini
    1  [metadata]
    2  name = booster_assets
    3  version = 1.0.0
    4  description = booster assets
    5  long_description = file: README.md
    6  long_description_content_type = text/markdown
    7  author = Booster Inc.
    8  license = MIT
    9  
   10  [options]
   11  package_dir =
   12      = src
   13  packages = find:
   14  install_requires =
   15  python_requires = >=3.8
   16  
   17  [options.packages.find]
   18  where = src
   19  
   20  [options.entry_points]
   21  console_scripts =
   22      booster-assets = booster_assets.cli:main
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | [metadata] | Statement / continuation | Contributes [metadata] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | name = booster_assets | Configuration field | Sets name to booster_assets. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | version = 1.0.0 | Configuration field | Sets version to 1.0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | description = booster assets | Configuration field | Sets description to booster assets. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | long_description = file: README.md | Configuration field | Sets long_description to file: README.md. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | long_description_content_type = text/markdown | Configuration field | Sets long_description_content_type to text/markdown. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | author = Booster Inc. | Configuration field | Sets author to Booster Inc.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | license = MIT | Configuration field | Sets license to MIT. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | [options] | Statement / continuation | Contributes [options] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | package_dir = | Configuration field | Sets package_dir to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | = src | Statement / continuation | Contributes = src to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | packages = find: | Configuration field | Sets packages to find:. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | install_requires = | Configuration field | Sets install_requires to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | python_requires = &gt;=3.8 | Configuration field | Sets python_requires to &gt;=3.8. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | [options.packages.find] | Statement / continuation | Contributes [options.packages.find] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | where = src | Configuration field | Sets where to src. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | [options.entry_points] | Statement / continuation | Contributes [options.entry_points] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | console_scripts = | Configuration field | Sets console_scripts to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | booster-assets = booster_assets.cli:main | Configuration field | Sets booster-assets to booster_assets.cli:main. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-9701dd1ea13841"></a>

#### 10.229 Booster_T2/assets/booster_assets/src/booster_assets/__init__.py

- Package and format — · python · mode depends on caller. 7 lines.
- Role booster_assets package.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  """booster_assets package
    2  """
    3  
    4  import pathlib
    5  BOOSTER_ASSETS_DIR = str(pathlib.Path(__path__[0]).parents[1].resolve())
    6  
    7  __all__ = ['BOOSTER_ASSETS_DIR', 'motions']
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """booster_assets package | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | import pathlib | Python import | import pathlib | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | BOOSTER_ASSETS_DIR = str(pathlib.Path(__path__[0]).parents[1].resolve()) | Assignment / annotation | Updates BOOSTER_ASSETS_DIR from str(pathlib.Path(__path__[0]).parents[1].resolve()). | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_ASSETS_DIR |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | __all__ = ['BOOSTER_ASSETS_DIR', 'motions'] | Assignment / annotation | Updates __all__ from ['BOOSTER_ASSETS_DIR', 'motions']. | Evaluated in module / file scope; state changes may affect later calls. | __all__ |

<a id="f-d4ef62dd9e85c9"></a>

#### 10.230 Booster_T2/assets/booster_assets/src/booster_assets/motions.py

- Package and format — · python · mode depends on caller. 87 lines.
- Role motions — Robot descriptions, meshes and simulation assets.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/api/motions.py](#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).

**Original source with line numbers**

```python
    1  
    2  # joint order in the retargeted csv data
    3  K1_JOINT_NAMES = [
    4      'aahead_yaw_joint',
    5      'aahead_pitch_joint',
    6      'left_shoulder_pitch_joint',
    7      'left_shoulder_roll_joint',
    8      'left_elbow_pitch_joint',
    9      'left_elbow_yaw_joint',
   10      'right_shoulder_pitch_joint',
   11      'right_shoulder_roll_joint',
   12      'right_elbow_pitch_joint',
   13      'right_elbow_yaw_joint',
   14      'left_hip_pitch_joint',
   15      'left_hip_roll_joint',
   16      'left_hip_yaw_joint',
   17      'left_knee_pitch_joint',
   18      'left_ankle_pitch_joint',
   19      'left_ankle_roll_joint',
   20      'right_hip_pitch_joint',
   21      'right_hip_roll_joint',
   22      'right_hip_yaw_joint',
   23      'right_knee_pitch_joint',
   24      'right_ankle_pitch_joint',
   25      'right_ankle_roll_joint',
   26  ]
   27  
   28  T1_JOINT_NAMES = [
   29      "aahead_yaw_joint",
   30      "aahead_pitch_joint",
   31      "left_shoulder_pitch_joint",
   32      "left_shoulder_roll_joint",
   33      "left_elbow_pitch_joint",
   34      "left_elbow_yaw_joint",
   35      "right_shoulder_pitch_joint",
   36      "right_shoulder_roll_joint",
   37      "right_elbow_pitch_joint",
   38      "right_elbow_yaw_joint",
   39      "waist_yaw_joint",
   40      "left_hip_pitch_joint",
   41      "left_hip_roll_joint",
   42      "left_hip_yaw_joint",
   43      "left_knee_pitch_joint",
   44      "left_ankle_pitch_joint",
   45      "left_ankle_roll_joint",
   46      "right_hip_pitch_joint",
   47      "right_hip_roll_joint",
   48      "right_hip_yaw_joint",
   49      "right_knee_pitch_joint",
   50      "right_ankle_pitch_joint",
   51      "right_ankle_roll_joint",
   52  ]
   53  
   54  T2_JOINT_NAMES = [
   55      "aa_head_yaw_joint",
   56      "head_pitch_joint",
   57      "left_shoulder_pitch_joint",
   58      "left_shoulder_roll_joint",
   59      "left_elbow_pitch_joint",
   60      "left_elbow_yaw_joint",
   61      "left_wrist_pitch_joint",
   62      "left_wrist_yaw_joint",
   63      "left_wrist_roll_joint",
   64      "right_shoulder_pitch_joint",
   65      "right_shoulder_roll_joint",
   66      "right_elbow_pitch_joint",
   67      "right_elbow_yaw_joint",
   68      "right_wrist_pitch_joint",
   69      "right_wrist_yaw_joint",
   70      "right_wrist_roll_joint",
   71      "waist_pitch_joint",
   72      "waist_roll_joint",
   73      "waist_yaw_joint",
   74      "left_hip_pitch_joint",
   75      "left_hip_roll_joint",
   76      "left_hip_yaw_joint",
   77      "left_knee_pitch_joint",
   78      "left_ankle_pitch_joint",
   79      "left_ankle_roll_joint",
   80      "right_hip_pitch_joint",
   81      "right_hip_roll_joint",
   82      "right_hip_yaw_joint",
   83      "right_knee_pitch_joint",
   84      "right_ankle_pitch_joint",
   85      "right_ankle_roll_joint",
   86  ]
   87  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2 | # joint order in the retargeted csv data | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | K1_JOINT_NAMES = [ | Assignment / annotation | Updates K1_JOINT_NAMES from ['aahead_yaw_joint', 'aahead_pitch_joint', 'left_shoulder_pitch_joint', 'left_shoulder_roll_joint', 'left_elbow_pitch_joint', 'left_elbow_yaw_joint', 'right_sh…. | Evaluated in module / file scope; state changes may affect later calls. | K1_JOINT_NAMES |
| 4 | 'aahead_yaw_joint', | Statement / continuation | Contributes 'aahead_yaw_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | 'aahead_pitch_joint', | Statement / continuation | Contributes 'aahead_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | 'left_shoulder_pitch_joint', | Statement / continuation | Contributes 'left_shoulder_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | 'left_shoulder_roll_joint', | Statement / continuation | Contributes 'left_shoulder_roll_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | 'left_elbow_pitch_joint', | Statement / continuation | Contributes 'left_elbow_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | 'left_elbow_yaw_joint', | Statement / continuation | Contributes 'left_elbow_yaw_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | 'right_shoulder_pitch_joint', | Statement / continuation | Contributes 'right_shoulder_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | 'right_shoulder_roll_joint', | Statement / continuation | Contributes 'right_shoulder_roll_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | 'right_elbow_pitch_joint', | Statement / continuation | Contributes 'right_elbow_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | 'right_elbow_yaw_joint', | Statement / continuation | Contributes 'right_elbow_yaw_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | 'left_hip_pitch_joint', | Statement / continuation | Contributes 'left_hip_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | 'left_hip_roll_joint', | Statement / continuation | Contributes 'left_hip_roll_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | 'left_hip_yaw_joint', | Statement / continuation | Contributes 'left_hip_yaw_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | 'left_knee_pitch_joint', | Statement / continuation | Contributes 'left_knee_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | 'left_ankle_pitch_joint', | Statement / continuation | Contributes 'left_ankle_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | 'left_ankle_roll_joint', | Statement / continuation | Contributes 'left_ankle_roll_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | 'right_hip_pitch_joint', | Statement / continuation | Contributes 'right_hip_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | 'right_hip_roll_joint', | Statement / continuation | Contributes 'right_hip_roll_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | 'right_hip_yaw_joint', | Statement / continuation | Contributes 'right_hip_yaw_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | 'right_knee_pitch_joint', | Statement / continuation | Contributes 'right_knee_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | 'right_ankle_pitch_joint', | Statement / continuation | Contributes 'right_ankle_pitch_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | 'right_ankle_roll_joint', | Statement / continuation | Contributes 'right_ankle_roll_joint', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | T1_JOINT_NAMES = [ | Assignment / annotation | Updates T1_JOINT_NAMES from ['aahead_yaw_joint', 'aahead_pitch_joint', 'left_shoulder_pitch_joint', 'left_shoulder_roll_joint', 'left_elbow_pitch_joint', 'left_elbow_yaw_joint', 'right_sh…. | Evaluated in module / file scope; state changes may affect later calls. | T1_JOINT_NAMES |
| 29 | "aahead_yaw_joint", | Statement / continuation | Contributes "aahead_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | "aahead_pitch_joint", | Statement / continuation | Contributes "aahead_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "left_shoulder_pitch_joint", | Statement / continuation | Contributes "left_shoulder_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | "left_shoulder_roll_joint", | Statement / continuation | Contributes "left_shoulder_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | "left_elbow_pitch_joint", | Statement / continuation | Contributes "left_elbow_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | "left_elbow_yaw_joint", | Statement / continuation | Contributes "left_elbow_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | "right_shoulder_pitch_joint", | Statement / continuation | Contributes "right_shoulder_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | "right_shoulder_roll_joint", | Statement / continuation | Contributes "right_shoulder_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | "right_elbow_pitch_joint", | Statement / continuation | Contributes "right_elbow_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "right_elbow_yaw_joint", | Statement / continuation | Contributes "right_elbow_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "waist_yaw_joint", | Statement / continuation | Contributes "waist_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "left_hip_pitch_joint", | Statement / continuation | Contributes "left_hip_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | "left_hip_roll_joint", | Statement / continuation | Contributes "left_hip_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "left_hip_yaw_joint", | Statement / continuation | Contributes "left_hip_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "left_knee_pitch_joint", | Statement / continuation | Contributes "left_knee_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "left_ankle_pitch_joint", | Statement / continuation | Contributes "left_ankle_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "left_ankle_roll_joint", | Statement / continuation | Contributes "left_ankle_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "right_hip_pitch_joint", | Statement / continuation | Contributes "right_hip_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "right_hip_roll_joint", | Statement / continuation | Contributes "right_hip_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "right_hip_yaw_joint", | Statement / continuation | Contributes "right_hip_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | "right_knee_pitch_joint", | Statement / continuation | Contributes "right_knee_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | "right_ankle_pitch_joint", | Statement / continuation | Contributes "right_ankle_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "right_ankle_roll_joint", | Statement / continuation | Contributes "right_ankle_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | T2_JOINT_NAMES = [ | Assignment / annotation | Updates T2_JOINT_NAMES from ['aa_head_yaw_joint', 'head_pitch_joint', 'left_shoulder_pitch_joint', 'left_shoulder_roll_joint', 'left_elbow_pitch_joint', 'left_elbow_yaw_joint', 'left_wris…. | Evaluated in module / file scope; state changes may affect later calls. | T2_JOINT_NAMES |
| 55 | "aa_head_yaw_joint", | Statement / continuation | Contributes "aa_head_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "head_pitch_joint", | Statement / continuation | Contributes "head_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "left_shoulder_pitch_joint", | Statement / continuation | Contributes "left_shoulder_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "left_shoulder_roll_joint", | Statement / continuation | Contributes "left_shoulder_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | "left_elbow_pitch_joint", | Statement / continuation | Contributes "left_elbow_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | "left_elbow_yaw_joint", | Statement / continuation | Contributes "left_elbow_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | "left_wrist_pitch_joint", | Statement / continuation | Contributes "left_wrist_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "left_wrist_yaw_joint", | Statement / continuation | Contributes "left_wrist_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | "left_wrist_roll_joint", | Statement / continuation | Contributes "left_wrist_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "right_shoulder_pitch_joint", | Statement / continuation | Contributes "right_shoulder_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "right_shoulder_roll_joint", | Statement / continuation | Contributes "right_shoulder_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "right_elbow_pitch_joint", | Statement / continuation | Contributes "right_elbow_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | "right_elbow_yaw_joint", | Statement / continuation | Contributes "right_elbow_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "right_wrist_pitch_joint", | Statement / continuation | Contributes "right_wrist_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "right_wrist_yaw_joint", | Statement / continuation | Contributes "right_wrist_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | "right_wrist_roll_joint", | Statement / continuation | Contributes "right_wrist_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | "waist_pitch_joint", | Statement / continuation | Contributes "waist_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | "waist_roll_joint", | Statement / continuation | Contributes "waist_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | "waist_yaw_joint", | Statement / continuation | Contributes "waist_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "left_hip_pitch_joint", | Statement / continuation | Contributes "left_hip_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | "left_hip_roll_joint", | Statement / continuation | Contributes "left_hip_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | "left_hip_yaw_joint", | Statement / continuation | Contributes "left_hip_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | "left_knee_pitch_joint", | Statement / continuation | Contributes "left_knee_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | "left_ankle_pitch_joint", | Statement / continuation | Contributes "left_ankle_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | "left_ankle_roll_joint", | Statement / continuation | Contributes "left_ankle_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | "right_hip_pitch_joint", | Statement / continuation | Contributes "right_hip_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | "right_hip_roll_joint", | Statement / continuation | Contributes "right_hip_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | "right_hip_yaw_joint", | Statement / continuation | Contributes "right_hip_yaw_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | "right_knee_pitch_joint", | Statement / continuation | Contributes "right_knee_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | "right_ankle_pitch_joint", | Statement / continuation | Contributes "right_ankle_pitch_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | "right_ankle_roll_joint", | Statement / continuation | Contributes "right_ankle_roll_joint", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |


### Source group cmake

<a id="f-c1a113ebd9bccb"></a>

#### 10.231 Booster_T2/cmake/BoosterSdkLibrary.cmake

- Package and format — · cmake · mode depends on caller. 15 lines.
- Role BoosterSdkLibrary — Build integration or dependency lookup.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cmake
    1  # Select the archive for the CMake target, including cross builds.
    2  string(TOLOWER "${CMAKE_SYSTEM_PROCESSOR}" BOOSTER_SDK_PROCESSOR)
    3  if(BOOSTER_SDK_PROCESSOR MATCHES "^(x86_64|amd64)$")
    4      set(BOOSTER_SDK_ARCH x86_64)
    5  elseif(BOOSTER_SDK_PROCESSOR MATCHES "^(aarch64|arm64)$")
    6      set(BOOSTER_SDK_ARCH aarch64)
    7  else()
    8      message(FATAL_ERROR "Unsupported Booster SDK target architecture: ${CMAKE_SYSTEM_PROCESSOR}")
    9  endif()
   10  
   11  set(BOOSTER_SDK_LIBRARY "${BOOSTER_SDK_ROOT}/lib/${BOOSTER_SDK_ARCH}/libbooster_robotics_sdk.a"
   12      CACHE FILEPATH "Booster Robotics SDK archive for the target architecture")
   13  if(NOT EXISTS "${BOOSTER_SDK_LIBRARY}")
   14      message(FATAL_ERROR "Booster SDK library not found: ${BOOSTER_SDK_LIBRARY}")
   15  endif()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # Select the archive for the CMake target, including cross builds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | string(TOLOWER "${CMAKE_SYSTEM_PROCESSOR}" BOOSTER_SDK_PROCESSOR) | CMake command / argument | Contributes string(TOLOWER "${CMAKE_SYSTEM_PROCESSOR}" BOOSTER_SDK_PROCESSOR) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 3 | if(BOOSTER_SDK_PROCESSOR MATCHES "^(x86_64\|amd64)$") | CMake command / argument | Contributes if(BOOSTER_SDK_PROCESSOR MATCHES "^(x86_64\|amd64)$") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 4 | set(BOOSTER_SDK_ARCH x86_64) | CMake command / argument | Contributes set(BOOSTER_SDK_ARCH x86_64) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 5 | elseif(BOOSTER_SDK_PROCESSOR MATCHES "^(aarch64\|arm64)$") | CMake command / argument | Contributes elseif(BOOSTER_SDK_PROCESSOR MATCHES "^(aarch64\|arm64)$") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 6 | set(BOOSTER_SDK_ARCH aarch64) | CMake command / argument | Contributes set(BOOSTER_SDK_ARCH aarch64) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 7 | else() | CMake command / argument | Contributes else() to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 8 | message(FATAL_ERROR "Unsupported Booster SDK target architecture: ${CMAKE_SYSTEM_PROCESSOR}") | CMake command / argument | Contributes message(FATAL_ERROR "Unsupported Booster SDK target architecture: ${CMAKE_SYSTEM_PROCESSOR}") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 9 | endif() | CMake command / argument | Contributes endif() to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | set(BOOSTER_SDK_LIBRARY "${BOOSTER_SDK_ROOT}/lib/${BOOSTER_SDK_ARCH}/libbooster_robotics_sdk.a" | CMake command / argument | Contributes set(BOOSTER_SDK_LIBRARY "${BOOSTER_SDK_ROOT}/lib/${BOOSTER_SDK_ARCH}/libbooster_robotics_sdk.a" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 12 | CACHE FILEPATH "Booster Robotics SDK archive for the target architecture") | CMake command / argument | Contributes CACHE FILEPATH "Booster Robotics SDK archive for the target architecture") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 13 | if(NOT EXISTS "${BOOSTER_SDK_LIBRARY}") | CMake command / argument | Contributes if(NOT EXISTS "${BOOSTER_SDK_LIBRARY}") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 14 | message(FATAL_ERROR "Booster SDK library not found: ${BOOSTER_SDK_LIBRARY}") | CMake command / argument | Contributes message(FATAL_ERROR "Booster SDK library not found: ${BOOSTER_SDK_LIBRARY}") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 15 | endif() | CMake command / argument | Contributes endif() to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |


### Source group config

<a id="f-e76d71ba39eb04"></a>

#### 10.232 Booster_T2/config/booster_env.sh

- Package and format — · bash · mode depends on caller. 11 lines.
- Role booster env — Project parameter or runtime configuration.
- Entry Bash script or sourced environment.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```bash
    1  #!/usr/bin/env bash
    2  
    3  export BOOSTER_ROOT="$HOME/robot_project/booster_t2"
    4  export BOOSTER_OFFLINE_ROOT="$HOME/robot_project/offline packages"
    5  
    6  export BOOSTER_SDK_ROOT="$BOOSTER_ROOT/sdk"
    7  export BOOSTER_PYTHON_ROOT="$BOOSTER_ROOT/sdk_python"
    8  
    9  export BOOSTER_LOG_ROOT="$BOOSTER_ROOT/logs"
   10  export BOOSTER_DATA_ROOT="$BOOSTER_ROOT/data"
   11  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env bash | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | export BOOSTER_ROOT="$HOME/robot_project/booster_t2" | Shell command / continuation | Assembles or runs export BOOSTER_ROOT="$HOME/robot_project/booster_t2". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 4 | export BOOSTER_OFFLINE_ROOT="$HOME/robot_project/offline packages" | Shell command / continuation | Assembles or runs export BOOSTER_OFFLINE_ROOT="$HOME/robot_project/offline packages". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | export BOOSTER_SDK_ROOT="$BOOSTER_ROOT/sdk" | Shell command / continuation | Assembles or runs export BOOSTER_SDK_ROOT="$BOOSTER_ROOT/sdk". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 7 | export BOOSTER_PYTHON_ROOT="$BOOSTER_ROOT/sdk_python" | Shell command / continuation | Assembles or runs export BOOSTER_PYTHON_ROOT="$BOOSTER_ROOT/sdk_python". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | export BOOSTER_LOG_ROOT="$BOOSTER_ROOT/logs" | Shell command / continuation | Assembles or runs export BOOSTER_LOG_ROOT="$BOOSTER_ROOT/logs". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 10 | export BOOSTER_DATA_ROOT="$BOOSTER_ROOT/data" | Shell command / continuation | Assembles or runs export BOOSTER_DATA_ROOT="$BOOSTER_ROOT/data". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-d15fba648961e8"></a>

#### 10.233 Booster_T2/config/booster_profiles.conf

- Package and format — · ini · mode depends on caller. 30 lines.
- Role booster profiles — Project parameter or runtime configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```ini
    1  # Booster T2 startup profiles
    2  #
    3  # Format:
    4  #
    5  # [profile]
    6  # key=value
    7  #
    8  # NOTE:
    9  # real-readonly and real-command are hardware-pending.
   10  
   11  [mock]
   12  network_interface=
   13  robot_name=
   14  domain_id=0
   15  enable_hardware=false
   16  enable_commands=false
   17  
   18  [real-readonly]
   19  network_interface=
   20  robot_name=
   21  domain_id=0
   22  enable_hardware=true
   23  enable_commands=false
   24  
   25  [real-command]
   26  network_interface=
   27  robot_name=
   28  domain_id=0
   29  enable_hardware=true
   30  enable_commands=true
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # Booster T2 startup profiles | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | # Format: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | # [profile] | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | # key=value | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | # NOTE: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | # real-readonly and real-command are hardware-pending. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | [mock] | Statement / continuation | Contributes [mock] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | network_interface= | Configuration field | Sets network_interface to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | robot_name= | Configuration field | Sets robot_name to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | domain_id=0 | Configuration field | Sets domain_id to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | enable_hardware=false | Configuration field | Sets enable_hardware to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | enable_commands=false | Configuration field | Sets enable_commands to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | [real-readonly] | Statement / continuation | Contributes [real-readonly] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | network_interface= | Configuration field | Sets network_interface to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | robot_name= | Configuration field | Sets robot_name to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | domain_id=0 | Configuration field | Sets domain_id to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | enable_hardware=true | Configuration field | Sets enable_hardware to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | enable_commands=false | Configuration field | Sets enable_commands to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | [real-command] | Statement / continuation | Contributes [real-command] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | network_interface= | Configuration field | Sets network_interface to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | robot_name= | Configuration field | Sets robot_name to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | domain_id=0 | Configuration field | Sets domain_id to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | enable_hardware=true | Configuration field | Sets enable_hardware to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | enable_commands=true | Configuration field | Sets enable_commands to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |


### Source group dashboard

<a id="f-2d63ae96971860"></a>

#### 10.234 Booster_T2/dashboard/.gitignore

- Package and format — · text · mode depends on caller. 5 lines.
- Role .gitignore — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  backend/.venv/
    2  backend/.pytest_cache/
    3  **/__pycache__/
    4  frontend/node_modules/
    5  frontend/dist/
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | backend/.venv/ | Statement / continuation | Contributes backend/.venv/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | backend/.pytest_cache/ | Statement / continuation | Contributes backend/.pytest_cache/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | **/__pycache__/ | Statement / continuation | Contributes **/__pycache__/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | frontend/node_modules/ | Statement / continuation | Contributes frontend/node_modules/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | frontend/dist/ | Statement / continuation | Contributes frontend/dist/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-21f87c7e7b212d"></a>

#### 10.235 Booster_T2/dashboard/backend/app/__init__.py

- Package and format — · python · dashboard Python service. 3 lines.
- Role Shared robot dashboard backend (Booster T2, Unitree R1)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  """Shared robot dashboard backend (Booster T2, Unitree R1)."""
    2  
    3  __version__ = "0.1.0"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Shared robot dashboard backend (Booster T2, Unitree R1).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | __version__ = "0.1.0" | Assignment / annotation | Updates __version__ from '0.1.0'. | Evaluated in module / file scope; state changes may affect later calls. | __version__ |

<a id="f-24bd635d3c796d"></a>

#### 10.236 Booster_T2/dashboard/backend/app/api/__init__.py

- Package and format — · python · dashboard Python service. 1 lines.
- Role init — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-d3f68ac7172edc"></a>

#### 10.237 Booster_T2/dashboard/backend/app/api/ai.py

- Package and format — · python · dashboard Python service. 21 lines.
- Role AI endpoint: the robot's AI conversation (read-only)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/models/ai.py](part_036.md#f-4aee6b9d0e4589), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](part_040.md#f-6bb586a2303358).
- Definitions state L20.

**Original source with line numbers**

```python
    1  """AI endpoint: the robot's AI conversation (read-only).
    2  
    3  Served by the telemetry path of the robot whose runtime the backend attached,
    4  through its adapter. There is no canonical robot-scoped form yet (Stage 06
    5  gap G27: the capability that gates it is undecided).
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from fastapi import APIRouter, Depends, Query
   11  
   12  from app.api.deps import get_services
   13  from app.models.ai import AiState
   14  from app.services.container import Services
   15  
   16  router = APIRouter(prefix="/ai", tags=["ai"])
   17  
   18  
   19  @router.get("/state", response_model=AiState)
   20  def state(limit: int = Query(100, ge=1, le=200), services: Services = Depends(get_services)) -> AiState:
   21      return services.robots.telemetry(services.feed_robot_id).ai_state(limit)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """AI endpoint: the robot's AI conversation (read-only). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Served by the telemetry path of the robot whose runtime the backend attached, | Statement / continuation | Contributes Served by the telemetry path of the robot whose runtime the backend attached, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | through its adapter. There is no canonical robot-scoped form yet (Stage 06 | Statement / continuation | Contributes through its adapter. There is no canonical robot-scoped form yet (Stage 06 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | gap G27: the capability that gates it is undecided). | Statement / continuation | Contributes gap G27: the capability that gates it is undecided). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from fastapi import APIRouter, Depends, Query | Python import | from fastapi import APIRouter, Depends, Query | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.models.ai import AiState | Python import | from app.models.ai import AiState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | router = APIRouter(prefix="/ai", tags=["ai"]) | Assignment / annotation | Updates router from APIRouter(prefix='/ai', tags=['ai']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | @router.get("/state", response_model=AiState) | Function or method call | Applies router.get to '/state'. | Runs when module / file scope reaches the expression. | router.get |
| 20 | def state(limit: int = Query(100, ge=1, le=200), services: Services = Depends(get_services)) -&gt; AiState: | Function definition | Binds state with arguments limit: int=Query(100, ge=1, le=200), services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | state |
| 21 | return services.robots.telemetry(services.feed_robot_id).ai_state(limit) | Return | Exits with services.robots.telemetry(services.feed_robot_id).ai_state(limit). | Control and any result return to the caller. | Caller |

<a id="f-a7c0d68f6a4d1c"></a>

#### 10.238 Booster_T2/dashboard/backend/app/api/config.py

- Package and format — · python · dashboard Python service. 143 lines.
- Role config — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/api/status.py](#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/config.py](part_036.md#f-6c99e62fb7c914), [Booster_T2/dashboard/backend/app/robots/booster_t2/config.py](part_038.md#f-84ec4e0967b45c), [Booster_T2/dashboard/backend/app/robots/unitree_r1/config.py](part_040.md#f-981096676fe3e9), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/config/persistence.py](#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3).
- Definitions config L36, config_schema L111, config_change L117, config_export L123, config_import_preview L129, config_import_apply L135, config_rollback L141.

**Original source with line numbers**

```python
    1  from __future__ import annotations
    2  
    3  import os
    4  import socket
    5  
    6  from fastapi import APIRouter, Depends
    7  
    8  from app import __version__
    9  from app.api.deps import get_services
   10  from app.models.api import (
   11      DashboardConfig,
   12      ExecutionConfig,
   13      NetworkConfig,
   14      RobotTopicConfig,
   15      SystemIdentity,
   16      TeleopDefaultsModel,
   17      TopicConfig,
   18  )
   19  from app.models.config import (
   20      ConfigChangeResult,
   21      ConfigExport,
   22      ConfigImportApply,
   23      ConfigImportPreview,
   24      ConfigImportRequest,
   25      ConfigPatch,
   26      ConfigRollback,
   27      ConfigView,
   28  )
   29  from app.models.status import LocomotionLimitsModel
   30  from app.services.container import Services
   31  
   32  router = APIRouter(tags=["config"])
   33  
   34  
   35  @router.get("/config", response_model=DashboardConfig)
   36  def config(services: Services = Depends(get_services)) -> DashboardConfig:
   37      """Legacy read-only view (Stage 03 / 05; mixed scope, G25). The robot-neutral model is
   38      ``GET /api/config/schema`` (Stage 31); limits and execution gates are never writable."""
   39      s = services.settings
   40      t = s.topics
   41      # Robot-specific facts come from the attached robot's adapter and paths.
   42      # The topic, limit and variant fields below are still the Booster feed's
   43      # settings (mixed scope, gap G25: split per robot in Stage 39).
   44      adapter = services.robots.resolve(services.feed_robot_id)
   45      descriptor = adapter.descriptor
   46      catalog = services.robots.motions(services.feed_robot_id).catalog()
   47      return DashboardConfig(
   48          version=__version__,
   49          # Robot of the configured feed: scopes the robot-specific fields only.
   50          feed_robot_id=services.status.robot_id,
   51          identity=SystemIdentity(
   52              robot_model=descriptor.name,
   53              robot_variant="T2 · 31 DoF",
   54              sdk=descriptor.manufacturer,
   55              # ROS_DISTRO is set when ROS 2 is sourced; Humble is the project target.
   56              ros_distro=f"ROS 2 {os.environ.get('ROS_DISTRO', 'humble').capitalize()}",
   57              workstation=socket.gethostname(),
   58          ),
   59          mode=services.status.source,
   60          mock_scenario=s.mock_scenario if s.mock_mode else None,
   61          telemetry_hz=services.config.effective("dashboard.telemetry_hz"),
   62          ros_domain_id=s.ros_domain_id,
   63          ros_namespace=s.ros_namespace,
   64          topics=TopicConfig(
   65              bridge_status=t.bridge_status,
   66              bridge_capabilities=t.bridge_capabilities,
   67              teleop_status=t.teleop_status,
   68              teleop_cmd_vel=t.teleop_cmd_vel,
   69              teleop_deadman=t.teleop_deadman,
   70              teleop_execute_enable=t.teleop_execute_enable,
   71          ),
   72          limits=LocomotionLimitsModel(
   73              vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max
   74          ),
   75          # Live-editable Booster teleop step defaults (Stage 31): the effective values.
   76          teleop_defaults=TeleopDefaultsModel(**{a: services.config.effective(f"{services.feed_robot_id}.teleop_defaults.{a}")
   77                                                 for a in ("vx", "vy", "vyaw")}),
   78          teleop_watchdog_ms=s.teleop_watchdog_ms,
   79          deadman_lease_ms=s.deadman_lease_ms,
   80          stale_thresholds_ms={
   81              "bridge_status": s.bridge_stale_ms,
   82              "bridge_capabilities": s.capabilities_stale_ms,
   83              "teleop_status": s.teleop_stale_ms,
   84              "robot_state": s.robot_stale_ms,
   85              "robot_states": s.robot_states_stale_ms,
   86          },
   87          log_buffer_size=s.log_buffer_size,
   88          robot_topics=RobotTopicConfig(
   89              low_state=s.robot_topics.low_state,
   90              robot_states=s.robot_topics.robot_states,
   91              odometer=s.robot_topics.odometer,
   92              fall_down=s.robot_topics.fall_down,
   93              ai_subtitle=s.robot_topics.ai_subtitle,
   94          ),
   95          robot_summary_hz=s.robot_summary_hz,
   96          network=NetworkConfig(
   97              host=s.host,
   98              port=s.port,
   99              local_only=s.host in {"127.0.0.1", "::1", "localhost"},
  100              rmw_implementation=os.environ.get("RMW_IMPLEMENTATION") or None,
  101          ),
  102          execution=ExecutionConfig(
  103              physical_execution_enabled=adapter.runtime_status().physical_commands_enabled,
  104              motion_execution_path=catalog.execution.software_execution,
  105              detail=catalog.execution.detail,
  106          ),
  107      )
  108  
  109  
  110  @router.get("/config/schema", response_model=ConfigView)
  111  def config_schema(services: Services = Depends(get_services)) -> ConfigView:
  112      """Every configuration field by domain (dashboard, common, each robot, protected) with source and mutability."""
  113      return services.config.view()
  114  
  115  
  116  @router.patch("/config/values", response_model=ConfigChangeResult)
  117  def config_change(body: ConfigPatch, services: Services = Depends(get_services)) -> ConfigChangeResult:
  118      """Change editable fields from a named revision; all or nothing; protected facts are never accepted."""
  119      return services.config.patch(body)
  120  
  121  
  122  @router.get("/config/export", response_model=ConfigExport)
  123  def config_export(services: Services = Depends(get_services)) -> ConfigExport:
  124      """Persisted settings that are safe to move (no secret, runtime fact or safety state)."""
  125      return services.config.export()
  126  
  127  
  128  @router.post("/config/import/preview", response_model=ConfigImportPreview)
  129  def config_import_preview(body: ConfigImportRequest, services: Services = Depends(get_services)) -> ConfigImportPreview:
  130      """What an import would change, and what it refuses. Changes nothing."""
  131      return services.config.import_preview(body)
  132  
  133  
  134  @router.post("/config/import/apply", response_model=ConfigChangeResult)
  135  def config_import_apply(body: ConfigImportApply, services: Services = Depends(get_services)) -> ConfigChangeResult:
  136      """Apply a previewed import from a named revision: all or nothing."""
  137      return services.config.import_apply(body)
  138  
  139  
  140  @router.post("/config/rollback", response_model=ConfigChangeResult)
  141  def config_rollback(body: ConfigRollback, services: Services = Depends(get_services)) -> ConfigChangeResult:
  142      """Restore the previous persisted configuration (validated) from a named revision."""
  143      return services.config.rollback(body)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import socket | Python import | import socket | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | from fastapi import APIRouter, Depends | Python import | from fastapi import APIRouter, Depends | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from app import __version__ | Python import | from app import __version__ | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from app.models.api import ( | Python import | from app.models.api import DashboardConfig, ExecutionConfig, NetworkConfig, RobotTopicConfig, SystemIdentity, TeleopDefaultsModel, TopicConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | DashboardConfig, | Statement / continuation | Contributes DashboardConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ExecutionConfig, | Statement / continuation | Contributes ExecutionConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | NetworkConfig, | Statement / continuation | Contributes NetworkConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | RobotTopicConfig, | Statement / continuation | Contributes RobotTopicConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | SystemIdentity, | Statement / continuation | Contributes SystemIdentity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | TeleopDefaultsModel, | Statement / continuation | Contributes TeleopDefaultsModel, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | TopicConfig, | Statement / continuation | Contributes TopicConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | from app.models.config import ( | Python import | from app.models.config import ConfigChangeResult, ConfigExport, ConfigImportApply, ConfigImportPreview, ConfigImportRequest, ConfigPatch, ConfigRollback, ConfigView | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | ConfigChangeResult, | Statement / continuation | Contributes ConfigChangeResult, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ConfigExport, | Statement / continuation | Contributes ConfigExport, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ConfigImportApply, | Statement / continuation | Contributes ConfigImportApply, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | ConfigImportPreview, | Statement / continuation | Contributes ConfigImportPreview, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ConfigImportRequest, | Statement / continuation | Contributes ConfigImportRequest, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ConfigPatch, | Statement / continuation | Contributes ConfigPatch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ConfigRollback, | Statement / continuation | Contributes ConfigRollback, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | ConfigView, | Statement / continuation | Contributes ConfigView, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | from app.models.status import LocomotionLimitsModel | Python import | from app.models.status import LocomotionLimitsModel | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | router = APIRouter(tags=["config"]) | Assignment / annotation | Updates router from APIRouter(tags=['config']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | @router.get("/config", response_model=DashboardConfig) | Function or method call | Applies router.get to '/config'. | Runs when module / file scope reaches the expression. | router.get |
| 36 | def config(services: Services = Depends(get_services)) -&gt; DashboardConfig: | Function definition | Binds config with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | config |
| 37 | """Legacy read-only view (Stage 03 / 05; mixed scope, G25). The robot-neutral model is | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 38 | ``GET /api/config/schema`` (Stage 31); limits and execution gates are never writable.""" | Statement / continuation | Contributes ``GET /api/config/schema`` (Stage 31); limits and execution gates are never writable.""" to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 39 | s = services.settings | Assignment / annotation | Updates s from services.settings. | Evaluated in config; state changes may affect later calls. | s |
| 40 | t = s.topics | Assignment / annotation | Updates t from s.topics. | Evaluated in config; state changes may affect later calls. | t |
| 41 | # Robot-specific facts come from the attached robot's adapter and paths. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | # The topic, limit and variant fields below are still the Booster feed's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | # settings (mixed scope, gap G25: split per robot in Stage 39). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | adapter = services.robots.resolve(services.feed_robot_id) | Assignment / annotation | Updates adapter from services.robots.resolve(services.feed_robot_id). | Evaluated in config; state changes may affect later calls. | adapter |
| 45 | descriptor = adapter.descriptor | Assignment / annotation | Updates descriptor from adapter.descriptor. | Evaluated in config; state changes may affect later calls. | descriptor |
| 46 | catalog = services.robots.motions(services.feed_robot_id).catalog() | Assignment / annotation | Updates catalog from services.robots.motions(services.feed_robot_id).catalog(). | Evaluated in config; state changes may affect later calls. | catalog |
| 47 | return DashboardConfig( | Return | Exits with DashboardConfig(version=__version__, feed_robot_id=services.status.robot_id, identity=SystemIdentity(robot_model=descriptor.name, robot_variant=…. | Control and any result return to the caller. | Caller |
| 48 | version=__version__, | Statement / continuation | Contributes version=__version__, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 49 | # Robot of the configured feed: scopes the robot-specific fields only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | feed_robot_id=services.status.robot_id, | Statement / continuation | Contributes feed_robot_id=services.status.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 51 | identity=SystemIdentity( | Function or method call | Applies SystemIdentity to the configured arguments. | Runs when config reaches the expression. | SystemIdentity |
| 52 | robot_model=descriptor.name, | Statement / continuation | Contributes robot_model=descriptor.name, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 53 | robot_variant="T2 · 31 DoF", | Statement / continuation | Contributes robot_variant="T2 · 31 DoF", to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 54 | sdk=descriptor.manufacturer, | Statement / continuation | Contributes sdk=descriptor.manufacturer, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 55 | # ROS_DISTRO is set when ROS 2 is sourced; Humble is the project target. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | ros_distro=f"ROS 2 {os.environ.get('ROS_DISTRO', 'humble').capitalize()}", | Function or method call | Applies os.environ.get('ROS_DISTRO', 'humble').capitalize to the configured arguments. | Runs when config reaches the expression. | os.environ.get('ROS_DISTRO', 'humble').capitalize |
| 57 | workstation=socket.gethostname(), | Function or method call | Applies socket.gethostname to the configured arguments. | Runs when config reaches the expression. | socket.gethostname |
| 58 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | mode=services.status.source, | Statement / continuation | Contributes mode=services.status.source, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 60 | mock_scenario=s.mock_scenario if s.mock_mode else None, | Statement / continuation | Contributes mock_scenario=s.mock_scenario if s.mock_mode else None, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 61 | telemetry_hz=services.config.effective("dashboard.telemetry_hz"), | Function or method call | Applies services.config.effective to 'dashboard.telemetry_hz'. | Runs when config reaches the expression. | services.config.effective |
| 62 | ros_domain_id=s.ros_domain_id, | Statement / continuation | Contributes ros_domain_id=s.ros_domain_id, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 63 | ros_namespace=s.ros_namespace, | Statement / continuation | Contributes ros_namespace=s.ros_namespace, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 64 | topics=TopicConfig( | Function or method call | Applies TopicConfig to the configured arguments. | Runs when config reaches the expression. | TopicConfig |
| 65 | bridge_status=t.bridge_status, | Statement / continuation | Contributes bridge_status=t.bridge_status, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 66 | bridge_capabilities=t.bridge_capabilities, | Statement / continuation | Contributes bridge_capabilities=t.bridge_capabilities, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 67 | teleop_status=t.teleop_status, | Statement / continuation | Contributes teleop_status=t.teleop_status, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 68 | teleop_cmd_vel=t.teleop_cmd_vel, | Statement / continuation | Contributes teleop_cmd_vel=t.teleop_cmd_vel, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 69 | teleop_deadman=t.teleop_deadman, | Statement / continuation | Contributes teleop_deadman=t.teleop_deadman, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 70 | teleop_execute_enable=t.teleop_execute_enable, | Statement / continuation | Contributes teleop_execute_enable=t.teleop_execute_enable, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 71 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | limits=LocomotionLimitsModel( | Function or method call | Applies LocomotionLimitsModel to the configured arguments. | Runs when config reaches the expression. | LocomotionLimitsModel |
| 73 | vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max | Statement / continuation | Contributes vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 74 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | # Live-editable Booster teleop step defaults (Stage 31): the effective values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | teleop_defaults=TeleopDefaultsModel(**{a: services.config.effective(f"{services.feed_robot_id}.teleop_defaults.{a}") | Function or method call | Applies TeleopDefaultsModel to the configured arguments. | Runs when config reaches the expression. | TeleopDefaultsModel |
| 77 | for a in ("vx", "vy", "vyaw")}), | Statement / continuation | Contributes for a in ("vx", "vy", "vyaw")}), to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 78 | teleop_watchdog_ms=s.teleop_watchdog_ms, | Statement / continuation | Contributes teleop_watchdog_ms=s.teleop_watchdog_ms, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 79 | deadman_lease_ms=s.deadman_lease_ms, | Statement / continuation | Contributes deadman_lease_ms=s.deadman_lease_ms, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 80 | stale_thresholds_ms={ | Statement / continuation | Contributes stale_thresholds_ms={ to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 81 | "bridge_status": s.bridge_stale_ms, | Statement / continuation | Contributes "bridge_status": s.bridge_stale_ms, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 82 | "bridge_capabilities": s.capabilities_stale_ms, | Statement / continuation | Contributes "bridge_capabilities": s.capabilities_stale_ms, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 83 | "teleop_status": s.teleop_stale_ms, | Statement / continuation | Contributes "teleop_status": s.teleop_stale_ms, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 84 | "robot_state": s.robot_stale_ms, | Statement / continuation | Contributes "robot_state": s.robot_stale_ms, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 85 | "robot_states": s.robot_states_stale_ms, | Statement / continuation | Contributes "robot_states": s.robot_states_stale_ms, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 86 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | log_buffer_size=s.log_buffer_size, | Statement / continuation | Contributes log_buffer_size=s.log_buffer_size, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 88 | robot_topics=RobotTopicConfig( | Function or method call | Applies RobotTopicConfig to the configured arguments. | Runs when config reaches the expression. | RobotTopicConfig |
| 89 | low_state=s.robot_topics.low_state, | Statement / continuation | Contributes low_state=s.robot_topics.low_state, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 90 | robot_states=s.robot_topics.robot_states, | Statement / continuation | Contributes robot_states=s.robot_topics.robot_states, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 91 | odometer=s.robot_topics.odometer, | Statement / continuation | Contributes odometer=s.robot_topics.odometer, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 92 | fall_down=s.robot_topics.fall_down, | Statement / continuation | Contributes fall_down=s.robot_topics.fall_down, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 93 | ai_subtitle=s.robot_topics.ai_subtitle, | Statement / continuation | Contributes ai_subtitle=s.robot_topics.ai_subtitle, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 94 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | robot_summary_hz=s.robot_summary_hz, | Statement / continuation | Contributes robot_summary_hz=s.robot_summary_hz, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 96 | network=NetworkConfig( | Function or method call | Applies NetworkConfig to the configured arguments. | Runs when config reaches the expression. | NetworkConfig |
| 97 | host=s.host, | Statement / continuation | Contributes host=s.host, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 98 | port=s.port, | Statement / continuation | Contributes port=s.port, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 99 | local_only=s.host in {"127.0.0.1", "::1", "localhost"}, | Statement / continuation | Contributes local_only=s.host in {"127.0.0.1", "::1", "localhost"}, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 100 | rmw_implementation=os.environ.get("RMW_IMPLEMENTATION") or None, | Function or method call | Applies os.environ.get to 'RMW_IMPLEMENTATION'. | Runs when config reaches the expression. | os.environ.get |
| 101 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | execution=ExecutionConfig( | Function or method call | Applies ExecutionConfig to the configured arguments. | Runs when config reaches the expression. | ExecutionConfig |
| 103 | physical_execution_enabled=adapter.runtime_status().physical_commands_enabled, | Function or method call | Applies adapter.runtime_status to the configured arguments. | Runs when config reaches the expression. | adapter.runtime_status |
| 104 | motion_execution_path=catalog.execution.software_execution, | Statement / continuation | Contributes motion_execution_path=catalog.execution.software_execution, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 105 | detail=catalog.execution.detail, | Statement / continuation | Contributes detail=catalog.execution.detail, to the surrounding expression, declaration or configuration. | Interpreted in config; effects depend on adjacent lines. | Enclosing construct |
| 106 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | @router.get("/config/schema", response_model=ConfigView) | Function or method call | Applies router.get to '/config/schema'. | Runs when module / file scope reaches the expression. | router.get |
| 111 | def config_schema(services: Services = Depends(get_services)) -&gt; ConfigView: | Function definition | Binds config_schema with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | config_schema |
| 112 | """Every configuration field by domain (dashboard, common, each robot, protected) with source and mutability.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 113 | return services.config.view() | Return | Exits with services.config.view(). | Control and any result return to the caller. | Caller |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | @router.patch("/config/values", response_model=ConfigChangeResult) | Function or method call | Applies router.patch to '/config/values'. | Runs when module / file scope reaches the expression. | router.patch |
| 117 | def config_change(body: ConfigPatch, services: Services = Depends(get_services)) -&gt; ConfigChangeResult: | Function definition | Binds config_change with arguments body: ConfigPatch, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | config_change |
| 118 | """Change editable fields from a named revision; all or nothing; protected facts are never accepted.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 119 | return services.config.patch(body) | Return | Exits with services.config.patch(body). | Control and any result return to the caller. | Caller |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | @router.get("/config/export", response_model=ConfigExport) | Function or method call | Applies router.get to '/config/export'. | Runs when module / file scope reaches the expression. | router.get |
| 123 | def config_export(services: Services = Depends(get_services)) -&gt; ConfigExport: | Function definition | Binds config_export with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | config_export |
| 124 | """Persisted settings that are safe to move (no secret, runtime fact or safety state).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 125 | return services.config.export() | Return | Exits with services.config.export(). | Control and any result return to the caller. | Caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | @router.post("/config/import/preview", response_model=ConfigImportPreview) | Function or method call | Applies router.post to '/config/import/preview'. | Runs when module / file scope reaches the expression. | router.post |
| 129 | def config_import_preview(body: ConfigImportRequest, services: Services = Depends(get_services)) -&gt; ConfigImportPreview: | Function definition | Binds config_import_preview with arguments body: ConfigImportRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | config_import_preview |
| 130 | """What an import would change, and what it refuses. Changes nothing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 131 | return services.config.import_preview(body) | Return | Exits with services.config.import_preview(body). | Control and any result return to the caller. | Caller |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | @router.post("/config/import/apply", response_model=ConfigChangeResult) | Function or method call | Applies router.post to '/config/import/apply'. | Runs when module / file scope reaches the expression. | router.post |
| 135 | def config_import_apply(body: ConfigImportApply, services: Services = Depends(get_services)) -&gt; ConfigChangeResult: | Function definition | Binds config_import_apply with arguments body: ConfigImportApply, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | config_import_apply |
| 136 | """Apply a previewed import from a named revision: all or nothing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 137 | return services.config.import_apply(body) | Return | Exits with services.config.import_apply(body). | Control and any result return to the caller. | Caller |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | @router.post("/config/rollback", response_model=ConfigChangeResult) | Function or method call | Applies router.post to '/config/rollback'. | Runs when module / file scope reaches the expression. | router.post |
| 141 | def config_rollback(body: ConfigRollback, services: Services = Depends(get_services)) -&gt; ConfigChangeResult: | Function definition | Binds config_rollback with arguments body: ConfigRollback, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | config_rollback |
| 142 | """Restore the previous persisted configuration (validated) from a named revision.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 143 | return services.config.rollback(body) | Return | Exits with services.config.rollback(body). | Control and any result return to the caller. | Caller |

<a id="f-e81d3780576c3a"></a>

#### 10.239 Booster_T2/dashboard/backend/app/api/deps.py

- Package and format — · python · dashboard Python service. 11 lines.
- Role FastAPI dependency helpers..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/ai.py](#f-d3f68ac7172edc), [Booster_T2/dashboard/backend/app/api/config.py](#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/api/faces.py](#f-66fdd3a4e85c36), [Booster_T2/dashboard/backend/app/api/health.py](#f-52b789ed316865), [Booster_T2/dashboard/backend/app/api/logs.py](#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/motions.py](#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/replay.py](#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/robots.py](#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](#f-645f324708635c), [Booster_T2/dashboard/backend/app/api/teleop.py](#f-0d81e68e754ebd).
- Definitions get_services L10.

**Original source with line numbers**

```python
    1  """FastAPI dependency helpers."""
    2  
    3  from __future__ import annotations
    4  
    5  from fastapi import Request
    6  
    7  from app.services.container import Services
    8  
    9  
   10  def get_services(request: Request) -> Services:
   11      return request.app.state.services
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """FastAPI dependency helpers.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from fastapi import Request | Python import | from fastapi import Request | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | def get_services(request: Request) -&gt; Services: | Function definition | Binds get_services with arguments request: Request . | Defines the callable during module or class initialization; body runs on invocation. | get_services |
| 11 | return request.app.state.services | Return | Exits with request.app.state.services. | Control and any result return to the caller. | Caller |

<a id="f-73a6e8251fb8f0"></a>

#### 10.240 Booster_T2/dashboard/backend/app/api/errors.py

- Package and format — · python · dashboard Python service. 70 lines.
- Role Common error responses (Stage 06)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c).
- Referenced by [Booster_T2/dashboard/backend/app/api/logs.py](#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/api/simulation.py](#f-06778b3fefcdc5), [Booster_T2/dashboard/backend/app/config/persistence.py](#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d), [Booster_T2/dashboard/backend/tests/test_perception_runtime.py](part_047.md#f-324632eb29fb07), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions error_response L34, _location L42, install_error_handlers L46, _problem L48, _validation L52, _http L62.

**Original source with line numbers**

```python
    1  """Common error responses (Stage 06).
    2  
    3  Every API failure is ``{"detail": ApiErrorBody}``:
    4  
    5  * ``ApiProblem`` (and its domain subclasses) from the services;
    6  * request validation errors, as ``INVALID_REQUEST`` without echoing the raw
    7    input (NaN/inf input would not serialize and turn a 422 into a 500);
    8  * any other HTTP error (unknown path, wrong method), wrapped with a code
    9    derived from its status.
   10  
   11  The local-only middleware writes the same shape for its 403 (``LOCAL_ONLY``).
   12  """
   13  
   14  from __future__ import annotations
   15  
   16  from typing import Any
   17  
   18  from fastapi import FastAPI, Request
   19  from fastapi.exceptions import RequestValidationError
   20  from fastapi.responses import JSONResponse
   21  from starlette.exceptions import HTTPException as StarletteHTTPException
   22  
   23  from app.models.common import RETRYABLE_CODES, ApiErrorBody, ApiErrorResponse, ErrorCode
   24  from app.services.errors import ApiProblem
   25  
   26  # OpenAPI: the error statuses an /api route can return, all with one body.
   27  ERROR_RESPONSES: dict[int | str, dict[str, Any]] = {
   28      status: {"model": ApiErrorResponse} for status in (400, 404, 409, 422, 501, 503)
   29  }
   30  
   31  _CODE_BY_STATUS = {404: ErrorCode.NOT_FOUND, 405: ErrorCode.METHOD_NOT_ALLOWED, 422: ErrorCode.INVALID_REQUEST}
   32  
   33  
   34  def error_response(body: ApiErrorBody, status_code: int, headers: dict[str, str] | None = None) -> JSONResponse:
   35      return JSONResponse(
   36          status_code=status_code,
   37          content={"detail": body.model_dump(mode="json")},
   38          headers=headers,
   39      )
   40  
   41  
   42  def _location(loc: Any) -> str:
   43      return ".".join(str(part) for part in loc)
   44  
   45  
   46  def install_error_handlers(app: FastAPI) -> None:
   47      @app.exception_handler(ApiProblem)
   48      async def _problem(_: Request, exc: ApiProblem) -> JSONResponse:
   49          return error_response(exc.body(), exc.status_code)
   50  
   51      @app.exception_handler(RequestValidationError)
   52      async def _validation(_: Request, exc: RequestValidationError) -> JSONResponse:
   53          errors = [
   54              {"loc": list(err.get("loc", ())), "msg": err.get("msg", ""), "type": err.get("type", "")}
   55              for err in exc.errors()
   56          ]
   57          message = "; ".join(f"{_location(e['loc'])}: {e['msg']}" for e in errors) or "Invalid request"
   58          body = ApiErrorBody(code=ErrorCode.INVALID_REQUEST, message=message, details={"errors": errors})
   59          return error_response(body, 422)
   60  
   61      @app.exception_handler(StarletteHTTPException)
   62      async def _http(_: Request, exc: StarletteHTTPException) -> JSONResponse:
   63          code = _CODE_BY_STATUS.get(exc.status_code, ErrorCode.HTTP_ERROR)
   64          body = ApiErrorBody(
   65              code=code,
   66              message=exc.detail if isinstance(exc.detail, str) else "Request failed",
   67              retryable=code in RETRYABLE_CODES,
   68              details=None if code != ErrorCode.HTTP_ERROR else {"status": exc.status_code},
   69          )
   70          return error_response(body, exc.status_code, getattr(exc, "headers", None))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Common error responses (Stage 06). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Every API failure is ``{"detail": ApiErrorBody}``: | Statement / continuation | Contributes Every API failure is ``{"detail": ApiErrorBody}``: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * ``ApiProblem`` (and its domain subclasses) from the services; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * request validation errors, as ``INVALID_REQUEST`` without echoing the raw | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | input (NaN/inf input would not serialize and turn a 422 into a 500); | Statement / continuation | Contributes input (NaN/inf input would not serialize and turn a 422 into a 500); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | * any other HTTP error (unknown path, wrong method), wrapped with a code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | derived from its status. | Statement / continuation | Contributes derived from its status. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | The local-only middleware writes the same shape for its 403 (``LOCAL_ONLY``). | Statement / continuation | Contributes The local-only middleware writes the same shape for its 403 (``LOCAL_ONLY``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from typing import Any | Python import | from typing import Any | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from fastapi import FastAPI, Request | Python import | from fastapi import FastAPI, Request | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from fastapi.exceptions import RequestValidationError | Python import | from fastapi.exceptions import RequestValidationError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from fastapi.responses import JSONResponse | Python import | from fastapi.responses import JSONResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from starlette.exceptions import HTTPException as StarletteHTTPException | Python import | from starlette.exceptions import HTTPException as StarletteHTTPException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from app.models.common import RETRYABLE_CODES, ApiErrorBody, ApiErrorResponse, ErrorCode | Python import | from app.models.common import RETRYABLE_CODES, ApiErrorBody, ApiErrorResponse, ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | # OpenAPI: the error statuses an /api route can return, all with one body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | ERROR_RESPONSES: dict[int \| str, dict[str, Any]] = { | Assignment / annotation | Updates ERROR_RESPONSES from {status: {'model': ApiErrorResponse} for status in (400, 404, 409, 422, 501, 503)}. | Evaluated in module / file scope; state changes may affect later calls. | ERROR_RESPONSES |
| 28 | status: {"model": ApiErrorResponse} for status in (400, 404, 409, 422, 501, 503) | Statement / continuation | Contributes status: {"model": ApiErrorResponse} for status in (400, 404, 409, 422, 501, 503) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | _CODE_BY_STATUS = {404: ErrorCode.NOT_FOUND, 405: ErrorCode.METHOD_NOT_ALLOWED, 422: ErrorCode.INVALID_REQUEST} | Assignment / annotation | Updates _CODE_BY_STATUS from {404: ErrorCode.NOT_FOUND, 405: ErrorCode.METHOD_NOT_ALLOWED, 422: ErrorCode.INVALID_REQUEST}. | Evaluated in module / file scope; state changes may affect later calls. | _CODE_BY_STATUS |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def error_response(body: ApiErrorBody, status_code: int, headers: dict[str, str] \| None = None) -&gt; JSONResponse: | Function definition | Binds error_response with arguments body: ApiErrorBody, status_code: int, headers: dict[str, str] \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | error_response |
| 35 | return JSONResponse( | Return | Exits with JSONResponse(status_code=status_code, content={'detail': body.model_dump(mode='json')}, headers=headers). | Control and any result return to the caller. | Caller |
| 36 | status_code=status_code, | Statement / continuation | Contributes status_code=status_code, to the surrounding expression, declaration or configuration. | Interpreted in error_response; effects depend on adjacent lines. | Enclosing construct |
| 37 | content={"detail": body.model_dump(mode="json")}, | Function or method call | Applies body.model_dump to the configured arguments. | Runs when error_response reaches the expression. | body.model_dump |
| 38 | headers=headers, | Statement / continuation | Contributes headers=headers, to the surrounding expression, declaration or configuration. | Interpreted in error_response; effects depend on adjacent lines. | Enclosing construct |
| 39 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def _location(loc: Any) -&gt; str: | Function definition | Binds _location with arguments loc: Any . | Defines the callable during module or class initialization; body runs on invocation. | _location |
| 43 | return ".".join(str(part) for part in loc) | Return | Exits with '.'.join((str(part) for part in loc)). | Control and any result return to the caller. | Caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def install_error_handlers(app: FastAPI) -&gt; None: | Function definition | Binds install_error_handlers with arguments app: FastAPI . | Defines the callable during module or class initialization; body runs on invocation. | install_error_handlers |
| 47 | @app.exception_handler(ApiProblem) | Function or method call | Applies app.exception_handler to ApiProblem. | Runs when install_error_handlers reaches the expression. | app.exception_handler |
| 48 | async def _problem(_: Request, exc: ApiProblem) -&gt; JSONResponse: | Asynchronous function | Binds _problem with arguments _: Request, exc: ApiProblem . | Body runs when called; await points may yield to the event loop. | _problem |
| 49 | return error_response(exc.body(), exc.status_code) | Return | Exits with error_response(exc.body(), exc.status_code). | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | @app.exception_handler(RequestValidationError) | Function or method call | Applies app.exception_handler to RequestValidationError. | Runs when install_error_handlers reaches the expression. | app.exception_handler |
| 52 | async def _validation(_: Request, exc: RequestValidationError) -&gt; JSONResponse: | Asynchronous function | Binds _validation with arguments _: Request, exc: RequestValidationError . | Body runs when called; await points may yield to the event loop. | _validation |
| 53 | errors = [ | Assignment / annotation | Updates errors from [{'loc': list(err.get('loc', ())), 'msg': err.get('msg', ''), 'type': err.get('type', '')} for err in exc.errors()]. | Evaluated in install_error_handlers._validation; state changes may affect later calls. | errors |
| 54 | {"loc": list(err.get("loc", ())), "msg": err.get("msg", ""), "type": err.get("type", "")} | Function or method call | Applies list to err.get('loc', ()). | Runs when install_error_handlers._validation reaches the expression. | list |
| 55 | for err in exc.errors() | Function or method call | Applies exc.errors to the configured arguments. | Runs when install_error_handlers._validation reaches the expression. | exc.errors |
| 56 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | message = "; ".join(f"{_location(e['loc'])}: {e['msg']}" for e in errors) or "Invalid request" | Assignment / annotation | Updates message from '; '.join((f'{_location(e['loc'])}: {e['msg']}' for e in errors)) or 'Invalid request'. | Evaluated in install_error_handlers._validation; state changes may affect later calls. | message |
| 58 | body = ApiErrorBody(code=ErrorCode.INVALID_REQUEST, message=message, details={"errors": errors}) | Assignment / annotation | Updates body from ApiErrorBody(code=ErrorCode.INVALID_REQUEST, message=message, details={'errors': errors}). | Evaluated in install_error_handlers._validation; state changes may affect later calls. | body |
| 59 | return error_response(body, 422) | Return | Exits with error_response(body, 422). | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | @app.exception_handler(StarletteHTTPException) | Function or method call | Applies app.exception_handler to StarletteHTTPException. | Runs when install_error_handlers reaches the expression. | app.exception_handler |
| 62 | async def _http(_: Request, exc: StarletteHTTPException) -&gt; JSONResponse: | Asynchronous function | Binds _http with arguments _: Request, exc: StarletteHTTPException . | Body runs when called; await points may yield to the event loop. | _http |
| 63 | code = _CODE_BY_STATUS.get(exc.status_code, ErrorCode.HTTP_ERROR) | Assignment / annotation | Updates code from _CODE_BY_STATUS.get(exc.status_code, ErrorCode.HTTP_ERROR). | Evaluated in install_error_handlers._http; state changes may affect later calls. | code |
| 64 | body = ApiErrorBody( | Assignment / annotation | Updates body from ApiErrorBody(code=code, message=exc.detail if isinstance(exc.detail, str) else 'Request failed', retryable=code in RETRYABLE_CODES, details=None if code != Err…. | Evaluated in install_error_handlers._http; state changes may affect later calls. | body |
| 65 | code=code, | Statement / continuation | Contributes code=code, to the surrounding expression, declaration or configuration. | Interpreted in install_error_handlers._http; effects depend on adjacent lines. | Enclosing construct |
| 66 | message=exc.detail if isinstance(exc.detail, str) else "Request failed", | Function or method call | Applies isinstance to exc.detail, str. | Runs when install_error_handlers._http reaches the expression. | isinstance |
| 67 | retryable=code in RETRYABLE_CODES, | Statement / continuation | Contributes retryable=code in RETRYABLE_CODES, to the surrounding expression, declaration or configuration. | Interpreted in install_error_handlers._http; effects depend on adjacent lines. | Enclosing construct |
| 68 | details=None if code != ErrorCode.HTTP_ERROR else {"status": exc.status_code}, | Statement / continuation | Contributes details=None if code != ErrorCode.HTTP_ERROR else {"status": exc.status_code}, to the surrounding expression, declaration or configuration. | Interpreted in install_error_handlers._http; effects depend on adjacent lines. | Enclosing construct |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | return error_response(body, exc.status_code, getattr(exc, "headers", None)) | Return | Exits with error_response(body, exc.status_code, getattr(exc, 'headers', None)). | Control and any result return to the caller. | Caller |

<a id="f-66fdd3a4e85c36"></a>

#### 10.241 Booster_T2/dashboard/backend/app/api/faces.py

- Package and format — · python · dashboard Python service. 52 lines.
- Role Known people of face recognition (Face Recognition tab). Dashboard data, not a robot command..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/models/faces.py](part_036.md#f-af6df02de809e0), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/services/faces_service.py](part_041.md#f-b0fda48646630d).
- Definitions faces L16, rename_person L22, merge_person L28, delete_person L34, delete_sample L39, face_settings L45, sample_image L50.

**Original source with line numbers**

```python
    1  """Known people of face recognition (Face Recognition tab). Dashboard data, not a robot command."""
    2  
    3  from __future__ import annotations
    4  
    5  from fastapi import APIRouter, Depends
    6  from fastapi.responses import Response
    7  
    8  from app.api.deps import get_services
    9  from app.models.faces import FaceSettingsRequest, KnownPeople, KnownPerson, MergeRequest, RenameRequest
   10  from app.services.container import Services
   11  
   12  router = APIRouter(prefix="/faces", tags=["faces"])
   13  
   14  
   15  @router.get("", response_model=KnownPeople)
   16  def faces(services: Services = Depends(get_services)) -> KnownPeople:
   17      """Every known person ("Person N" until renamed) with their face samples."""
   18      return services.faces.people()
   19  
   20  
   21  @router.patch("/people/{person_id}", response_model=KnownPerson)
   22  def rename_person(person_id: int, body: RenameRequest, services: Services = Depends(get_services)) -> KnownPerson:
   23      """Renames a person; a name another person already has is refused (merge them instead)."""
   24      return services.faces.rename(person_id, body.name)
   25  
   26  
   27  @router.post("/people/{person_id}/merge", response_model=KnownPerson)
   28  def merge_person(person_id: int, body: MergeRequest, services: Services = Depends(get_services)) -> KnownPerson:
   29      """Moves every face sample of this person to ``into`` and deletes this person."""
   30      return services.faces.merge(person_id, body.into)
   31  
   32  
   33  @router.delete("/people/{person_id}", response_model=KnownPeople)
   34  def delete_person(person_id: int, services: Services = Depends(get_services)) -> KnownPeople:
   35      return services.faces.delete_person(person_id)
   36  
   37  
   38  @router.delete("/samples/{sample_id}", response_model=KnownPeople)
   39  def delete_sample(sample_id: int, services: Services = Depends(get_services)) -> KnownPeople:
   40      """Deletes one face sample (a wrong match); a person left without samples is deleted."""
   41      return services.faces.delete_sample(sample_id)
   42  
   43  
   44  @router.put("/settings", response_model=KnownPeople)
   45  def face_settings(body: FaceSettingsRequest, services: Services = Depends(get_services)) -> KnownPeople:
   46      return services.faces.set_auto_save(body.auto_save)
   47  
   48  
   49  @router.get("/samples/{sample_id}/image", response_class=Response)
   50  def sample_image(sample_id: int, services: Services = Depends(get_services)) -> Response:
   51      """One face sample (aligned crop, JPEG)."""
   52      return Response(content=services.faces.thumbnail(sample_id), media_type="image/jpeg", headers={"Cache-Control": "private, max-age=3600"})
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Known people of face recognition (Face Recognition tab). Dashboard data, not a robot command.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from fastapi import APIRouter, Depends | Python import | from fastapi import APIRouter, Depends | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from fastapi.responses import Response | Python import | from fastapi.responses import Response | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from app.models.faces import FaceSettingsRequest, KnownPeople, KnownPerson, MergeRequest, RenameRequest | Python import | from app.models.faces import FaceSettingsRequest, KnownPeople, KnownPerson, MergeRequest, RenameRequest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | router = APIRouter(prefix="/faces", tags=["faces"]) | Assignment / annotation | Updates router from APIRouter(prefix='/faces', tags=['faces']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | @router.get("", response_model=KnownPeople) | Function or method call | Applies router.get to ''. | Runs when module / file scope reaches the expression. | router.get |
| 16 | def faces(services: Services = Depends(get_services)) -&gt; KnownPeople: | Function definition | Binds faces with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | faces |
| 17 | """Every known person ("Person N" until renamed) with their face samples.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 18 | return services.faces.people() | Return | Exits with services.faces.people(). | Control and any result return to the caller. | Caller |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | @router.patch("/people/{person_id}", response_model=KnownPerson) | Function or method call | Applies router.patch to '/people/{person_id}'. | Runs when module / file scope reaches the expression. | router.patch |
| 22 | def rename_person(person_id: int, body: RenameRequest, services: Services = Depends(get_services)) -&gt; KnownPerson: | Function definition | Binds rename_person with arguments person_id: int, body: RenameRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | rename_person |
| 23 | """Renames a person; a name another person already has is refused (merge them instead).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 24 | return services.faces.rename(person_id, body.name) | Return | Exits with services.faces.rename(person_id, body.name). | Control and any result return to the caller. | Caller |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | @router.post("/people/{person_id}/merge", response_model=KnownPerson) | Function or method call | Applies router.post to '/people/{person_id}/merge'. | Runs when module / file scope reaches the expression. | router.post |
| 28 | def merge_person(person_id: int, body: MergeRequest, services: Services = Depends(get_services)) -&gt; KnownPerson: | Function definition | Binds merge_person with arguments person_id: int, body: MergeRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | merge_person |
| 29 | """Moves every face sample of this person to ``into`` and deletes this person.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 30 | return services.faces.merge(person_id, body.into) | Return | Exits with services.faces.merge(person_id, body.into). | Control and any result return to the caller. | Caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | @router.delete("/people/{person_id}", response_model=KnownPeople) | Function or method call | Applies router.delete to '/people/{person_id}'. | Runs when module / file scope reaches the expression. | router.delete |
| 34 | def delete_person(person_id: int, services: Services = Depends(get_services)) -&gt; KnownPeople: | Function definition | Binds delete_person with arguments person_id: int, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | delete_person |
| 35 | return services.faces.delete_person(person_id) | Return | Exits with services.faces.delete_person(person_id). | Control and any result return to the caller. | Caller |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | @router.delete("/samples/{sample_id}", response_model=KnownPeople) | Function or method call | Applies router.delete to '/samples/{sample_id}'. | Runs when module / file scope reaches the expression. | router.delete |
| 39 | def delete_sample(sample_id: int, services: Services = Depends(get_services)) -&gt; KnownPeople: | Function definition | Binds delete_sample with arguments sample_id: int, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | delete_sample |
| 40 | """Deletes one face sample (a wrong match); a person left without samples is deleted.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 41 | return services.faces.delete_sample(sample_id) | Return | Exits with services.faces.delete_sample(sample_id). | Control and any result return to the caller. | Caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | @router.put("/settings", response_model=KnownPeople) | Function or method call | Applies router.put to '/settings'. | Runs when module / file scope reaches the expression. | router.put |
| 45 | def face_settings(body: FaceSettingsRequest, services: Services = Depends(get_services)) -&gt; KnownPeople: | Function definition | Binds face_settings with arguments body: FaceSettingsRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | face_settings |
| 46 | return services.faces.set_auto_save(body.auto_save) | Return | Exits with services.faces.set_auto_save(body.auto_save). | Control and any result return to the caller. | Caller |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | @router.get("/samples/{sample_id}/image", response_class=Response) | Function or method call | Applies router.get to '/samples/{sample_id}/image'. | Runs when module / file scope reaches the expression. | router.get |
| 50 | def sample_image(sample_id: int, services: Services = Depends(get_services)) -&gt; Response: | Function definition | Binds sample_image with arguments sample_id: int, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | sample_image |
| 51 | """One face sample (aligned crop, JPEG).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 52 | return Response(content=services.faces.thumbnail(sample_id), media_type="image/jpeg", headers={"Cache-Control": "private, max-age=3600"}) | Return | Exits with Response(content=services.faces.thumbnail(sample_id), media_type='image/jpeg', headers={'Cache-Control': 'private, max-age=3600'}). | Control and any result return to the caller. | Caller |

<a id="f-52b789ed316865"></a>

#### 10.242 Booster_T2/dashboard/backend/app/api/health.py

- Package and format — · python · dashboard Python service. 42 lines.
- Role health — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/health.py](part_036.md#f-96006af9e9ff88), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f).
- Definitions health L17.

**Original source with line numbers**

```python
    1  from __future__ import annotations
    2  
    3  import time
    4  
    5  from fastapi import APIRouter, Depends
    6  
    7  from app import __version__
    8  from app.api.deps import get_services
    9  from app.models.api import HealthResponse
   10  from app.models.health import BackendHealth, HealthLevel
   11  from app.services.container import Services
   12  
   13  router = APIRouter(tags=["health"])
   14  
   15  
   16  @router.get("/health", response_model=HealthResponse)
   17  def health(services: Services = Depends(get_services)) -> HealthResponse:
   18      """Backend health and every robot's health (Stage 11). ``status`` is the backend process only.
   19  
   20      ``mode`` and ``ros_link`` (legacy) come from the attached robot's
   21      telemetry snapshot (common model), not from its feed. ``level`` is the
   22      active robot's: the shell shows the backend plus the active robot, never
   23      an aggregate of all registered robots. Never loads or connects a runtime.
   24      """
   25      snap = services.status.snapshot()
   26      robots = services.health.robots()
   27      active_id = services.registry.active().id
   28      active = next(r for r in robots if r.robot_id == active_id)
   29      uptime = round(services.uptime_s, 1)
   30      return HealthResponse(
   31          status="ok",
   32          version=__version__,
   33          mode=snap.source,
   34          uptime_s=uptime,
   35          ros_link=snap.connections.backend_ros.state,
   36          server_time=time.time() * 1000.0,
   37          backend=BackendHealth(level=HealthLevel.HEALTHY, version=__version__, uptime_s=uptime, detail="Serving API"),
   38          active_robot_id=active_id,
   39          runtime_owner_robot_id=services.runtime_manager.owner_robot_id,
   40          level=active.level,
   41          robots=robots,
   42      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from fastapi import APIRouter, Depends | Python import | from fastapi import APIRouter, Depends | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from app import __version__ | Python import | from app import __version__ | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from app.models.api import HealthResponse | Python import | from app.models.api import HealthResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from app.models.health import BackendHealth, HealthLevel | Python import | from app.models.health import BackendHealth, HealthLevel | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | router = APIRouter(tags=["health"]) | Assignment / annotation | Updates router from APIRouter(tags=['health']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | @router.get("/health", response_model=HealthResponse) | Function or method call | Applies router.get to '/health'. | Runs when module / file scope reaches the expression. | router.get |
| 17 | def health(services: Services = Depends(get_services)) -&gt; HealthResponse: | Function definition | Binds health with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | health |
| 18 | """Backend health and every robot's health (Stage 11). ``status`` is the backend process only. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | ``mode`` and ``ros_link`` (legacy) come from the attached robot's | Statement / continuation | Contributes ``mode`` and ``ros_link`` (legacy) come from the attached robot's to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 21 | telemetry snapshot (common model), not from its feed. ``level`` is the | Statement / continuation | Contributes telemetry snapshot (common model), not from its feed. ``level`` is the to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 22 | active robot's: the shell shows the backend plus the active robot, never | Statement / continuation | Contributes active robot's: the shell shows the backend plus the active robot, never to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 23 | an aggregate of all registered robots. Never loads or connects a runtime. | Statement / continuation | Contributes an aggregate of all registered robots. Never loads or connects a runtime. to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 24 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 25 | snap = services.status.snapshot() | Assignment / annotation | Updates snap from services.status.snapshot(). | Evaluated in health; state changes may affect later calls. | snap |
| 26 | robots = services.health.robots() | Assignment / annotation | Updates robots from services.health.robots(). | Evaluated in health; state changes may affect later calls. | robots |
| 27 | active_id = services.registry.active().id | Assignment / annotation | Updates active_id from services.registry.active().id. | Evaluated in health; state changes may affect later calls. | active_id |
| 28 | active = next(r for r in robots if r.robot_id == active_id) | Assignment / annotation | Updates active from next((r for r in robots if r.robot_id == active_id)). | Evaluated in health; state changes may affect later calls. | active |
| 29 | uptime = round(services.uptime_s, 1) | Assignment / annotation | Updates uptime from round(services.uptime_s, 1). | Evaluated in health; state changes may affect later calls. | uptime |
| 30 | return HealthResponse( | Return | Exits with HealthResponse(status='ok', version=__version__, mode=snap.source, uptime_s=uptime, ros_link=snap.connections.backend_ros.state, server_time=tim…. | Control and any result return to the caller. | Caller |
| 31 | status="ok", | Statement / continuation | Contributes status="ok", to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 32 | version=__version__, | Statement / continuation | Contributes version=__version__, to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 33 | mode=snap.source, | Statement / continuation | Contributes mode=snap.source, to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 34 | uptime_s=uptime, | Statement / continuation | Contributes uptime_s=uptime, to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 35 | ros_link=snap.connections.backend_ros.state, | Statement / continuation | Contributes ros_link=snap.connections.backend_ros.state, to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 36 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when health reaches the expression. | time.time |
| 37 | backend=BackendHealth(level=HealthLevel.HEALTHY, version=__version__, uptime_s=uptime, detail="Serving API"), | Function or method call | Applies BackendHealth to the configured arguments. | Runs when health reaches the expression. | BackendHealth |
| 38 | active_robot_id=active_id, | Statement / continuation | Contributes active_robot_id=active_id, to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 39 | runtime_owner_robot_id=services.runtime_manager.owner_robot_id, | Statement / continuation | Contributes runtime_owner_robot_id=services.runtime_manager.owner_robot_id, to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 40 | level=active.level, | Statement / continuation | Contributes level=active.level, to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 41 | robots=robots, | Statement / continuation | Contributes robots=robots, to the surrounding expression, declaration or configuration. | Interpreted in health; effects depend on adjacent lines. | Enclosing construct |
| 42 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b520422061b48a"></a>

#### 10.243 Booster_T2/dashboard/backend/app/api/logs.py

- Package and format — · python · dashboard Python service. 47 lines.
- Role Dashboard log / audit reads (Stages 03, 30). Bounded, ``seq`` ascending, redacted at write time..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/api/errors.py](#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/status.py](#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/audit.py](part_040.md#f-f4d68c3a0cacf8).
- Definitions logs L27.

**Original source with line numbers**

```python
    1  """Dashboard log / audit reads (Stages 03, 30). Bounded, ``seq`` ascending, redacted at write time.
    2  
    3  Global route: entries of every robot plus global ones, each naming its robot
    4  (``robot_id``) or none; filter with ``robot_id=<id>`` or ``robot_id=global``.
    5  """
    6  
    7  from __future__ import annotations
    8  
    9  from typing import Optional
   10  
   11  from fastapi import APIRouter, Depends, Query
   12  
   13  from app.api.deps import get_services
   14  from app.models.api import LogCategory, LogEntry
   15  from app.models.common import ErrorCode
   16  from app.models.status import Severity
   17  from app.services.container import Services
   18  from app.services.errors import ApiProblem
   19  from app.services.log_service import GLOBAL, MAX_QUERY
   20  
   21  router = APIRouter(tags=["logs"])
   22  
   23  _ID = r"^[A-Za-z0-9._:-]+$"
   24  
   25  
   26  @router.get("/logs", response_model=list[LogEntry])
   27  def logs(
   28      limit: int = Query(200, ge=1, le=MAX_QUERY),
   29      min_severity: Severity = Severity.DEBUG,
   30      subsystem: Optional[str] = Query(None, max_length=64),
   31      after_seq: int = Query(0, ge=0),
   32      before_seq: Optional[int] = Query(None, ge=1),
   33      search: Optional[str] = Query(None, max_length=200),
   34      robot_id: Optional[str] = Query(None, max_length=64, description="a robot id, or 'global' for entries of no robot"),
   35      category: Optional[LogCategory] = None,
   36      code: Optional[str] = Query(None, max_length=64, pattern=_ID),
   37      request_id: Optional[str] = Query(None, max_length=64, pattern=_ID),
   38      task_id: Optional[str] = Query(None, max_length=64, pattern=_ID),
   39      session_id: Optional[str] = Query(None, max_length=96, pattern=_ID),
   40      services: Services = Depends(get_services),
   41  ) -> list[LogEntry]:
   42      if robot_id is not None and robot_id != GLOBAL and services.registry.adapter(robot_id) is None:
   43          raise ApiProblem(ErrorCode.ROBOT_NOT_FOUND, f"Unknown robot: {robot_id}", details={"robot_id": robot_id})
   44      return services.logs.query(
   45          limit, min_severity, subsystem, after_seq, search, robot_id=robot_id, category=category, code=code,
   46          request_id=request_id, task_id=task_id, session_id=session_id, before_seq=before_seq,
   47      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Dashboard log / audit reads (Stages 03, 30). Bounded, ``seq`` ascending, redacted at write time. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Global route: entries of every robot plus global ones, each naming its robot | Statement / continuation | Contributes Global route: entries of every robot plus global ones, each naming its robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | (``robot_id``) or none; filter with ``robot_id=&lt;id&gt;`` or ``robot_id=global``. | Statement / continuation | Contributes (``robot_id``) or none; filter with ``robot_id=&lt;id&gt;`` or ``robot_id=global``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from fastapi import APIRouter, Depends, Query | Python import | from fastapi import APIRouter, Depends, Query | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.models.api import LogCategory, LogEntry | Python import | from app.models.api import LogCategory, LogEntry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.services.log_service import GLOBAL, MAX_QUERY | Python import | from app.services.log_service import GLOBAL, MAX_QUERY | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | router = APIRouter(tags=["logs"]) | Assignment / annotation | Updates router from APIRouter(tags=['logs']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | _ID = r"^[A-Za-z0-9._:-]+$" | Assignment / annotation | Updates _ID from '^[A-Za-z0-9._:-]+$'. | Evaluated in module / file scope; state changes may affect later calls. | _ID |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | @router.get("/logs", response_model=list[LogEntry]) | Function or method call | Applies router.get to '/logs'. | Runs when module / file scope reaches the expression. | router.get |
| 27 | def logs( | Function definition | Binds logs with arguments limit: int=Query(200, ge=1, le=MAX_QUERY), min_severity: Severity=Severity.DEBUG, subsystem: Optional[str]=Query(None, max_length… . | Defines the callable during module or class initialization; body runs on invocation. | logs |
| 28 | limit: int = Query(200, ge=1, le=MAX_QUERY), | Function or method call | Applies Query to 200. | Runs when logs reaches the expression. | Query |
| 29 | min_severity: Severity = Severity.DEBUG, | Statement / continuation | Contributes min_severity: Severity = Severity.DEBUG, to the surrounding expression, declaration or configuration. | Interpreted in logs; effects depend on adjacent lines. | Enclosing construct |
| 30 | subsystem: Optional[str] = Query(None, max_length=64), | Function or method call | Applies Query to None. | Runs when logs reaches the expression. | Query |
| 31 | after_seq: int = Query(0, ge=0), | Function or method call | Applies Query to 0. | Runs when logs reaches the expression. | Query |
| 32 | before_seq: Optional[int] = Query(None, ge=1), | Function or method call | Applies Query to None. | Runs when logs reaches the expression. | Query |
| 33 | search: Optional[str] = Query(None, max_length=200), | Function or method call | Applies Query to None. | Runs when logs reaches the expression. | Query |
| 34 | robot_id: Optional[str] = Query(None, max_length=64, description="a robot id, or 'global' for entries of no robot"), | Function or method call | Applies Query to None. | Runs when logs reaches the expression. | Query |
| 35 | category: Optional[LogCategory] = None, | Statement / continuation | Contributes category: Optional[LogCategory] = None, to the surrounding expression, declaration or configuration. | Interpreted in logs; effects depend on adjacent lines. | Enclosing construct |
| 36 | code: Optional[str] = Query(None, max_length=64, pattern=_ID), | Function or method call | Applies Query to None. | Runs when logs reaches the expression. | Query |
| 37 | request_id: Optional[str] = Query(None, max_length=64, pattern=_ID), | Function or method call | Applies Query to None. | Runs when logs reaches the expression. | Query |
| 38 | task_id: Optional[str] = Query(None, max_length=64, pattern=_ID), | Function or method call | Applies Query to None. | Runs when logs reaches the expression. | Query |
| 39 | session_id: Optional[str] = Query(None, max_length=96, pattern=_ID), | Function or method call | Applies Query to None. | Runs when logs reaches the expression. | Query |
| 40 | services: Services = Depends(get_services), | Function or method call | Applies Depends to get_services. | Runs when logs reaches the expression. | Depends |
| 41 | ) -&gt; list[LogEntry]: | Statement / continuation | Contributes ) -&gt; list[LogEntry]: to the surrounding expression, declaration or configuration. | Interpreted in logs; effects depend on adjacent lines. | Enclosing construct |
| 42 | if robot_id is not None and robot_id != GLOBAL and services.registry.adapter(robot_id) is None: | Conditional | Checks robot_id is not None and robot_id != GLOBAL and (services.registry.adapter(robot_id) is None). | Only the matching branch executes in logs. | Branch body |
| 43 | raise ApiProblem(ErrorCode.ROBOT_NOT_FOUND, f"Unknown robot: {robot_id}", details={"robot_id": robot_id}) | Exception | Raises ApiProblem(ErrorCode.ROBOT_NOT_FOUND, f'Unknown robot: {robot_id}', details={'robot_id': robot_id}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 44 | return services.logs.query( | Return | Exits with services.logs.query(limit, min_severity, subsystem, after_seq, search, robot_id=robot_id, category=category, code=code, request_id=request_id, t…. | Control and any result return to the caller. | Caller |
| 45 | limit, min_severity, subsystem, after_seq, search, robot_id=robot_id, category=category, code=code, | Statement / continuation | Contributes limit, min_severity, subsystem, after_seq, search, robot_id=robot_id, category=category, code=code, to the surrounding expression, declaration or configuration. | Interpreted in logs; effects depend on adjacent lines. | Enclosing construct |
| 46 | request_id=request_id, task_id=task_id, session_id=session_id, before_seq=before_seq, | Statement / continuation | Contributes request_id=request_id, task_id=task_id, session_id=session_id, before_seq=before_seq, to the surrounding expression, declaration or configuration. | Interpreted in logs; effects depend on adjacent lines. | Enclosing construct |
| 47 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3f9da19ef49bd5"></a>

#### 10.244 Booster_T2/dashboard/backend/app/api/motions.py

- Package and format — · python · dashboard Python service. 44 lines.
- Role Motions endpoints (deprecated legacy aliases, Stage 06; delegating since Stage 15)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions catalog L29, request L34, log L43.

**Original source with line numbers**

```python
    1  """Motions endpoints (deprecated legacy aliases, Stage 06; delegating since Stage 15).
    2  
    3  These serve the robot whose runtime the backend attached (Booster T2,
    4  ``services.feed_robot_id``) without naming it. The dashboard frontend no
    5  longer uses them (Stage 15, gap G45): they remain for external callers only.
    6  
    7  Each alias names that robot and calls the canonical robot-scoped handler
    8  (``/api/robots/{robot_id}/motions/...``, ``app.api.robot_scoped``), so there
    9  is one implementation per motion read and request: the same lookup,
   10  capability check, command target guard, Stage 10 lifecycle guard and robot
   11  motion path. The handlers are looked up on the module at call time
   12  (``robot_scoped.<name>``). There is no execution path. Refusals are common
   13  error responses (``app.api.errors``).
   14  """
   15  
   16  from __future__ import annotations
   17  
   18  from fastapi import APIRouter, Depends, Query
   19  
   20  from app.api import robot_scoped
   21  from app.api.deps import get_services
   22  from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord
   23  from app.services.container import Services
   24  
   25  router = APIRouter(prefix="/motions", tags=["motions (legacy)"], deprecated=True)
   26  
   27  
   28  @router.get("/catalog", response_model=MotionCatalogResponse)
   29  def catalog(services: Services = Depends(get_services)) -> MotionCatalogResponse:
   30      return robot_scoped.robot_motion_catalog(services.feed_robot_id, services)
   31  
   32  
   33  @router.post("/{action_id}/request", response_model=MotionRequestRecord)
   34  def request(
   35      action_id: str,
   36      body: MotionRequestBody | None = None,
   37      services: Services = Depends(get_services),
   38  ) -> MotionRequestRecord:
   39      return robot_scoped.robot_motion_request(services.feed_robot_id, action_id, body, services)
   40  
   41  
   42  @router.get("/log", response_model=list[MotionRequestRecord])
   43  def log(limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services)) -> list[MotionRequestRecord]:
   44      return robot_scoped.robot_motion_log(services.feed_robot_id, limit, services)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Motions endpoints (deprecated legacy aliases, Stage 06; delegating since Stage 15). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | These serve the robot whose runtime the backend attached (Booster T2, | Statement / continuation | Contributes These serve the robot whose runtime the backend attached (Booster T2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``services.feed_robot_id``) without naming it. The dashboard frontend no | Statement / continuation | Contributes ``services.feed_robot_id``) without naming it. The dashboard frontend no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | longer uses them (Stage 15, gap G45): they remain for external callers only. | Statement / continuation | Contributes longer uses them (Stage 15, gap G45): they remain for external callers only. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Each alias names that robot and calls the canonical robot-scoped handler | Statement / continuation | Contributes Each alias names that robot and calls the canonical robot-scoped handler to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | (``/api/robots/{robot_id}/motions/...``, ``app.api.robot_scoped``), so there | Statement / continuation | Contributes (``/api/robots/{robot_id}/motions/...``, ``app.api.robot_scoped``), so there to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | is one implementation per motion read and request: the same lookup, | Statement / continuation | Contributes is one implementation per motion read and request: the same lookup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | capability check, command target guard, Stage 10 lifecycle guard and robot | Statement / continuation | Contributes capability check, command target guard, Stage 10 lifecycle guard and robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | motion path. The handlers are looked up on the module at call time | Statement / continuation | Contributes motion path. The handlers are looked up on the module at call time to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | (``robot_scoped.&lt;name&gt;``). There is no execution path. Refusals are common | Statement / continuation | Contributes (``robot_scoped.&lt;name&gt;``). There is no execution path. Refusals are common to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | error responses (``app.api.errors``). | Statement / continuation | Contributes error responses (``app.api.errors``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from fastapi import APIRouter, Depends, Query | Python import | from fastapi import APIRouter, Depends, Query | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from app.api import robot_scoped | Python import | from app.api import robot_scoped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord | Python import | from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | router = APIRouter(prefix="/motions", tags=["motions (legacy)"], deprecated=True) | Assignment / annotation | Updates router from APIRouter(prefix='/motions', tags=['motions (legacy)'], deprecated=True). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | @router.get("/catalog", response_model=MotionCatalogResponse) | Function or method call | Applies router.get to '/catalog'. | Runs when module / file scope reaches the expression. | router.get |
| 29 | def catalog(services: Services = Depends(get_services)) -&gt; MotionCatalogResponse: | Function definition | Binds catalog with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | catalog |
| 30 | return robot_scoped.robot_motion_catalog(services.feed_robot_id, services) | Return | Exits with robot_scoped.robot_motion_catalog(services.feed_robot_id, services). | Control and any result return to the caller. | Caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | @router.post("/{action_id}/request", response_model=MotionRequestRecord) | Function or method call | Applies router.post to '/{action_id}/request'. | Runs when module / file scope reaches the expression. | router.post |
| 34 | def request( | Function definition | Binds request with arguments action_id: str, body: MotionRequestBody \| None=None, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 35 | action_id: str, | Statement / continuation | Contributes action_id: str, to the surrounding expression, declaration or configuration. | Interpreted in request; effects depend on adjacent lines. | Enclosing construct |
| 36 | body: MotionRequestBody \| None = None, | Statement / continuation | Contributes body: MotionRequestBody \| None = None, to the surrounding expression, declaration or configuration. | Interpreted in request; effects depend on adjacent lines. | Enclosing construct |
| 37 | services: Services = Depends(get_services), | Function or method call | Applies Depends to get_services. | Runs when request reaches the expression. | Depends |
| 38 | ) -&gt; MotionRequestRecord: | Statement / continuation | Contributes ) -&gt; MotionRequestRecord: to the surrounding expression, declaration or configuration. | Interpreted in request; effects depend on adjacent lines. | Enclosing construct |
| 39 | return robot_scoped.robot_motion_request(services.feed_robot_id, action_id, body, services) | Return | Exits with robot_scoped.robot_motion_request(services.feed_robot_id, action_id, body, services). | Control and any result return to the caller. | Caller |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | @router.get("/log", response_model=list[MotionRequestRecord]) | Function or method call | Applies router.get to '/log'. | Runs when module / file scope reaches the expression. | router.get |
| 43 | def log(limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services)) -&gt; list[MotionRequestRecord]: | Function definition | Binds log with arguments limit: int=Query(50, ge=1, le=200), services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | log |
| 44 | return robot_scoped.robot_motion_log(services.feed_robot_id, limit, services) | Return | Exits with robot_scoped.robot_motion_log(services.feed_robot_id, limit, services). | Control and any result return to the caller. | Caller |

<a id="f-2aeead6cb51603"></a>

#### 10.245 Booster_T2/dashboard/backend/app/api/replay.py

- Package and format — · python · dashboard Python service. 57 lines.
- Role Recorded-session replay routes (Stage 29): observational, bounded, always ``source = REPLAY``..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/models/replay.py](part_036.md#f-9fa64d75644311), [Booster_T2/dashboard/backend/app/robots/booster_t2/replay.py](part_038.md#f-c7cf3583f2e129), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730).
- Referenced by [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/replay/reader.py](part_037.md#f-6068ce11884110), [Booster_T2/dashboard/backend/app/replay/source.py](part_037.md#f-c9a7b69d8159ff), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9).
- Definitions sessions L23, session L28, frames L33, state L44, import_session L55.

**Original source with line numbers**

```python
    1  """Recorded-session replay routes (Stage 29): observational, bounded, always ``source = REPLAY``.
    2  
    3  Sessions belong to the robot that recorded them (from the file or its root),
    4  never to the active selection, so these routes are not robot-scoped by URL.
    5  Nothing here can command a robot.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from typing import Optional
   11  
   12  from fastapi import APIRouter, Depends, Query
   13  
   14  from app.api.deps import get_services
   15  from app.models.replay import ReplayFramePage, ReplayImportRequest, ReplayImportResult, ReplaySessionInfo, ReplaySessionList, ReplayState
   16  from app.services.container import Services
   17  from app.services.replay_service import MAX_PAGE
   18  
   19  router = APIRouter(prefix="/replay", tags=["replay"])
   20  
   21  
   22  @router.get("/sessions", response_model=ReplaySessionList)
   23  def sessions(services: Services = Depends(get_services)) -> ReplaySessionList:
   24      return services.replay.sessions()
   25  
   26  
   27  @router.get("/sessions/{session_id}", response_model=ReplaySessionInfo)
   28  def session(session_id: str, services: Services = Depends(get_services)) -> ReplaySessionInfo:
   29      return services.replay.session(session_id)
   30  
   31  
   32  @router.get("/sessions/{session_id}/frames", response_model=ReplayFramePage)
   33  def frames(
   34      session_id: str,
   35      after_sequence: Optional[int] = Query(None, ge=0),
   36      limit: int = Query(200, ge=1, le=MAX_PAGE),
   37      stream: Optional[str] = Query(None, max_length=64),
   38      services: Services = Depends(get_services),
   39  ) -> ReplayFramePage:
   40      return services.replay.frames(session_id, after_sequence, limit, stream)
   41  
   42  
   43  @router.get("/sessions/{session_id}/state", response_model=ReplayState)
   44  def state(
   45      session_id: str,
   46      at_ns: Optional[int] = Query(None, ge=0),
   47      offset_ns: Optional[int] = Query(None, ge=0),
   48      services: Services = Depends(get_services),
   49  ) -> ReplayState:
   50      """Seek: what the replay shows at ``at_ns`` (absolute) or ``offset_ns`` (from the session start)."""
   51      return services.replay.state(session_id, at_ns, offset_ns)
   52  
   53  
   54  @router.post("/import", response_model=ReplayImportResult)
   55  def import_session(body: ReplayImportRequest, services: Services = Depends(get_services)) -> ReplayImportResult:
   56      """Validate a recording (data only) and store it in the dashboard's own replay directory."""
   57      return services.replay.import_session(body)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Recorded-session replay routes (Stage 29): observational, bounded, always ``source = REPLAY``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Sessions belong to the robot that recorded them (from the file or its root), | Statement / continuation | Contributes Sessions belong to the robot that recorded them (from the file or its root), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | never to the active selection, so these routes are not robot-scoped by URL. | Statement / continuation | Contributes never to the active selection, so these routes are not robot-scoped by URL. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Nothing here can command a robot. | Statement / continuation | Contributes Nothing here can command a robot. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from fastapi import APIRouter, Depends, Query | Python import | from fastapi import APIRouter, Depends, Query | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.replay import ReplayFramePage, ReplayImportRequest, ReplayImportResult, ReplaySessionInfo, ReplaySessionList, ReplayState | Python import | from app.models.replay import ReplayFramePage, ReplayImportRequest, ReplayImportResult, ReplaySessionInfo, ReplaySessionList, ReplayState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.services.replay_service import MAX_PAGE | Python import | from app.services.replay_service import MAX_PAGE | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | router = APIRouter(prefix="/replay", tags=["replay"]) | Assignment / annotation | Updates router from APIRouter(prefix='/replay', tags=['replay']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | @router.get("/sessions", response_model=ReplaySessionList) | Function or method call | Applies router.get to '/sessions'. | Runs when module / file scope reaches the expression. | router.get |
| 23 | def sessions(services: Services = Depends(get_services)) -&gt; ReplaySessionList: | Function definition | Binds sessions with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | sessions |
| 24 | return services.replay.sessions() | Return | Exits with services.replay.sessions(). | Control and any result return to the caller. | Caller |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | @router.get("/sessions/{session_id}", response_model=ReplaySessionInfo) | Function or method call | Applies router.get to '/sessions/{session_id}'. | Runs when module / file scope reaches the expression. | router.get |
| 28 | def session(session_id: str, services: Services = Depends(get_services)) -&gt; ReplaySessionInfo: | Function definition | Binds session with arguments session_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | session |
| 29 | return services.replay.session(session_id) | Return | Exits with services.replay.session(session_id). | Control and any result return to the caller. | Caller |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | @router.get("/sessions/{session_id}/frames", response_model=ReplayFramePage) | Function or method call | Applies router.get to '/sessions/{session_id}/frames'. | Runs when module / file scope reaches the expression. | router.get |
| 33 | def frames( | Function definition | Binds frames with arguments session_id: str, after_sequence: Optional[int]=Query(None, ge=0), limit: int=Query(200, ge=1, le=MAX_PAGE), stream: Optional[str]… . | Defines the callable during module or class initialization; body runs on invocation. | frames |
| 34 | session_id: str, | Statement / continuation | Contributes session_id: str, to the surrounding expression, declaration or configuration. | Interpreted in frames; effects depend on adjacent lines. | Enclosing construct |
| 35 | after_sequence: Optional[int] = Query(None, ge=0), | Function or method call | Applies Query to None. | Runs when frames reaches the expression. | Query |
| 36 | limit: int = Query(200, ge=1, le=MAX_PAGE), | Function or method call | Applies Query to 200. | Runs when frames reaches the expression. | Query |
| 37 | stream: Optional[str] = Query(None, max_length=64), | Function or method call | Applies Query to None. | Runs when frames reaches the expression. | Query |
| 38 | services: Services = Depends(get_services), | Function or method call | Applies Depends to get_services. | Runs when frames reaches the expression. | Depends |
| 39 | ) -&gt; ReplayFramePage: | Statement / continuation | Contributes ) -&gt; ReplayFramePage: to the surrounding expression, declaration or configuration. | Interpreted in frames; effects depend on adjacent lines. | Enclosing construct |
| 40 | return services.replay.frames(session_id, after_sequence, limit, stream) | Return | Exits with services.replay.frames(session_id, after_sequence, limit, stream). | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | @router.get("/sessions/{session_id}/state", response_model=ReplayState) | Function or method call | Applies router.get to '/sessions/{session_id}/state'. | Runs when module / file scope reaches the expression. | router.get |
| 44 | def state( | Function definition | Binds state with arguments session_id: str, at_ns: Optional[int]=Query(None, ge=0), offset_ns: Optional[int]=Query(None, ge=0), services: Services=Depends(g… . | Defines the callable during module or class initialization; body runs on invocation. | state |
| 45 | session_id: str, | Statement / continuation | Contributes session_id: str, to the surrounding expression, declaration or configuration. | Interpreted in state; effects depend on adjacent lines. | Enclosing construct |
| 46 | at_ns: Optional[int] = Query(None, ge=0), | Function or method call | Applies Query to None. | Runs when state reaches the expression. | Query |
| 47 | offset_ns: Optional[int] = Query(None, ge=0), | Function or method call | Applies Query to None. | Runs when state reaches the expression. | Query |
| 48 | services: Services = Depends(get_services), | Function or method call | Applies Depends to get_services. | Runs when state reaches the expression. | Depends |
| 49 | ) -&gt; ReplayState: | Statement / continuation | Contributes ) -&gt; ReplayState: to the surrounding expression, declaration or configuration. | Interpreted in state; effects depend on adjacent lines. | Enclosing construct |
| 50 | """Seek: what the replay shows at ``at_ns`` (absolute) or ``offset_ns`` (from the session start).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 51 | return services.replay.state(session_id, at_ns, offset_ns) | Return | Exits with services.replay.state(session_id, at_ns, offset_ns). | Control and any result return to the caller. | Caller |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | @router.post("/import", response_model=ReplayImportResult) | Function or method call | Applies router.post to '/import'. | Runs when module / file scope reaches the expression. | router.post |
| 55 | def import_session(body: ReplayImportRequest, services: Services = Depends(get_services)) -&gt; ReplayImportResult: | Function definition | Binds import_session with arguments body: ReplayImportRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | import_session |
| 56 | """Validate a recording (data only) and store it in the dashboard's own replay directory.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 57 | return services.replay.import_session(body) | Return | Exits with services.replay.import_session(body). | Control and any result return to the caller. | Caller |

<a id="f-cd80e422e4207d"></a>

#### 10.246 Booster_T2/dashboard/backend/app/api/robot_scoped.py

- Package and format — · python · dashboard Python service. 426 lines.
- Role Canonical robot-scoped routes: ``/api/robots/{robot_id}/...`` (Stage 06)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/ai.py](#f-d3f68ac7172edc), [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/api/errors.py](#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/health.py](#f-52b789ed316865), [Booster_T2/dashboard/backend/app/api/logs.py](#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/motions.py](#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/ai_tasks.py](part_036.md#f-16e891cef7e7ab), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/audio.py](part_036.md#f-5b049c67ca26c3), [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/mapping.py](part_036.md#f-d7e49394fcacc4), [Booster_T2/dashboard/backend/app/models/navigation.py](part_036.md#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/perception_runtime.py](part_036.md#f-5142c13f19ad63), [Booster_T2/dashboard/backend/app/models/robot_api.py](part_036.md#f-34ac90ae905cc3), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/safety.py](part_037.md#f-916c41d8ee1cb6), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](part_037.md#f-2c0b4738934fe0), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py](part_040.md#f-1894eefb235391), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176).
- Referenced by [Booster_T2/dashboard/backend/app/api/motions.py](#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/api/teleop.py](#f-0d81e68e754ebd), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21).
- Definitions robot_status L56, robot_runtime L62, robot_health L68, robot_capabilities L74, robot_telemetry L79, robot_sensors L85, robot_safety L91, robot_perception L97, robot_perception_runtime L103, robot_perception_runtime_configure L109, robot_perception_runtime_frame L116, robot_navigation L131, _grid_response L136, robot_mapping L146, robot_mapping_configure L152, robot_mapping_grid L158, robot_map_save L165, robot_map_delete L171, robot_saved_map_grid L176, robot_manipulation L183, robot_ai_context L189, robot_ai_conversation L195, robot_ai_tasks L203, robot_ai_task L209, robot_native_audit L214, robot_cameras L227, robot_camera_frame L239, robot_camera_stream L257, robot_audio L276, robot_audio_stream L290, robot_teleop_status L321, robot_motion_catalog L328, robot_motion_log L333, robot_motion_status L340, robot_cmd_vel L349, robot_deadman L354, robot_execute_request L359, robot_stop L366, robot_navigation_goal L373, robot_navigation_cancel L381, robot_manipulation_request L389, robot_ai_propose L397, robot_ai_run L403, robot_ai_cancel L409, robot_motion_request L415, frames L261, pcm L298.

**Original source with line numbers**

```python
    1  """Canonical robot-scoped routes: ``/api/robots/{robot_id}/...`` (Stage 06).
    2  
    3  The robot is named in the path. ``services.robots`` (``RobotScope``) resolves
    4  it, checks its capability and integration state, and returns the backend
    5  path that serves that robot, or raises a common error.
    6  
    7  The teleop and motion handlers here are the one implementation of each
    8  teleop command (Stage 14) and motion read / request (Stage 15): the dashboard
    9  frontend calls them, and the deprecated ``/api/teleop/*`` and
   10  ``/api/motions/*`` aliases (``app.api.teleop``, ``app.api.motions``) delegate
   11  to them.
   12  
   13  * Reads accept ``robot_id = "active"`` (the selected robot). The response
   14    names the robot it is about.
   15  * Commands need an explicit robot id. They also pass the Stage 05 command
   16    target guard: the robot must be the active robot.
   17  """
   18  
   19  from __future__ import annotations
   20  
   21  import asyncio
   22  
   23  from fastapi import APIRouter, Depends, Query, Request
   24  from fastapi.responses import Response, StreamingResponse
   25  
   26  from app.api.deps import get_services
   27  from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest
   28  from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord, MotionStatusResponse
   29  from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse
   30  from app.models.health import RobotHealthSnapshot
   31  from app.models.runtime import RobotRuntimeSnapshot
   32  from app.models.ai import AiState
   33  from app.models.audio import AudioStatus, wav_header
   34  from app.models.cameras import CameraFrameMedia, CameraList
   35  from app.models.ai_tasks import AiContext, Task, TaskList, TaskProposalRequest
   36  from app.models.logs import NativeAudit
   37  from app.models.mapping import MappingRequest, MappingStatus
   38  from app.models.manipulation import ManipulationRequest, ManipulationSnapshot
   39  from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot
   40  from app.models.perception import PerceptionSnapshot
   41  from app.models.perception_runtime import PerceptionFunctionsRequest, PerceptionRuntimeStatus
   42  from app.models.safety import SafetySnapshot
   43  from app.models.sensors import SensorSnapshot
   44  from app.models.status import DashboardSnapshot, TeleopStatusResponse
   45  from app.models.common import ErrorCode
   46  from app.services.container import Services
   47  from app.services.errors import ApiProblem
   48  
   49  router = APIRouter(prefix="/robots/{robot_id}", tags=["robot-scoped"])
   50  
   51  
   52  # ---- reads -------------------------------------------------------------------
   53  
   54  
   55  @router.get("/status", response_model=RobotStatusResponse)
   56  def robot_status(robot_id: str, services: Services = Depends(get_services)) -> RobotStatusResponse:
   57      """What the dashboard can do with this robot now. Metadata only."""
   58      return services.robots.status(robot_id)
   59  
   60  
   61  @router.get("/runtime", response_model=RobotRuntimeSnapshot)
   62  def robot_runtime(robot_id: str, services: Services = Depends(get_services)) -> RobotRuntimeSnapshot:
   63      """Lifecycle and connection of this robot (Stage 10). Never loads or connects a runtime."""
   64      return services.runtime_manager.snapshot(robot_id)
   65  
   66  
   67  @router.get("/health", response_model=RobotHealthSnapshot)
   68  def robot_health(robot_id: str, services: Services = Depends(get_services)) -> RobotHealthSnapshot:
   69      """Robot-neutral health of this robot (Stage 11). Never loads or connects a runtime."""
   70      return services.health.robot(robot_id)
   71  
   72  
   73  @router.get("/capabilities", response_model=RobotCapabilitiesResponse)
   74  def robot_capabilities(robot_id: str, services: Services = Depends(get_services)) -> RobotCapabilitiesResponse:
   75      return services.robots.capabilities(robot_id)
   76  
   77  
   78  @router.get("/telemetry", response_model=DashboardSnapshot)
   79  def robot_telemetry(robot_id: str, services: Services = Depends(get_services)) -> DashboardSnapshot:
   80      """The live snapshot of this robot (same model as the WebSocket ``snapshot``)."""
   81      return services.robots.telemetry(robot_id).snapshot()
   82  
   83  
   84  @router.get("/sensors", response_model=SensorSnapshot)
   85  def robot_sensors(robot_id: str, services: Services = Depends(get_services)) -> SensorSnapshot:
   86      """This robot's sensors in the common model (Stage 23). Never loads, connects or starts a runtime."""
   87      return services.sensors.snapshot(robot_id)
   88  
   89  
   90  @router.get("/safety", response_model=SafetySnapshot)
   91  def robot_safety(robot_id: str, services: Services = Depends(get_services)) -> SafetySnapshot:
   92      """Policy decisions and reported facts about this robot (Stage 24). Read-only; not a safety authority."""
   93      return services.safety.snapshot(robot_id)
   94  
   95  
   96  @router.get("/perception", response_model=PerceptionSnapshot)
   97  def robot_perception(robot_id: str, services: Services = Depends(get_services)) -> PerceptionSnapshot:
   98      """Outputs of this robot's own perception system (Stage 25). Display only; never starts anything."""
   99      return services.perception.snapshot(robot_id)
  100  
  101  
  102  @router.get("/perception/runtime", response_model=PerceptionRuntimeStatus)
  103  def robot_perception_runtime(robot_id: str, services: Services = Depends(get_services)) -> PerceptionRuntimeStatus:
  104      """The dashboard's own perception functions: which are on, their state and the latest results. Never starts anything."""
  105      return services.perception_runtime.status(robot_id)
  106  
  107  
  108  @router.put("/perception/runtime", response_model=PerceptionRuntimeStatus)
  109  def robot_perception_runtime_configure(robot_id: str, body: PerceptionFunctionsRequest,
  110                                         services: Services = Depends(get_services)) -> PerceptionRuntimeStatus:
  111      """Switches perception functions on / off (the active robot only). Only those switched on run; none on = no worker."""
  112      return services.perception_runtime.configure(robot_id, dict(body.functions))
  113  
  114  
  115  @router.get("/perception/runtime/frames/{which}", response_class=Response)
  116  def robot_perception_runtime_frame(robot_id: str, which: str, seq: int | None = Query(None),
  117                                     services: Services = Depends(get_services)) -> Response:
  118      """A processed frame as JPEG: ``color`` (the camera image) or ``depth`` (colourised); ``seq`` names the results it belongs to."""
  119      if which not in ("color", "depth"):
  120          raise ApiProblem(ErrorCode.NOT_FOUND, f"No processed frame '{which}' (color or depth)", robot_id=robot_id)
  121      rid = services.robots.resolve(robot_id, allow_active=True).robot_id
  122      found = services.perception_runtime.frame(rid, which, seq)
  123      if found is None:
  124          raise ApiProblem(ErrorCode.NOT_FOUND, f"No processed {which} frame" + (f" {seq}" if seq is not None else ""), robot_id=rid)
  125      n, data = found
  126      # No JSON body to carry robot_id: the header names the robot the image is from.
  127      return Response(content=data, media_type="image/jpeg", headers={**NO_CACHE, "X-Robot-Id": rid, "X-Result-Seq": str(n)})
  128  
  129  
  130  @router.get("/navigation", response_model=NavigationSnapshot)
  131  def robot_navigation(robot_id: str, services: Services = Depends(get_services)) -> NavigationSnapshot:
  132      """Navigation state of this robot (Stage 26): map, localization, pose, path, goal, offered commands."""
  133      return services.navigation.snapshot(robot_id)
  134  
  135  
  136  def _grid_response(rid: str, grid, what: str) -> Response:  # type: ignore[no-untyped-def]
  137      if grid is None:
  138          raise ApiProblem(ErrorCode.NOT_FOUND, f"No occupancy grid for {what}", robot_id=rid)
  139      # One byte per cell, row 0 at the origin (0 free, 100 occupied, 255 unknown); the headers describe it.
  140      return Response(content=grid.data, media_type="application/octet-stream", headers={
  141          **NO_CACHE, "X-Robot-Id": rid, "X-Map-Seq": str(grid.seq), "X-Map-Width": str(grid.width), "X-Map-Height": str(grid.height),
  142          "X-Map-Resolution": f"{grid.resolution:.6f}", "X-Map-Origin-X": f"{grid.origin_x:.6f}", "X-Map-Origin-Y": f"{grid.origin_y:.6f}"})
  143  
  144  
  145  @router.get("/navigation/mapping", response_model=MappingStatus)
  146  def robot_mapping(robot_id: str, services: Services = Depends(get_services)) -> MappingStatus:
  147      """RTAB-Map mapping run by the dashboard (head RGB-D + IMU): state, inputs, SLAM, pose, saved maps. Never starts anything."""
  148      return services.mapping.status(robot_id)
  149  
  150  
  151  @router.put("/navigation/mapping", response_model=MappingStatus)
  152  def robot_mapping_configure(robot_id: str, body: MappingRequest, services: Services = Depends(get_services)) -> MappingStatus:
  153      """Start (new map, continue the working map or a saved one) or stop mapping; the active robot only. Reads sensors only."""
  154      return services.mapping.configure(robot_id, body)
  155  
  156  
  157  @router.get("/navigation/mapping/grid", response_class=Response)
  158  def robot_mapping_grid(robot_id: str, seq: int | None = Query(None), services: Services = Depends(get_services)) -> Response:
  159      """The working map's occupancy grid (binary); ``seq`` names the grid the status described."""
  160      rid = services.robots.resolve(robot_id, allow_active=True).robot_id
  161      return _grid_response(rid, services.mapping.grid(rid, seq), "the working map" + (f" (seq {seq})" if seq is not None else ""))
  162  
  163  
  164  @router.put("/navigation/maps/{name}", response_model=MappingStatus)
  165  def robot_map_save(robot_id: str, name: str, services: Services = Depends(get_services)) -> MappingStatus:
  166      """Save the stopped working map under ``name`` (database, map.pgm / map.yaml, grid)."""
  167      return services.mapping.save(robot_id, name)
  168  
  169  
  170  @router.delete("/navigation/maps/{name}", response_model=MappingStatus)
  171  def robot_map_delete(robot_id: str, name: str, services: Services = Depends(get_services)) -> MappingStatus:
  172      return services.mapping.delete(robot_id, name)
  173  
  174  
  175  @router.get("/navigation/maps/{name}/grid", response_class=Response)
  176  def robot_saved_map_grid(robot_id: str, name: str, services: Services = Depends(get_services)) -> Response:
  177      """A saved map's occupancy grid (binary, as ``/navigation/mapping/grid``)."""
  178      rid = services.robots.resolve(robot_id, allow_active=True).robot_id
  179      return _grid_response(rid, services.mapping.saved_grid(rid, name), f"the saved map '{name}'")
  180  
  181  
  182  @router.get("/manipulation", response_model=ManipulationSnapshot)
  183  def robot_manipulation(robot_id: str, services: Services = Depends(get_services)) -> ManipulationSnapshot:
  184      """Manipulation catalog and state of this robot (Stage 27): arms, hands, targets, offered actions."""
  185      return services.manipulation.snapshot(robot_id)
  186  
  187  
  188  @router.get("/ai/context", response_model=AiContext)
  189  def robot_ai_context(robot_id: str, services: Services = Depends(get_services)) -> AiContext:
  190      """The common state the AI layer may read about this robot (Stage 28); never vendor objects."""
  191      return services.tasks.context(robot_id)
  192  
  193  
  194  @router.get("/ai/conversation", response_model=AiState)
  195  def robot_ai_conversation(
  196      robot_id: str, limit: int = Query(100, ge=1, le=200), services: Services = Depends(get_services)
  197  ) -> AiState:
  198      """This robot's own AI conversation (read-only), from its telemetry path (Stage 28)."""
  199      return services.robots.telemetry(robot_id).ai_state(limit)
  200  
  201  
  202  @router.get("/ai/tasks", response_model=TaskList)
  203  def robot_ai_tasks(robot_id: str, services: Services = Depends(get_services)) -> TaskList:
  204      """This robot's AI tasks, newest first (Stage 28)."""
  205      return services.tasks.tasks(robot_id)
  206  
  207  
  208  @router.get("/ai/tasks/{task_id}", response_model=Task)
  209  def robot_ai_task(robot_id: str, task_id: str, services: Services = Depends(get_services)) -> Task:
  210      return services.tasks.get(robot_id, task_id)
  211  
  212  
  213  @router.get("/audit", response_model=NativeAudit)
  214  def robot_native_audit(
  215      robot_id: str, limit: int = Query(200, ge=1, le=500), services: Services = Depends(get_services)
  216  ) -> NativeAudit:
  217      """This robot project's own audit records, normalized read-only (Stage 30). Never builds a runtime."""
  218      adapter = services.robots.resolve(robot_id, allow_active=True)
  219      audit = adapter.native_audit(limit)
  220      if audit.robot_id != adapter.robot_id:
  221          raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Audit of {audit.robot_id} received for {adapter.robot_id}; refused",
  222                           robot_id=adapter.robot_id)
  223      return audit
  224  
  225  
  226  @router.get("/cameras", response_model=CameraList)
  227  def robot_cameras(robot_id: str, services: Services = Depends(get_services)) -> CameraList:
  228      """This robot's camera streams (Teleop panels): topic, state, rate. Never starts anything."""
  229      return services.robots.resolve(robot_id, allow_active=True).camera_streams()
  230  
  231  
  232  NO_CACHE = {"Cache-Control": "no-store"}
  233  # Upper bound of frames sent per MJPEG stream (the robot's own rate is usually lower).
  234  MJPEG_MAX_FPS = 30.0
  235  MJPEG_BOUNDARY = "frame"
  236  
  237  
  238  @router.get("/cameras/{key}/frame", response_class=Response)
  239  def robot_camera_frame(robot_id: str, key: str, services: Services = Depends(get_services)) -> Response:
  240      """The latest frame of one camera stream, as the robot sent it.
  241  
  242      COMPRESSED: the JPEG / PNG. RAW: the sensor_msgs/Image pixel bytes, described by the
  243      ``X-Image-Width / -Height / -Encoding / -Step / -Big-Endian`` headers (drawn by the browser).
  244      """
  245      adapter = services.robots.resolve(robot_id, allow_active=True)
  246      frame = adapter.camera_frame(key)
  247      if frame is None:
  248          raise ApiProblem(ErrorCode.NOT_FOUND, f"No frame from camera stream '{key}' yet", robot_id=adapter.robot_id)
  249      # No JSON body to carry robot_id: the header names the robot the image is from.
  250      headers = {**NO_CACHE, "X-Robot-Id": adapter.robot_id, "X-Frame-Seq": str(frame.seq),
  251                 "X-Image-Width": str(frame.width), "X-Image-Height": str(frame.height), "X-Image-Encoding": frame.encoding,
  252                 "X-Image-Step": str(frame.step), "X-Image-Big-Endian": "1" if frame.big_endian else "0"}
  253      return Response(content=frame.data, media_type=frame.content_type, headers=headers)
  254  
  255  
  256  @router.get("/cameras/{key}/stream.mjpg", response_class=StreamingResponse)
  257  async def robot_camera_stream(robot_id: str, key: str, request: Request, services: Services = Depends(get_services)) -> StreamingResponse:
  258      """A compressed camera stream as MJPEG (for an <img>): each new frame once, until the client goes away."""
  259      adapter = services.robots.resolve(robot_id, allow_active=True)
  260  
  261      async def frames():  # type: ignore[no-untyped-def]
  262          last_seq = None
  263          while not await request.is_disconnected():
  264              frame = adapter.camera_frame(key)
  265              if frame is not None and frame.seq != last_seq and frame.media == CameraFrameMedia.COMPRESSED:
  266                  last_seq = frame.seq
  267                  head = f"--{MJPEG_BOUNDARY}\r\nContent-Type: {frame.content_type}\r\nContent-Length: {len(frame.data)}\r\n\r\n"
  268                  yield head.encode() + frame.data + b"\r\n"
  269              await asyncio.sleep(1.0 / MJPEG_MAX_FPS)
  270  
  271      return StreamingResponse(frames(), media_type=f"multipart/x-mixed-replace; boundary={MJPEG_BOUNDARY}",
  272                               headers={**NO_CACHE, "X-Robot-Id": adapter.robot_id})
  273  
  274  
  275  @router.get("/audio", response_model=AudioStatus)
  276  def robot_audio(robot_id: str, monitor: bool = Query(False), services: Services = Depends(get_services)) -> AudioStatus:
  277      """This robot's microphone: stream state and level.
  278  
  279      ``monitor=true`` (the Microphone panel) also holds a capture session on the robot's audio
  280      service, which closes a few seconds after the last monitored read. Without it nothing is opened.
  281      """
  282      return services.robots.resolve(robot_id, allow_active=True).audio_status(monitor=monitor)
  283  
  284  
  285  # PCM sent to a listener at least this often (the robot sends 20 ms frames).
  286  AUDIO_POLL_S = 0.02
  287  
  288  
  289  @router.get("/audio/stream.wav", response_class=StreamingResponse)
  290  async def robot_audio_stream(robot_id: str, request: Request, services: Services = Depends(get_services)) -> StreamingResponse:
  291      """The live microphone as an endless 16-bit WAV, until the client goes away; holds the capture session meanwhile."""
  292      adapter = services.robots.resolve(robot_id, allow_active=True)
  293      store = adapter.audio_source()
  294      if store is None:
  295          raise ApiProblem(ErrorCode.NOT_FOUND, adapter.audio_status().detail, robot_id=adapter.robot_id)
  296      store.open_listener()
  297  
  298      async def pcm():  # type: ignore[no-untyped-def]
  299          try:
  300              # The header needs the format: wait for the session's first frames (or the client to leave).
  301              while store.format()[0] is None or not store.chunks_after(0):
  302                  if await request.is_disconnected():
  303                      return
  304                  await asyncio.sleep(0.1)
  305              rate, channels = store.format()
  306              yield wav_header(rate, channels)
  307              last = store.latest_seq() - 1  # start at the newest frame: low latency
  308              while not await request.is_disconnected():
  309                  for chunk in store.chunks_after(last):
  310                      last = chunk.seq
  311                      if (chunk.rate, chunk.channels) == (rate, channels):  # a format change would corrupt the WAV
  312                          yield chunk.pcm
  313                  await asyncio.sleep(AUDIO_POLL_S)
  314          finally:
  315              store.close_listener()
  316  
  317      return StreamingResponse(pcm(), media_type="audio/wav", headers={**NO_CACHE, "X-Robot-Id": adapter.robot_id})
  318  
  319  
  320  @router.get("/teleop/status", response_model=TeleopStatusResponse)
  321  def robot_teleop_status(robot_id: str, services: Services = Depends(get_services)) -> TeleopStatusResponse:
  322      services.robots.teleop(robot_id, allow_active=True)
  323      snap = services.robots.telemetry(robot_id).snapshot()
  324      return TeleopStatusResponse(robot_id=snap.robot_id, **snap.teleop.model_dump())
  325  
  326  
  327  @router.get("/motions/catalog", response_model=MotionCatalogResponse)
  328  def robot_motion_catalog(robot_id: str, services: Services = Depends(get_services)) -> MotionCatalogResponse:
  329      return services.motion_requests.catalog(robot_id)
  330  
  331  
  332  @router.get("/motions/log", response_model=list[MotionRequestRecord])
  333  def robot_motion_log(
  334      robot_id: str, limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services)
  335  ) -> list[MotionRequestRecord]:
  336      return services.motion_requests.log(robot_id, limit)
  337  
  338  
  339  @router.get("/motions/status", response_model=MotionStatusResponse)
  340  def robot_motion_status(robot_id: str, services: Services = Depends(get_services)) -> MotionStatusResponse:
  341      """Motion lifecycle of this robot (Stage 16): execution facts, active and last request, robot report."""
  342      return services.motion_requests.status(robot_id)
  343  
  344  
  345  # ---- commands (explicit robot id only) ------------------------------------------
  346  
  347  
  348  @router.post("/teleop/cmd-vel", response_model=CommandResult)
  349  def robot_cmd_vel(robot_id: str, body: CmdVelRequest, services: Services = Depends(get_services)) -> CommandResult:
  350      return services.robots.teleop(robot_id).cmd_vel(body)
  351  
  352  
  353  @router.post("/teleop/deadman", response_model=CommandResult)
  354  def robot_deadman(robot_id: str, body: DeadmanRequest, services: Services = Depends(get_services)) -> CommandResult:
  355      return services.robots.teleop(robot_id).deadman(body.held, body.request_id)
  356  
  357  
  358  @router.post("/teleop/execute-request", response_model=CommandResult)
  359  def robot_execute_request(
  360      robot_id: str, body: ExecuteRequest, services: Services = Depends(get_services)
  361  ) -> CommandResult:
  362      return services.robots.teleop(robot_id).execute_request(body.requested, body.request_id)
  363  
  364  
  365  @router.post("/teleop/stop", response_model=CommandResult)
  366  def robot_stop(
  367      robot_id: str, body: StopRequest | None = None, services: Services = Depends(get_services)
  368  ) -> CommandResult:
  369      return services.robots.teleop(robot_id).stop(body.request_id if body else None)
  370  
  371  
  372  @router.post("/navigation/goal", response_model=NavigationGoalRecord)
  373  def robot_navigation_goal(
  374      robot_id: str, body: NavigationGoalRequest, services: Services = Depends(get_services)
  375  ) -> NavigationGoalRecord:
  376      """A goal for this robot's own navigation (Stage 26); guard and physical policy first."""
  377      return services.navigation.goal(robot_id, body)
  378  
  379  
  380  @router.post("/navigation/cancel", response_model=NavigationGoalRecord)
  381  def robot_navigation_cancel(
  382      robot_id: str, body: NavigationCancelRequest | None = None, services: Services = Depends(get_services)
  383  ) -> NavigationGoalRecord:
  384      """Navigation stop: cancel this robot's navigation goal. Never the teleop STOP (Stage 26)."""
  385      return services.navigation.cancel(robot_id, body)
  386  
  387  
  388  @router.post("/manipulation/request", response_model=MotionRequestRecord)
  389  def robot_manipulation_request(
  390      robot_id: str, body: ManipulationRequest, services: Services = Depends(get_services)
  391  ) -> MotionRequestRecord:
  392      """One high-level action of this robot's manipulation catalog (Stage 27), through its motion path's guards."""
  393      return services.manipulation.request(robot_id, body)
  394  
  395  
  396  @router.post("/ai/tasks", response_model=Task)
  397  def robot_ai_propose(robot_id: str, body: TaskProposalRequest, services: Services = Depends(get_services)) -> Task:
  398      """Plan a task for this robot (Stage 28): validated against its own catalogs and policies; nothing runs."""
  399      return services.tasks.propose(robot_id, body)
  400  
  401  
  402  @router.post("/ai/tasks/{task_id}/run", response_model=Task)
  403  def robot_ai_run(robot_id: str, task_id: str, services: Services = Depends(get_services)) -> Task:
  404      """Run or continue this robot's task: each command step through the common services and their guards."""
  405      return services.tasks.run(robot_id, task_id)
  406  
  407  
  408  @router.post("/ai/tasks/{task_id}/cancel", response_model=Task)
  409  def robot_ai_cancel(robot_id: str, task_id: str, services: Services = Depends(get_services)) -> Task:
  410      """Stop orchestrating this robot's task (no further step is dispatched)."""
  411      return services.tasks.cancel(robot_id, task_id)
  412  
  413  
  414  @router.post("/motions/{action_id}/request", response_model=MotionRequestRecord)
  415  def robot_motion_request(
  416      robot_id: str,
  417      action_id: str,
  418      body: MotionRequestBody | None = None,
  419      services: Services = Depends(get_services),
  420  ) -> MotionRequestRecord:
  421      """Validate (``mode: dry_run``) or execute (``mode: execute``) one catalog action.
  422  
  423      Execution is refused unless the robot's motion path reports a software
  424      execution path (``catalog.execution``); no robot has one today.
  425      """
  426      return services.motion_requests.request(robot_id, action_id, body)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Canonical robot-scoped routes: ``/api/robots/{robot_id}/...`` (Stage 06). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The robot is named in the path. ``services.robots`` (``RobotScope``) resolves | Statement / continuation | Contributes The robot is named in the path. ``services.robots`` (``RobotScope``) resolves to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | it, checks its capability and integration state, and returns the backend | Statement / continuation | Contributes it, checks its capability and integration state, and returns the backend to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | path that serves that robot, or raises a common error. | Statement / continuation | Contributes path that serves that robot, or raises a common error. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | The teleop and motion handlers here are the one implementation of each | Statement / continuation | Contributes The teleop and motion handlers here are the one implementation of each to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | teleop command (Stage 14) and motion read / request (Stage 15): the dashboard | Statement / continuation | Contributes teleop command (Stage 14) and motion read / request (Stage 15): the dashboard to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | frontend calls them, and the deprecated ``/api/teleop/*`` and | Statement / continuation | Contributes frontend calls them, and the deprecated ``/api/teleop/*`` and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ``/api/motions/*`` aliases (``app.api.teleop``, ``app.api.motions``) delegate | Statement / continuation | Contributes ``/api/motions/*`` aliases (``app.api.teleop``, ``app.api.motions``) delegate to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | to them. | Statement / continuation | Contributes to them. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | * Reads accept ``robot_id = "active"`` (the selected robot). The response | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | names the robot it is about. | Statement / continuation | Contributes names the robot it is about. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | * Commands need an explicit robot id. They also pass the Stage 05 command | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | target guard: the robot must be the active robot. | Statement / continuation | Contributes target guard: the robot must be the active robot. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from fastapi import APIRouter, Depends, Query, Request | Python import | from fastapi import APIRouter, Depends, Query, Request | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from fastapi.responses import Response, StreamingResponse | Python import | from fastapi.responses import Response, StreamingResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest | Python import | from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord, MotionStatusResponse | Python import | from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord, MotionStatusResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse | Python import | from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.models.health import RobotHealthSnapshot | Python import | from app.models.health import RobotHealthSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.models.runtime import RobotRuntimeSnapshot | Python import | from app.models.runtime import RobotRuntimeSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.models.ai import AiState | Python import | from app.models.ai import AiState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.models.audio import AudioStatus, wav_header | Python import | from app.models.audio import AudioStatus, wav_header | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.models.cameras import CameraFrameMedia, CameraList | Python import | from app.models.cameras import CameraFrameMedia, CameraList | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from app.models.ai_tasks import AiContext, Task, TaskList, TaskProposalRequest | Python import | from app.models.ai_tasks import AiContext, Task, TaskList, TaskProposalRequest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from app.models.logs import NativeAudit | Python import | from app.models.logs import NativeAudit | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from app.models.mapping import MappingRequest, MappingStatus | Python import | from app.models.mapping import MappingRequest, MappingStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from app.models.manipulation import ManipulationRequest, ManipulationSnapshot | Python import | from app.models.manipulation import ManipulationRequest, ManipulationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot | Python import | from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from app.models.perception_runtime import PerceptionFunctionsRequest, PerceptionRuntimeStatus | Python import | from app.models.perception_runtime import PerceptionFunctionsRequest, PerceptionRuntimeStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | from app.models.safety import SafetySnapshot | Python import | from app.models.safety import SafetySnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 | from app.models.sensors import SensorSnapshot | Python import | from app.models.sensors import SensorSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 | from app.models.status import DashboardSnapshot, TeleopStatusResponse | Python import | from app.models.status import DashboardSnapshot, TeleopStatusResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 45 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 47 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | router = APIRouter(prefix="/robots/{robot_id}", tags=["robot-scoped"]) | Assignment / annotation | Updates router from APIRouter(prefix='/robots/{robot_id}', tags=['robot-scoped']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | # ---- reads ------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | @router.get("/status", response_model=RobotStatusResponse) | Function or method call | Applies router.get to '/status'. | Runs when module / file scope reaches the expression. | router.get |
| 56 | def robot_status(robot_id: str, services: Services = Depends(get_services)) -&gt; RobotStatusResponse: | Function definition | Binds robot_status with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_status |
| 57 | """What the dashboard can do with this robot now. Metadata only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 58 | return services.robots.status(robot_id) | Return | Exits with services.robots.status(robot_id). | Control and any result return to the caller. | Caller |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | @router.get("/runtime", response_model=RobotRuntimeSnapshot) | Function or method call | Applies router.get to '/runtime'. | Runs when module / file scope reaches the expression. | router.get |
| 62 | def robot_runtime(robot_id: str, services: Services = Depends(get_services)) -&gt; RobotRuntimeSnapshot: | Function definition | Binds robot_runtime with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_runtime |
| 63 | """Lifecycle and connection of this robot (Stage 10). Never loads or connects a runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 64 | return services.runtime_manager.snapshot(robot_id) | Return | Exits with services.runtime_manager.snapshot(robot_id). | Control and any result return to the caller. | Caller |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | @router.get("/health", response_model=RobotHealthSnapshot) | Function or method call | Applies router.get to '/health'. | Runs when module / file scope reaches the expression. | router.get |
| 68 | def robot_health(robot_id: str, services: Services = Depends(get_services)) -&gt; RobotHealthSnapshot: | Function definition | Binds robot_health with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_health |
| 69 | """Robot-neutral health of this robot (Stage 11). Never loads or connects a runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 70 | return services.health.robot(robot_id) | Return | Exits with services.health.robot(robot_id). | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | @router.get("/capabilities", response_model=RobotCapabilitiesResponse) | Function or method call | Applies router.get to '/capabilities'. | Runs when module / file scope reaches the expression. | router.get |
| 74 | def robot_capabilities(robot_id: str, services: Services = Depends(get_services)) -&gt; RobotCapabilitiesResponse: | Function definition | Binds robot_capabilities with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_capabilities |
| 75 | return services.robots.capabilities(robot_id) | Return | Exits with services.robots.capabilities(robot_id). | Control and any result return to the caller. | Caller |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | @router.get("/telemetry", response_model=DashboardSnapshot) | Function or method call | Applies router.get to '/telemetry'. | Runs when module / file scope reaches the expression. | router.get |
| 79 | def robot_telemetry(robot_id: str, services: Services = Depends(get_services)) -&gt; DashboardSnapshot: | Function definition | Binds robot_telemetry with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_telemetry |
| 80 | """The live snapshot of this robot (same model as the WebSocket ``snapshot``).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 81 | return services.robots.telemetry(robot_id).snapshot() | Return | Exits with services.robots.telemetry(robot_id).snapshot(). | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | @router.get("/sensors", response_model=SensorSnapshot) | Function or method call | Applies router.get to '/sensors'. | Runs when module / file scope reaches the expression. | router.get |
| 85 | def robot_sensors(robot_id: str, services: Services = Depends(get_services)) -&gt; SensorSnapshot: | Function definition | Binds robot_sensors with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_sensors |
| 86 | """This robot's sensors in the common model (Stage 23). Never loads, connects or starts a runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 87 | return services.sensors.snapshot(robot_id) | Return | Exits with services.sensors.snapshot(robot_id). | Control and any result return to the caller. | Caller |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | @router.get("/safety", response_model=SafetySnapshot) | Function or method call | Applies router.get to '/safety'. | Runs when module / file scope reaches the expression. | router.get |
| 91 | def robot_safety(robot_id: str, services: Services = Depends(get_services)) -&gt; SafetySnapshot: | Function definition | Binds robot_safety with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_safety |
| 92 | """Policy decisions and reported facts about this robot (Stage 24). Read-only; not a safety authority.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 93 | return services.safety.snapshot(robot_id) | Return | Exits with services.safety.snapshot(robot_id). | Control and any result return to the caller. | Caller |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | @router.get("/perception", response_model=PerceptionSnapshot) | Function or method call | Applies router.get to '/perception'. | Runs when module / file scope reaches the expression. | router.get |
| 97 | def robot_perception(robot_id: str, services: Services = Depends(get_services)) -&gt; PerceptionSnapshot: | Function definition | Binds robot_perception with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_perception |
| 98 | """Outputs of this robot's own perception system (Stage 25). Display only; never starts anything.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 99 | return services.perception.snapshot(robot_id) | Return | Exits with services.perception.snapshot(robot_id). | Control and any result return to the caller. | Caller |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | @router.get("/perception/runtime", response_model=PerceptionRuntimeStatus) | Function or method call | Applies router.get to '/perception/runtime'. | Runs when module / file scope reaches the expression. | router.get |
| 103 | def robot_perception_runtime(robot_id: str, services: Services = Depends(get_services)) -&gt; PerceptionRuntimeStatus: | Function definition | Binds robot_perception_runtime with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_perception_runtime |
| 104 | """The dashboard's own perception functions: which are on, their state and the latest results. Never starts anything.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 105 | return services.perception_runtime.status(robot_id) | Return | Exits with services.perception_runtime.status(robot_id). | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | @router.put("/perception/runtime", response_model=PerceptionRuntimeStatus) | Function or method call | Applies router.put to '/perception/runtime'. | Runs when module / file scope reaches the expression. | router.put |
| 109 | def robot_perception_runtime_configure(robot_id: str, body: PerceptionFunctionsRequest, | Function definition | Binds robot_perception_runtime_configure with arguments robot_id: str, body: PerceptionFunctionsRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_perception_runtime_configure |
| 110 | services: Services = Depends(get_services)) -&gt; PerceptionRuntimeStatus: | Function or method call | Applies Depends to get_services. | Runs when robot_perception_runtime_configure reaches the expression. | Depends |
| 111 | """Switches perception functions on / off (the active robot only). Only those switched on run; none on = no worker.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 112 | return services.perception_runtime.configure(robot_id, dict(body.functions)) | Return | Exits with services.perception_runtime.configure(robot_id, dict(body.functions)). | Control and any result return to the caller. | Caller |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | @router.get("/perception/runtime/frames/{which}", response_class=Response) | Function or method call | Applies router.get to '/perception/runtime/frames/{which}'. | Runs when module / file scope reaches the expression. | router.get |
| 116 | def robot_perception_runtime_frame(robot_id: str, which: str, seq: int \| None = Query(None), | Function definition | Binds robot_perception_runtime_frame with arguments robot_id: str, which: str, seq: int \| None=Query(None), services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_perception_runtime_frame |
| 117 | services: Services = Depends(get_services)) -&gt; Response: | Function or method call | Applies Depends to get_services. | Runs when robot_perception_runtime_frame reaches the expression. | Depends |
| 118 | """A processed frame as JPEG: ``color`` (the camera image) or ``depth`` (colourised); ``seq`` names the results it belongs to.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 119 | if which not in ("color", "depth"): | Conditional | Checks which not in ('color', 'depth'). | Only the matching branch executes in robot_perception_runtime_frame. | Branch body |
| 120 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No processed frame '{which}' (color or depth)", robot_id=robot_id) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f"No processed frame '{which}' (color or depth)", robot_id=robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 121 | rid = services.robots.resolve(robot_id, allow_active=True).robot_id | Assignment / annotation | Updates rid from services.robots.resolve(robot_id, allow_active=True).robot_id. | Evaluated in robot_perception_runtime_frame; state changes may affect later calls. | rid |
| 122 | found = services.perception_runtime.frame(rid, which, seq) | Assignment / annotation | Updates found from services.perception_runtime.frame(rid, which, seq). | Evaluated in robot_perception_runtime_frame; state changes may affect later calls. | found |
| 123 | if found is None: | Conditional | Checks found is None. | Only the matching branch executes in robot_perception_runtime_frame. | Branch body |
| 124 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No processed {which} frame" + (f" {seq}" if seq is not None else ""), robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f'No processed {which} frame' + (f' {seq}' if seq is not None else ''), robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 125 | n, data = found | Assignment / annotation | Updates (n, data) from found. | Evaluated in robot_perception_runtime_frame; state changes may affect later calls. | (n, data) |
| 126 | # No JSON body to carry robot_id: the header names the robot the image is from. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | return Response(content=data, media_type="image/jpeg", headers={**NO_CACHE, "X-Robot-Id": rid, "X-Result-Seq": str(n)}) | Return | Exits with Response(content=data, media_type='image/jpeg', headers={**NO_CACHE, 'X-Robot-Id': rid, 'X-Result-Seq': str(n)}). | Control and any result return to the caller. | Caller |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | @router.get("/navigation", response_model=NavigationSnapshot) | Function or method call | Applies router.get to '/navigation'. | Runs when module / file scope reaches the expression. | router.get |
| 131 | def robot_navigation(robot_id: str, services: Services = Depends(get_services)) -&gt; NavigationSnapshot: | Function definition | Binds robot_navigation with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_navigation |
| 132 | """Navigation state of this robot (Stage 26): map, localization, pose, path, goal, offered commands.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 133 | return services.navigation.snapshot(robot_id) | Return | Exits with services.navigation.snapshot(robot_id). | Control and any result return to the caller. | Caller |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | def _grid_response(rid: str, grid, what: str) -&gt; Response:  # type: ignore[no-untyped-def] | Function definition | Binds _grid_response with arguments rid: str, grid, what: str . | Defines the callable during module or class initialization; body runs on invocation. | _grid_response |
| 137 | if grid is None: | Conditional | Checks grid is None. | Only the matching branch executes in _grid_response. | Branch body |
| 138 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No occupancy grid for {what}", robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f'No occupancy grid for {what}', robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 139 | # One byte per cell, row 0 at the origin (0 free, 100 occupied, 255 unknown); the headers describe it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | return Response(content=grid.data, media_type="application/octet-stream", headers={ | Return | Exits with Response(content=grid.data, media_type='application/octet-stream', headers={**NO_CACHE, 'X-Robot-Id': rid, 'X-Map-Seq': str(grid.seq), 'X-Map-Wi…. | Control and any result return to the caller. | Caller |
| 141 | **NO_CACHE, "X-Robot-Id": rid, "X-Map-Seq": str(grid.seq), "X-Map-Width": str(grid.width), "X-Map-Height": str(grid.height), | Function or method call | Applies str to grid.seq. | Runs when _grid_response reaches the expression. | str |
| 142 | "X-Map-Resolution": f"{grid.resolution:.6f}", "X-Map-Origin-X": f"{grid.origin_x:.6f}", "X-Map-Origin-Y": f"{grid.origin_y:.6f}"}) | Statement / continuation | Contributes "X-Map-Resolution": f"{grid.resolution:.6f}", "X-Map-Origin-X": f"{grid.origin_x:.6f}", "X-Map-Origin-Y": f"{grid.origin_y:.6f}"}) to the surrounding expression, declaration or configuration. | Interpreted in _grid_response; effects depend on adjacent lines. | Enclosing construct |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | @router.get("/navigation/mapping", response_model=MappingStatus) | Function or method call | Applies router.get to '/navigation/mapping'. | Runs when module / file scope reaches the expression. | router.get |
| 146 | def robot_mapping(robot_id: str, services: Services = Depends(get_services)) -&gt; MappingStatus: | Function definition | Binds robot_mapping with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_mapping |
| 147 | """RTAB-Map mapping run by the dashboard (head RGB-D + IMU): state, inputs, SLAM, pose, saved maps. Never starts anything.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 148 | return services.mapping.status(robot_id) | Return | Exits with services.mapping.status(robot_id). | Control and any result return to the caller. | Caller |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | @router.put("/navigation/mapping", response_model=MappingStatus) | Function or method call | Applies router.put to '/navigation/mapping'. | Runs when module / file scope reaches the expression. | router.put |
| 152 | def robot_mapping_configure(robot_id: str, body: MappingRequest, services: Services = Depends(get_services)) -&gt; MappingStatus: | Function definition | Binds robot_mapping_configure with arguments robot_id: str, body: MappingRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_mapping_configure |
| 153 | """Start (new map, continue the working map or a saved one) or stop mapping; the active robot only. Reads sensors only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 154 | return services.mapping.configure(robot_id, body) | Return | Exits with services.mapping.configure(robot_id, body). | Control and any result return to the caller. | Caller |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | @router.get("/navigation/mapping/grid", response_class=Response) | Function or method call | Applies router.get to '/navigation/mapping/grid'. | Runs when module / file scope reaches the expression. | router.get |
| 158 | def robot_mapping_grid(robot_id: str, seq: int \| None = Query(None), services: Services = Depends(get_services)) -&gt; Response: | Function definition | Binds robot_mapping_grid with arguments robot_id: str, seq: int \| None=Query(None), services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_mapping_grid |
| 159 | """The working map's occupancy grid (binary); ``seq`` names the grid the status described.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 160 | rid = services.robots.resolve(robot_id, allow_active=True).robot_id | Assignment / annotation | Updates rid from services.robots.resolve(robot_id, allow_active=True).robot_id. | Evaluated in robot_mapping_grid; state changes may affect later calls. | rid |
| 161 | return _grid_response(rid, services.mapping.grid(rid, seq), "the working map" + (f" (seq {seq})" if seq is not None else "")) | Return | Exits with _grid_response(rid, services.mapping.grid(rid, seq), 'the working map' + (f' (seq {seq})' if seq is not None else '')). | Control and any result return to the caller. | Caller |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | @router.put("/navigation/maps/{name}", response_model=MappingStatus) | Function or method call | Applies router.put to '/navigation/maps/{name}'. | Runs when module / file scope reaches the expression. | router.put |
| 165 | def robot_map_save(robot_id: str, name: str, services: Services = Depends(get_services)) -&gt; MappingStatus: | Function definition | Binds robot_map_save with arguments robot_id: str, name: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_map_save |
| 166 | """Save the stopped working map under ``name`` (database, map.pgm / map.yaml, grid).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 167 | return services.mapping.save(robot_id, name) | Return | Exits with services.mapping.save(robot_id, name). | Control and any result return to the caller. | Caller |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | @router.delete("/navigation/maps/{name}", response_model=MappingStatus) | Function or method call | Applies router.delete to '/navigation/maps/{name}'. | Runs when module / file scope reaches the expression. | router.delete |
| 171 | def robot_map_delete(robot_id: str, name: str, services: Services = Depends(get_services)) -&gt; MappingStatus: | Function definition | Binds robot_map_delete with arguments robot_id: str, name: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_map_delete |
| 172 | return services.mapping.delete(robot_id, name) | Return | Exits with services.mapping.delete(robot_id, name). | Control and any result return to the caller. | Caller |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | @router.get("/navigation/maps/{name}/grid", response_class=Response) | Function or method call | Applies router.get to '/navigation/maps/{name}/grid'. | Runs when module / file scope reaches the expression. | router.get |
| 176 | def robot_saved_map_grid(robot_id: str, name: str, services: Services = Depends(get_services)) -&gt; Response: | Function definition | Binds robot_saved_map_grid with arguments robot_id: str, name: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_saved_map_grid |
| 177 | """A saved map's occupancy grid (binary, as ``/navigation/mapping/grid``).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 178 | rid = services.robots.resolve(robot_id, allow_active=True).robot_id | Assignment / annotation | Updates rid from services.robots.resolve(robot_id, allow_active=True).robot_id. | Evaluated in robot_saved_map_grid; state changes may affect later calls. | rid |
| 179 | return _grid_response(rid, services.mapping.saved_grid(rid, name), f"the saved map '{name}'") | Return | Exits with _grid_response(rid, services.mapping.saved_grid(rid, name), f"the saved map '{name}'"). | Control and any result return to the caller. | Caller |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | @router.get("/manipulation", response_model=ManipulationSnapshot) | Function or method call | Applies router.get to '/manipulation'. | Runs when module / file scope reaches the expression. | router.get |
| 183 | def robot_manipulation(robot_id: str, services: Services = Depends(get_services)) -&gt; ManipulationSnapshot: | Function definition | Binds robot_manipulation with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_manipulation |
| 184 | """Manipulation catalog and state of this robot (Stage 27): arms, hands, targets, offered actions.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 185 | return services.manipulation.snapshot(robot_id) | Return | Exits with services.manipulation.snapshot(robot_id). | Control and any result return to the caller. | Caller |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | @router.get("/ai/context", response_model=AiContext) | Function or method call | Applies router.get to '/ai/context'. | Runs when module / file scope reaches the expression. | router.get |
| 189 | def robot_ai_context(robot_id: str, services: Services = Depends(get_services)) -&gt; AiContext: | Function definition | Binds robot_ai_context with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_ai_context |
| 190 | """The common state the AI layer may read about this robot (Stage 28); never vendor objects.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 191 | return services.tasks.context(robot_id) | Return | Exits with services.tasks.context(robot_id). | Control and any result return to the caller. | Caller |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | @router.get("/ai/conversation", response_model=AiState) | Function or method call | Applies router.get to '/ai/conversation'. | Runs when module / file scope reaches the expression. | router.get |
| 195 | def robot_ai_conversation( | Function definition | Binds robot_ai_conversation with arguments robot_id: str, limit: int=Query(100, ge=1, le=200), services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_ai_conversation |
| 196 | robot_id: str, limit: int = Query(100, ge=1, le=200), services: Services = Depends(get_services) | Function or method call | Applies Query to 100. | Runs when robot_ai_conversation reaches the expression. | Query |
| 197 | ) -&gt; AiState: | Statement / continuation | Contributes ) -&gt; AiState: to the surrounding expression, declaration or configuration. | Interpreted in robot_ai_conversation; effects depend on adjacent lines. | Enclosing construct |
| 198 | """This robot's own AI conversation (read-only), from its telemetry path (Stage 28).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 199 | return services.robots.telemetry(robot_id).ai_state(limit) | Return | Exits with services.robots.telemetry(robot_id).ai_state(limit). | Control and any result return to the caller. | Caller |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | @router.get("/ai/tasks", response_model=TaskList) | Function or method call | Applies router.get to '/ai/tasks'. | Runs when module / file scope reaches the expression. | router.get |
| 203 | def robot_ai_tasks(robot_id: str, services: Services = Depends(get_services)) -&gt; TaskList: | Function definition | Binds robot_ai_tasks with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_ai_tasks |
| 204 | """This robot's AI tasks, newest first (Stage 28).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 205 | return services.tasks.tasks(robot_id) | Return | Exits with services.tasks.tasks(robot_id). | Control and any result return to the caller. | Caller |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | @router.get("/ai/tasks/{task_id}", response_model=Task) | Function or method call | Applies router.get to '/ai/tasks/{task_id}'. | Runs when module / file scope reaches the expression. | router.get |
| 209 | def robot_ai_task(robot_id: str, task_id: str, services: Services = Depends(get_services)) -&gt; Task: | Function definition | Binds robot_ai_task with arguments robot_id: str, task_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_ai_task |
| 210 | return services.tasks.get(robot_id, task_id) | Return | Exits with services.tasks.get(robot_id, task_id). | Control and any result return to the caller. | Caller |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | @router.get("/audit", response_model=NativeAudit) | Function or method call | Applies router.get to '/audit'. | Runs when module / file scope reaches the expression. | router.get |
| 214 | def robot_native_audit( | Function definition | Binds robot_native_audit with arguments robot_id: str, limit: int=Query(200, ge=1, le=500), services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_native_audit |
| 215 | robot_id: str, limit: int = Query(200, ge=1, le=500), services: Services = Depends(get_services) | Function or method call | Applies Query to 200. | Runs when robot_native_audit reaches the expression. | Query |
| 216 | ) -&gt; NativeAudit: | Statement / continuation | Contributes ) -&gt; NativeAudit: to the surrounding expression, declaration or configuration. | Interpreted in robot_native_audit; effects depend on adjacent lines. | Enclosing construct |
| 217 | """This robot project's own audit records, normalized read-only (Stage 30). Never builds a runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 218 | adapter = services.robots.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from services.robots.resolve(robot_id, allow_active=True). | Evaluated in robot_native_audit; state changes may affect later calls. | adapter |
| 219 | audit = adapter.native_audit(limit) | Assignment / annotation | Updates audit from adapter.native_audit(limit). | Evaluated in robot_native_audit; state changes may affect later calls. | audit |
| 220 | if audit.robot_id != adapter.robot_id: | Conditional | Checks audit.robot_id != adapter.robot_id. | Only the matching branch executes in robot_native_audit. | Branch body |
| 221 | raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Audit of {audit.robot_id} received for {adapter.robot_id}; refused", | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'Audit of {audit.robot_id} received for {adapter.robot_id}; refused', robot_id=adapter.robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 222 | robot_id=adapter.robot_id) | Statement / continuation | Contributes robot_id=adapter.robot_id) to the surrounding expression, declaration or configuration. | Interpreted in robot_native_audit; effects depend on adjacent lines. | Enclosing construct |
| 223 | return audit | Return | Exits with audit. | Control and any result return to the caller. | Caller |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | @router.get("/cameras", response_model=CameraList) | Function or method call | Applies router.get to '/cameras'. | Runs when module / file scope reaches the expression. | router.get |
| 227 | def robot_cameras(robot_id: str, services: Services = Depends(get_services)) -&gt; CameraList: | Function definition | Binds robot_cameras with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_cameras |
| 228 | """This robot's camera streams (Teleop panels): topic, state, rate. Never starts anything.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 229 | return services.robots.resolve(robot_id, allow_active=True).camera_streams() | Return | Exits with services.robots.resolve(robot_id, allow_active=True).camera_streams(). | Control and any result return to the caller. | Caller |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | NO_CACHE = {"Cache-Control": "no-store"} | Assignment / annotation | Updates NO_CACHE from {'Cache-Control': 'no-store'}. | Evaluated in module / file scope; state changes may affect later calls. | NO_CACHE |
| 233 | # Upper bound of frames sent per MJPEG stream (the robot's own rate is usually lower). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 234 | MJPEG_MAX_FPS = 30.0 | Assignment / annotation | Updates MJPEG_MAX_FPS from 30.0. | Evaluated in module / file scope; state changes may affect later calls. | MJPEG_MAX_FPS |
| 235 | MJPEG_BOUNDARY = "frame" | Assignment / annotation | Updates MJPEG_BOUNDARY from 'frame'. | Evaluated in module / file scope; state changes may affect later calls. | MJPEG_BOUNDARY |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | @router.get("/cameras/{key}/frame", response_class=Response) | Function or method call | Applies router.get to '/cameras/{key}/frame'. | Runs when module / file scope reaches the expression. | router.get |
| 239 | def robot_camera_frame(robot_id: str, key: str, services: Services = Depends(get_services)) -&gt; Response: | Function definition | Binds robot_camera_frame with arguments robot_id: str, key: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_camera_frame |
| 240 | """The latest frame of one camera stream, as the robot sent it. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | COMPRESSED: the JPEG / PNG. RAW: the sensor_msgs/Image pixel bytes, described by the | Statement / continuation | Contributes COMPRESSED: the JPEG / PNG. RAW: the sensor_msgs/Image pixel bytes, described by the to the surrounding expression, declaration or configuration. | Interpreted in robot_camera_frame; effects depend on adjacent lines. | Enclosing construct |
| 243 | ``X-Image-Width / -Height / -Encoding / -Step / -Big-Endian`` headers (drawn by the browser). | Statement / continuation | Contributes ``X-Image-Width / -Height / -Encoding / -Step / -Big-Endian`` headers (drawn by the browser). to the surrounding expression, declaration or configuration. | Interpreted in robot_camera_frame; effects depend on adjacent lines. | Enclosing construct |
| 244 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in robot_camera_frame; effects depend on adjacent lines. | Enclosing construct |
| 245 | adapter = services.robots.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from services.robots.resolve(robot_id, allow_active=True). | Evaluated in robot_camera_frame; state changes may affect later calls. | adapter |
| 246 | frame = adapter.camera_frame(key) | Assignment / annotation | Updates frame from adapter.camera_frame(key). | Evaluated in robot_camera_frame; state changes may affect later calls. | frame |
| 247 | if frame is None: | Conditional | Checks frame is None. | Only the matching branch executes in robot_camera_frame. | Branch body |
| 248 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No frame from camera stream '{key}' yet", robot_id=adapter.robot_id) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f"No frame from camera stream '{key}' yet", robot_id=adapter.robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 249 | # No JSON body to carry robot_id: the header names the robot the image is from. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | headers = {**NO_CACHE, "X-Robot-Id": adapter.robot_id, "X-Frame-Seq": str(frame.seq), | Assignment / annotation | Updates headers from {**NO_CACHE, 'X-Robot-Id': adapter.robot_id, 'X-Frame-Seq': str(frame.seq), 'X-Image-Width': str(frame.width), 'X-Image-Height': str(frame.height), 'X-Image-En…. | Evaluated in robot_camera_frame; state changes may affect later calls. | headers |
| 251 | "X-Image-Width": str(frame.width), "X-Image-Height": str(frame.height), "X-Image-Encoding": frame.encoding, | Function or method call | Applies str to frame.width. | Runs when robot_camera_frame reaches the expression. | str |
| 252 | "X-Image-Step": str(frame.step), "X-Image-Big-Endian": "1" if frame.big_endian else "0"} | Function or method call | Applies str to frame.step. | Runs when robot_camera_frame reaches the expression. | str |
| 253 | return Response(content=frame.data, media_type=frame.content_type, headers=headers) | Return | Exits with Response(content=frame.data, media_type=frame.content_type, headers=headers). | Control and any result return to the caller. | Caller |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | @router.get("/cameras/{key}/stream.mjpg", response_class=StreamingResponse) | Function or method call | Applies router.get to '/cameras/{key}/stream.mjpg'. | Runs when module / file scope reaches the expression. | router.get |
| 257 | async def robot_camera_stream(robot_id: str, key: str, request: Request, services: Services = Depends(get_services)) -&gt; StreamingResponse: | Asynchronous function | Binds robot_camera_stream with arguments robot_id: str, key: str, request: Request, services: Services=Depends(get_services) . | Body runs when called; await points may yield to the event loop. | robot_camera_stream |
| 258 | """A compressed camera stream as MJPEG (for an &lt;img&gt;): each new frame once, until the client goes away.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 259 | adapter = services.robots.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from services.robots.resolve(robot_id, allow_active=True). | Evaluated in robot_camera_stream; state changes may affect later calls. | adapter |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | async def frames():  # type: ignore[no-untyped-def] | Asynchronous function | Binds frames with arguments (none) . | Body runs when called; await points may yield to the event loop. | frames |
| 262 | last_seq = None | Assignment / annotation | Updates last_seq from None. | Evaluated in robot_camera_stream.frames; state changes may affect later calls. | last_seq |
| 263 | while not await request.is_disconnected(): | Conditional loop | Repeats while not await request.is_disconnected() is true. | Runs until the guard changes or control exits. | Loop body |
| 264 | frame = adapter.camera_frame(key) | Assignment / annotation | Updates frame from adapter.camera_frame(key). | Evaluated in robot_camera_stream.frames; state changes may affect later calls. | frame |
| 265 | if frame is not None and frame.seq != last_seq and frame.media == CameraFrameMedia.COMPRESSED: | Conditional | Checks frame is not None and frame.seq != last_seq and (frame.media == CameraFrameMedia.COMPRESSED). | Only the matching branch executes in robot_camera_stream.frames. | Branch body |
| 266 | last_seq = frame.seq | Assignment / annotation | Updates last_seq from frame.seq. | Evaluated in robot_camera_stream.frames; state changes may affect later calls. | last_seq |
| 267 | head = f"--{MJPEG_BOUNDARY}\\r\\nContent-Type: {frame.content_type}\\r\\nContent-Length: {len(frame.data)}\\r\\n\\r\\n" | Assignment / annotation | Updates head from f'--{MJPEG_BOUNDARY}\\r\\nContent-Type: {frame.content_type}\\r\\nContent-Length: {len(frame.data)}\\r\\n\\r\\n'. | Evaluated in robot_camera_stream.frames; state changes may affect later calls. | head |
| 268 | yield head.encode() + frame.data + b"\\r\\n" | Function or method call | Applies head.encode to the configured arguments. | Runs when robot_camera_stream.frames reaches the expression. | head.encode |
| 269 | await asyncio.sleep(1.0 / MJPEG_MAX_FPS) | Function or method call | Applies asyncio.sleep to 1.0 / MJPEG_MAX_FPS. | Runs when robot_camera_stream.frames reaches the expression. | asyncio.sleep |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | return StreamingResponse(frames(), media_type=f"multipart/x-mixed-replace; boundary={MJPEG_BOUNDARY}", | Return | Exits with StreamingResponse(frames(), media_type=f'multipart/x-mixed-replace; boundary={MJPEG_BOUNDARY}', headers={**NO_CACHE, 'X-Robot-Id': adapter.robot…. | Control and any result return to the caller. | Caller |
| 272 | headers={**NO_CACHE, "X-Robot-Id": adapter.robot_id}) | Statement / continuation | Contributes headers={**NO_CACHE, "X-Robot-Id": adapter.robot_id}) to the surrounding expression, declaration or configuration. | Interpreted in robot_camera_stream; effects depend on adjacent lines. | Enclosing construct |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | @router.get("/audio", response_model=AudioStatus) | Function or method call | Applies router.get to '/audio'. | Runs when module / file scope reaches the expression. | router.get |
| 276 | def robot_audio(robot_id: str, monitor: bool = Query(False), services: Services = Depends(get_services)) -&gt; AudioStatus: | Function definition | Binds robot_audio with arguments robot_id: str, monitor: bool=Query(False), services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_audio |
| 277 | """This robot's microphone: stream state and level. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | ``monitor=true`` (the Microphone panel) also holds a capture session on the robot's audio | Statement / continuation | Contributes ``monitor=true`` (the Microphone panel) also holds a capture session on the robot's audio to the surrounding expression, declaration or configuration. | Interpreted in robot_audio; effects depend on adjacent lines. | Enclosing construct |
| 280 | service, which closes a few seconds after the last monitored read. Without it nothing is opened. | Statement / continuation | Contributes service, which closes a few seconds after the last monitored read. Without it nothing is opened. to the surrounding expression, declaration or configuration. | Interpreted in robot_audio; effects depend on adjacent lines. | Enclosing construct |
| 281 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in robot_audio; effects depend on adjacent lines. | Enclosing construct |
| 282 | return services.robots.resolve(robot_id, allow_active=True).audio_status(monitor=monitor) | Return | Exits with services.robots.resolve(robot_id, allow_active=True).audio_status(monitor=monitor). | Control and any result return to the caller. | Caller |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | # PCM sent to a listener at least this often (the robot sends 20 ms frames). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 286 | AUDIO_POLL_S = 0.02 | Assignment / annotation | Updates AUDIO_POLL_S from 0.02. | Evaluated in module / file scope; state changes may affect later calls. | AUDIO_POLL_S |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | @router.get("/audio/stream.wav", response_class=StreamingResponse) | Function or method call | Applies router.get to '/audio/stream.wav'. | Runs when module / file scope reaches the expression. | router.get |
| 290 | async def robot_audio_stream(robot_id: str, request: Request, services: Services = Depends(get_services)) -&gt; StreamingResponse: | Asynchronous function | Binds robot_audio_stream with arguments robot_id: str, request: Request, services: Services=Depends(get_services) . | Body runs when called; await points may yield to the event loop. | robot_audio_stream |
| 291 | """The live microphone as an endless 16-bit WAV, until the client goes away; holds the capture session meanwhile.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 292 | adapter = services.robots.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from services.robots.resolve(robot_id, allow_active=True). | Evaluated in robot_audio_stream; state changes may affect later calls. | adapter |
| 293 | store = adapter.audio_source() | Assignment / annotation | Updates store from adapter.audio_source(). | Evaluated in robot_audio_stream; state changes may affect later calls. | store |
| 294 | if store is None: | Conditional | Checks store is None. | Only the matching branch executes in robot_audio_stream. | Branch body |
| 295 | raise ApiProblem(ErrorCode.NOT_FOUND, adapter.audio_status().detail, robot_id=adapter.robot_id) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, adapter.audio_status().detail, robot_id=adapter.robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 296 | store.open_listener() | Function or method call | Applies store.open_listener to the configured arguments. | Runs when robot_audio_stream reaches the expression. | store.open_listener |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | async def pcm():  # type: ignore[no-untyped-def] | Asynchronous function | Binds pcm with arguments (none) . | Body runs when called; await points may yield to the event loop. | pcm |
| 299 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in robot_audio_stream.pcm; effects depend on adjacent lines. | Enclosing construct |
| 300 | # The header needs the format: wait for the session's first frames (or the client to leave). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 301 | while store.format()[0] is None or not store.chunks_after(0): | Conditional loop | Repeats while store.format()[0] is None or not store.chunks_after(0) is true. | Runs until the guard changes or control exits. | Loop body |
| 302 | if await request.is_disconnected(): | Conditional | Checks await request.is_disconnected(). | Only the matching branch executes in robot_audio_stream.pcm. | Branch body |
| 303 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 304 | await asyncio.sleep(0.1) | Function or method call | Applies asyncio.sleep to 0.1. | Runs when robot_audio_stream.pcm reaches the expression. | asyncio.sleep |
| 305 | rate, channels = store.format() | Assignment / annotation | Updates (rate, channels) from store.format(). | Evaluated in robot_audio_stream.pcm; state changes may affect later calls. | (rate, channels) |
| 306 | yield wav_header(rate, channels) | Function or method call | Applies wav_header to rate, channels. | Runs when robot_audio_stream.pcm reaches the expression. | wav_header |
| 307 | last = store.latest_seq() - 1  # start at the newest frame: low latency | Assignment / annotation | Updates last from store.latest_seq() - 1. | Evaluated in robot_audio_stream.pcm; state changes may affect later calls. | last |
| 308 | while not await request.is_disconnected(): | Conditional loop | Repeats while not await request.is_disconnected() is true. | Runs until the guard changes or control exits. | Loop body |
| 309 | for chunk in store.chunks_after(last): | Iteration | Binds chunk for members of store.chunks_after(last). | Repeats the enclosed operations in robot_audio_stream.pcm. | Loop body |
| 310 | last = chunk.seq | Assignment / annotation | Updates last from chunk.seq. | Evaluated in robot_audio_stream.pcm; state changes may affect later calls. | last |
| 311 | if (chunk.rate, chunk.channels) == (rate, channels):  # a format change would corrupt the WAV | Conditional | Checks (chunk.rate, chunk.channels) == (rate, channels). | Only the matching branch executes in robot_audio_stream.pcm. | Branch body |
| 312 | yield chunk.pcm | Statement / continuation | Contributes yield chunk.pcm to the surrounding expression, declaration or configuration. | Interpreted in robot_audio_stream.pcm; effects depend on adjacent lines. | Enclosing construct |
| 313 | await asyncio.sleep(AUDIO_POLL_S) | Function or method call | Applies asyncio.sleep to AUDIO_POLL_S. | Runs when robot_audio_stream.pcm reaches the expression. | asyncio.sleep |
| 314 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in robot_audio_stream.pcm; effects depend on adjacent lines. | Enclosing construct |
| 315 | store.close_listener() | Function or method call | Applies store.close_listener to the configured arguments. | Runs when robot_audio_stream.pcm reaches the expression. | store.close_listener |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | return StreamingResponse(pcm(), media_type="audio/wav", headers={**NO_CACHE, "X-Robot-Id": adapter.robot_id}) | Return | Exits with StreamingResponse(pcm(), media_type='audio/wav', headers={**NO_CACHE, 'X-Robot-Id': adapter.robot_id}). | Control and any result return to the caller. | Caller |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | @router.get("/teleop/status", response_model=TeleopStatusResponse) | Function or method call | Applies router.get to '/teleop/status'. | Runs when module / file scope reaches the expression. | router.get |
| 321 | def robot_teleop_status(robot_id: str, services: Services = Depends(get_services)) -&gt; TeleopStatusResponse: | Function definition | Binds robot_teleop_status with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_teleop_status |
| 322 | services.robots.teleop(robot_id, allow_active=True) | Function or method call | Applies services.robots.teleop to robot_id. | Runs when robot_teleop_status reaches the expression. | services.robots.teleop |
| 323 | snap = services.robots.telemetry(robot_id).snapshot() | Assignment / annotation | Updates snap from services.robots.telemetry(robot_id).snapshot(). | Evaluated in robot_teleop_status; state changes may affect later calls. | snap |
| 324 | return TeleopStatusResponse(robot_id=snap.robot_id, **snap.teleop.model_dump()) | Return | Exits with TeleopStatusResponse(robot_id=snap.robot_id, **snap.teleop.model_dump()). | Control and any result return to the caller. | Caller |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | @router.get("/motions/catalog", response_model=MotionCatalogResponse) | Function or method call | Applies router.get to '/motions/catalog'. | Runs when module / file scope reaches the expression. | router.get |
| 328 | def robot_motion_catalog(robot_id: str, services: Services = Depends(get_services)) -&gt; MotionCatalogResponse: | Function definition | Binds robot_motion_catalog with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_motion_catalog |
| 329 | return services.motion_requests.catalog(robot_id) | Return | Exits with services.motion_requests.catalog(robot_id). | Control and any result return to the caller. | Caller |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | @router.get("/motions/log", response_model=list[MotionRequestRecord]) | Function or method call | Applies router.get to '/motions/log'. | Runs when module / file scope reaches the expression. | router.get |
| 333 | def robot_motion_log( | Function definition | Binds robot_motion_log with arguments robot_id: str, limit: int=Query(50, ge=1, le=200), services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_motion_log |
| 334 | robot_id: str, limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services) | Function or method call | Applies Query to 50. | Runs when robot_motion_log reaches the expression. | Query |
| 335 | ) -&gt; list[MotionRequestRecord]: | Statement / continuation | Contributes ) -&gt; list[MotionRequestRecord]: to the surrounding expression, declaration or configuration. | Interpreted in robot_motion_log; effects depend on adjacent lines. | Enclosing construct |
| 336 | return services.motion_requests.log(robot_id, limit) | Return | Exits with services.motion_requests.log(robot_id, limit). | Control and any result return to the caller. | Caller |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 339 | @router.get("/motions/status", response_model=MotionStatusResponse) | Function or method call | Applies router.get to '/motions/status'. | Runs when module / file scope reaches the expression. | router.get |
| 340 | def robot_motion_status(robot_id: str, services: Services = Depends(get_services)) -&gt; MotionStatusResponse: | Function definition | Binds robot_motion_status with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_motion_status |
| 341 | """Motion lifecycle of this robot (Stage 16): execution facts, active and last request, robot report.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 342 | return services.motion_requests.status(robot_id) | Return | Exits with services.motion_requests.status(robot_id). | Control and any result return to the caller. | Caller |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | # ---- commands (explicit robot id only) ------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | @router.post("/teleop/cmd-vel", response_model=CommandResult) | Function or method call | Applies router.post to '/teleop/cmd-vel'. | Runs when module / file scope reaches the expression. | router.post |
| 349 | def robot_cmd_vel(robot_id: str, body: CmdVelRequest, services: Services = Depends(get_services)) -&gt; CommandResult: | Function definition | Binds robot_cmd_vel with arguments robot_id: str, body: CmdVelRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_cmd_vel |
| 350 | return services.robots.teleop(robot_id).cmd_vel(body) | Return | Exits with services.robots.teleop(robot_id).cmd_vel(body). | Control and any result return to the caller. | Caller |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | @router.post("/teleop/deadman", response_model=CommandResult) | Function or method call | Applies router.post to '/teleop/deadman'. | Runs when module / file scope reaches the expression. | router.post |
| 354 | def robot_deadman(robot_id: str, body: DeadmanRequest, services: Services = Depends(get_services)) -&gt; CommandResult: | Function definition | Binds robot_deadman with arguments robot_id: str, body: DeadmanRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_deadman |
| 355 | return services.robots.teleop(robot_id).deadman(body.held, body.request_id) | Return | Exits with services.robots.teleop(robot_id).deadman(body.held, body.request_id). | Control and any result return to the caller. | Caller |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | @router.post("/teleop/execute-request", response_model=CommandResult) | Function or method call | Applies router.post to '/teleop/execute-request'. | Runs when module / file scope reaches the expression. | router.post |
| 359 | def robot_execute_request( | Function definition | Binds robot_execute_request with arguments robot_id: str, body: ExecuteRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_execute_request |
| 360 | robot_id: str, body: ExecuteRequest, services: Services = Depends(get_services) | Function or method call | Applies Depends to get_services. | Runs when robot_execute_request reaches the expression. | Depends |
| 361 | ) -&gt; CommandResult: | Statement / continuation | Contributes ) -&gt; CommandResult: to the surrounding expression, declaration or configuration. | Interpreted in robot_execute_request; effects depend on adjacent lines. | Enclosing construct |
| 362 | return services.robots.teleop(robot_id).execute_request(body.requested, body.request_id) | Return | Exits with services.robots.teleop(robot_id).execute_request(body.requested, body.request_id). | Control and any result return to the caller. | Caller |
| 363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 365 | @router.post("/teleop/stop", response_model=CommandResult) | Function or method call | Applies router.post to '/teleop/stop'. | Runs when module / file scope reaches the expression. | router.post |
| 366 | def robot_stop( | Function definition | Binds robot_stop with arguments robot_id: str, body: StopRequest \| None=None, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_stop |
| 367 | robot_id: str, body: StopRequest \| None = None, services: Services = Depends(get_services) | Function or method call | Applies Depends to get_services. | Runs when robot_stop reaches the expression. | Depends |
| 368 | ) -&gt; CommandResult: | Statement / continuation | Contributes ) -&gt; CommandResult: to the surrounding expression, declaration or configuration. | Interpreted in robot_stop; effects depend on adjacent lines. | Enclosing construct |
| 369 | return services.robots.teleop(robot_id).stop(body.request_id if body else None) | Return | Exits with services.robots.teleop(robot_id).stop(body.request_id if body else None). | Control and any result return to the caller. | Caller |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | @router.post("/navigation/goal", response_model=NavigationGoalRecord) | Function or method call | Applies router.post to '/navigation/goal'. | Runs when module / file scope reaches the expression. | router.post |
| 373 | def robot_navigation_goal( | Function definition | Binds robot_navigation_goal with arguments robot_id: str, body: NavigationGoalRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_navigation_goal |
| 374 | robot_id: str, body: NavigationGoalRequest, services: Services = Depends(get_services) | Function or method call | Applies Depends to get_services. | Runs when robot_navigation_goal reaches the expression. | Depends |
| 375 | ) -&gt; NavigationGoalRecord: | Statement / continuation | Contributes ) -&gt; NavigationGoalRecord: to the surrounding expression, declaration or configuration. | Interpreted in robot_navigation_goal; effects depend on adjacent lines. | Enclosing construct |
| 376 | """A goal for this robot's own navigation (Stage 26); guard and physical policy first.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 377 | return services.navigation.goal(robot_id, body) | Return | Exits with services.navigation.goal(robot_id, body). | Control and any result return to the caller. | Caller |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | @router.post("/navigation/cancel", response_model=NavigationGoalRecord) | Function or method call | Applies router.post to '/navigation/cancel'. | Runs when module / file scope reaches the expression. | router.post |
| 381 | def robot_navigation_cancel( | Function definition | Binds robot_navigation_cancel with arguments robot_id: str, body: NavigationCancelRequest \| None=None, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_navigation_cancel |
| 382 | robot_id: str, body: NavigationCancelRequest \| None = None, services: Services = Depends(get_services) | Function or method call | Applies Depends to get_services. | Runs when robot_navigation_cancel reaches the expression. | Depends |
| 383 | ) -&gt; NavigationGoalRecord: | Statement / continuation | Contributes ) -&gt; NavigationGoalRecord: to the surrounding expression, declaration or configuration. | Interpreted in robot_navigation_cancel; effects depend on adjacent lines. | Enclosing construct |
| 384 | """Navigation stop: cancel this robot's navigation goal. Never the teleop STOP (Stage 26).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 385 | return services.navigation.cancel(robot_id, body) | Return | Exits with services.navigation.cancel(robot_id, body). | Control and any result return to the caller. | Caller |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 388 | @router.post("/manipulation/request", response_model=MotionRequestRecord) | Function or method call | Applies router.post to '/manipulation/request'. | Runs when module / file scope reaches the expression. | router.post |
| 389 | def robot_manipulation_request( | Function definition | Binds robot_manipulation_request with arguments robot_id: str, body: ManipulationRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_manipulation_request |
| 390 | robot_id: str, body: ManipulationRequest, services: Services = Depends(get_services) | Function or method call | Applies Depends to get_services. | Runs when robot_manipulation_request reaches the expression. | Depends |
| 391 | ) -&gt; MotionRequestRecord: | Statement / continuation | Contributes ) -&gt; MotionRequestRecord: to the surrounding expression, declaration or configuration. | Interpreted in robot_manipulation_request; effects depend on adjacent lines. | Enclosing construct |
| 392 | """One high-level action of this robot's manipulation catalog (Stage 27), through its motion path's guards.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 393 | return services.manipulation.request(robot_id, body) | Return | Exits with services.manipulation.request(robot_id, body). | Control and any result return to the caller. | Caller |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | @router.post("/ai/tasks", response_model=Task) | Function or method call | Applies router.post to '/ai/tasks'. | Runs when module / file scope reaches the expression. | router.post |
| 397 | def robot_ai_propose(robot_id: str, body: TaskProposalRequest, services: Services = Depends(get_services)) -&gt; Task: | Function definition | Binds robot_ai_propose with arguments robot_id: str, body: TaskProposalRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_ai_propose |
| 398 | """Plan a task for this robot (Stage 28): validated against its own catalogs and policies; nothing runs.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 399 | return services.tasks.propose(robot_id, body) | Return | Exits with services.tasks.propose(robot_id, body). | Control and any result return to the caller. | Caller |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 402 | @router.post("/ai/tasks/{task_id}/run", response_model=Task) | Function or method call | Applies router.post to '/ai/tasks/{task_id}/run'. | Runs when module / file scope reaches the expression. | router.post |
| 403 | def robot_ai_run(robot_id: str, task_id: str, services: Services = Depends(get_services)) -&gt; Task: | Function definition | Binds robot_ai_run with arguments robot_id: str, task_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_ai_run |
| 404 | """Run or continue this robot's task: each command step through the common services and their guards.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 405 | return services.tasks.run(robot_id, task_id) | API call | Invokes services.tasks.run with the resolved arguments. | robot_id, task_id. Runs in robot_ai_run. | services.tasks.run |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | @router.post("/ai/tasks/{task_id}/cancel", response_model=Task) | Function or method call | Applies router.post to '/ai/tasks/{task_id}/cancel'. | Runs when module / file scope reaches the expression. | router.post |
| 409 | def robot_ai_cancel(robot_id: str, task_id: str, services: Services = Depends(get_services)) -&gt; Task: | Function definition | Binds robot_ai_cancel with arguments robot_id: str, task_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_ai_cancel |
| 410 | """Stop orchestrating this robot's task (no further step is dispatched).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 411 | return services.tasks.cancel(robot_id, task_id) | Return | Exits with services.tasks.cancel(robot_id, task_id). | Control and any result return to the caller. | Caller |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 | @router.post("/motions/{action_id}/request", response_model=MotionRequestRecord) | Function or method call | Applies router.post to '/motions/{action_id}/request'. | Runs when module / file scope reaches the expression. | router.post |
| 415 | def robot_motion_request( | Function definition | Binds robot_motion_request with arguments robot_id: str, action_id: str, body: MotionRequestBody \| None=None, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot_motion_request |
| 416 | robot_id: str, | Statement / continuation | Contributes robot_id: str, to the surrounding expression, declaration or configuration. | Interpreted in robot_motion_request; effects depend on adjacent lines. | Enclosing construct |
| 417 | action_id: str, | Statement / continuation | Contributes action_id: str, to the surrounding expression, declaration or configuration. | Interpreted in robot_motion_request; effects depend on adjacent lines. | Enclosing construct |
| 418 | body: MotionRequestBody \| None = None, | Statement / continuation | Contributes body: MotionRequestBody \| None = None, to the surrounding expression, declaration or configuration. | Interpreted in robot_motion_request; effects depend on adjacent lines. | Enclosing construct |
| 419 | services: Services = Depends(get_services), | Function or method call | Applies Depends to get_services. | Runs when robot_motion_request reaches the expression. | Depends |
| 420 | ) -&gt; MotionRequestRecord: | Statement / continuation | Contributes ) -&gt; MotionRequestRecord: to the surrounding expression, declaration or configuration. | Interpreted in robot_motion_request; effects depend on adjacent lines. | Enclosing construct |
| 421 | """Validate (``mode: dry_run``) or execute (``mode: execute``) one catalog action. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | Execution is refused unless the robot's motion path reports a software | Statement / continuation | Contributes Execution is refused unless the robot's motion path reports a software to the surrounding expression, declaration or configuration. | Interpreted in robot_motion_request; effects depend on adjacent lines. | Enclosing construct |
| 424 | execution path (``catalog.execution``); no robot has one today. | Statement / continuation | Contributes execution path (``catalog.execution``); no robot has one today. to the surrounding expression, declaration or configuration. | Interpreted in robot_motion_request; effects depend on adjacent lines. | Enclosing construct |
| 425 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in robot_motion_request; effects depend on adjacent lines. | Enclosing construct |
| 426 | return services.motion_requests.request(robot_id, action_id, body) | Return | Exits with services.motion_requests.request(robot_id, action_id, body). | Control and any result return to the caller. | Caller |

<a id="f-755d6646a3f62f"></a>

#### 10.247 Booster_T2/dashboard/backend/app/api/robots.py

- Package and format — · python · dashboard Python service. 68 lines.
- Role Multi-robot registry endpoints (global: about the registry, not one robot's data)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py](part_038.md#f-c4b402bfd10788), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/identity.py](part_039.md#f-89fd41027f1ac1), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](part_040.md#f-6bb586a2303358), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions list_robots L27, active_robot L35, select_robot L45, robot L63.

**Original source with line numbers**

```python
    1  """Multi-robot registry endpoints (global: about the registry, not one robot's data).
    2  
    3  Robot lookups go through ``services.robots`` (``RobotScope``). Nothing here
    4  creates a robot runtime.
    5  """
    6  
    7  from fastapi import APIRouter, Depends
    8  
    9  from app.api.deps import get_services
   10  from app.models.robots import (
   11      ActiveRobotResponse,
   12      RobotDescriptor,
   13  )
   14  from app.services.container import Services
   15  
   16  
   17  router = APIRouter(
   18      prefix="/robots",
   19      tags=["robots"],
   20  )
   21  
   22  
   23  @router.get(
   24      "",
   25      response_model=list[RobotDescriptor],
   26  )
   27  def list_robots(services: Services = Depends(get_services)) -> list[RobotDescriptor]:
   28      return services.registry.list()
   29  
   30  
   31  @router.get(
   32      "/active",
   33      response_model=ActiveRobotResponse,
   34  )
   35  def active_robot(services: Services = Depends(get_services)) -> ActiveRobotResponse:
   36      return ActiveRobotResponse(
   37          robot=services.registry.active()
   38      )
   39  
   40  
   41  @router.post(
   42      "/active/{robot_id}",
   43      response_model=ActiveRobotResponse,
   44  )
   45  def select_robot(
   46      robot_id: str,
   47      services: Services = Depends(get_services),
   48  ) -> ActiveRobotResponse:
   49      """Change the active robot through the runtime manager (Stage 10 switching policy).
   50  
   51      404 ROBOT_NOT_FOUND, or 409 ROBOT_INTEGRATION_PENDING / 503
   52      ROBOT_UNAVAILABLE for a robot that cannot be selected. The previous
   53      active robot stays on any error. Commands are refused while switching;
   54      no runtime is loaded, started or stopped and nothing is sent to a robot.
   55      """
   56      return ActiveRobotResponse(robot=services.runtime_manager.select(robot_id))
   57  
   58  
   59  @router.get(
   60      "/{robot_id}",
   61      response_model=RobotDescriptor,
   62  )
   63  def robot(
   64      robot_id: str,
   65      services: Services = Depends(get_services),
   66  ) -> RobotDescriptor:
   67      """One registered robot's descriptor (``active`` = the selected robot)."""
   68      return services.robots.descriptor(robot_id, allow_active=True)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Multi-robot registry endpoints (global: about the registry, not one robot's data). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Robot lookups go through ``services.robots`` (``RobotScope``). Nothing here | Statement / continuation | Contributes Robot lookups go through ``services.robots`` (``RobotScope``). Nothing here to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | creates a robot runtime. | Statement / continuation | Contributes creates a robot runtime. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from fastapi import APIRouter, Depends | Python import | from fastapi import APIRouter, Depends | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from app.models.robots import ( | Python import | from app.models.robots import ActiveRobotResponse, RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | ActiveRobotResponse, | Statement / continuation | Contributes ActiveRobotResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | RobotDescriptor, | Statement / continuation | Contributes RobotDescriptor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | router = APIRouter( | Assignment / annotation | Updates router from APIRouter(prefix='/robots', tags=['robots']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 18 | prefix="/robots", | Statement / continuation | Contributes prefix="/robots", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | tags=["robots"], | Statement / continuation | Contributes tags=["robots"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | @router.get( | Function or method call | Applies router.get to ''. | Runs when module / file scope reaches the expression. | router.get |
| 24 | "", | Statement / continuation | Contributes "", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | response_model=list[RobotDescriptor], | Statement / continuation | Contributes response_model=list[RobotDescriptor], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | def list_robots(services: Services = Depends(get_services)) -&gt; list[RobotDescriptor]: | Function definition | Binds list_robots with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | list_robots |
| 28 | return services.registry.list() | Return | Exits with services.registry.list(). | Control and any result return to the caller. | Caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | @router.get( | Function or method call | Applies router.get to '/active'. | Runs when module / file scope reaches the expression. | router.get |
| 32 | "/active", | Statement / continuation | Contributes "/active", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | response_model=ActiveRobotResponse, | Statement / continuation | Contributes response_model=ActiveRobotResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | def active_robot(services: Services = Depends(get_services)) -&gt; ActiveRobotResponse: | Function definition | Binds active_robot with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | active_robot |
| 36 | return ActiveRobotResponse( | Return | Exits with ActiveRobotResponse(robot=services.registry.active()). | Control and any result return to the caller. | Caller |
| 37 | robot=services.registry.active() | Function or method call | Applies services.registry.active to the configured arguments. | Runs when active_robot reaches the expression. | services.registry.active |
| 38 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | @router.post( | Function or method call | Applies router.post to '/active/{robot_id}'. | Runs when module / file scope reaches the expression. | router.post |
| 42 | "/active/{robot_id}", | Statement / continuation | Contributes "/active/{robot_id}", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | response_model=ActiveRobotResponse, | Statement / continuation | Contributes response_model=ActiveRobotResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | def select_robot( | Function definition | Binds select_robot with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | select_robot |
| 46 | robot_id: str, | Statement / continuation | Contributes robot_id: str, to the surrounding expression, declaration or configuration. | Interpreted in select_robot; effects depend on adjacent lines. | Enclosing construct |
| 47 | services: Services = Depends(get_services), | Function or method call | Applies Depends to get_services. | Runs when select_robot reaches the expression. | Depends |
| 48 | ) -&gt; ActiveRobotResponse: | Statement / continuation | Contributes ) -&gt; ActiveRobotResponse: to the surrounding expression, declaration or configuration. | Interpreted in select_robot; effects depend on adjacent lines. | Enclosing construct |
| 49 | """Change the active robot through the runtime manager (Stage 10 switching policy). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | 404 ROBOT_NOT_FOUND, or 409 ROBOT_INTEGRATION_PENDING / 503 | Statement / continuation | Contributes 404 ROBOT_NOT_FOUND, or 409 ROBOT_INTEGRATION_PENDING / 503 to the surrounding expression, declaration or configuration. | Interpreted in select_robot; effects depend on adjacent lines. | Enclosing construct |
| 52 | ROBOT_UNAVAILABLE for a robot that cannot be selected. The previous | Statement / continuation | Contributes ROBOT_UNAVAILABLE for a robot that cannot be selected. The previous to the surrounding expression, declaration or configuration. | Interpreted in select_robot; effects depend on adjacent lines. | Enclosing construct |
| 53 | active robot stays on any error. Commands are refused while switching; | Statement / continuation | Contributes active robot stays on any error. Commands are refused while switching; to the surrounding expression, declaration or configuration. | Interpreted in select_robot; effects depend on adjacent lines. | Enclosing construct |
| 54 | no runtime is loaded, started or stopped and nothing is sent to a robot. | Statement / continuation | Contributes no runtime is loaded, started or stopped and nothing is sent to a robot. to the surrounding expression, declaration or configuration. | Interpreted in select_robot; effects depend on adjacent lines. | Enclosing construct |
| 55 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in select_robot; effects depend on adjacent lines. | Enclosing construct |
| 56 | return ActiveRobotResponse(robot=services.runtime_manager.select(robot_id)) | Return | Exits with ActiveRobotResponse(robot=services.runtime_manager.select(robot_id)). | Control and any result return to the caller. | Caller |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | @router.get( | Function or method call | Applies router.get to '/{robot_id}'. | Runs when module / file scope reaches the expression. | router.get |
| 60 | "/{robot_id}", | Statement / continuation | Contributes "/{robot_id}", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | response_model=RobotDescriptor, | Statement / continuation | Contributes response_model=RobotDescriptor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | def robot( | Function definition | Binds robot with arguments robot_id: str, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | robot |
| 64 | robot_id: str, | Statement / continuation | Contributes robot_id: str, to the surrounding expression, declaration or configuration. | Interpreted in robot; effects depend on adjacent lines. | Enclosing construct |
| 65 | services: Services = Depends(get_services), | Function or method call | Applies Depends to get_services. | Runs when robot reaches the expression. | Depends |
| 66 | ) -&gt; RobotDescriptor: | Statement / continuation | Contributes ) -&gt; RobotDescriptor: to the surrounding expression, declaration or configuration. | Interpreted in robot; effects depend on adjacent lines. | Enclosing construct |
| 67 | """One registered robot's descriptor (``active`` = the selected robot).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 68 | return services.robots.descriptor(robot_id, allow_active=True) | Return | Exits with services.robots.descriptor(robot_id, allow_active=True). | Control and any result return to the caller. | Caller |

<a id="f-fc8fdcbf9d487c"></a>

#### 10.248 Booster_T2/dashboard/backend/app/api/router.py

- Package and format — · python · dashboard Python service. 19 lines.
- Role Aggregates all REST routers under /api. New modules add a router here..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/ai.py](#f-d3f68ac7172edc), [Booster_T2/dashboard/backend/app/api/config.py](#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/api/errors.py](#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/faces.py](#f-66fdd3a4e85c36), [Booster_T2/dashboard/backend/app/api/health.py](#f-52b789ed316865), [Booster_T2/dashboard/backend/app/api/logs.py](#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/motions.py](#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/replay.py](#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/robots.py](#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/simulation.py](#f-06778b3fefcdc5), [Booster_T2/dashboard/backend/app/api/status.py](#f-645f324708635c), [Booster_T2/dashboard/backend/app/api/teleop.py](#f-0d81e68e754ebd), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493).
- Referenced by [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6).

**Original source with line numbers**

```python
    1  """Aggregates all REST routers under /api. New modules add a router here.
    2  
    3  Every /api error response has the common body ``{"detail": ApiErrorBody}``
    4  (Stage 06, ``app.api.errors``); OpenAPI documents it for every route.
    5  """
    6  
    7  from fastapi import APIRouter
    8  
    9  from app.api import ai, config, faces, health, logs, motions, replay, robot_scoped, robots, simulation, status, teleop
   10  from app.api.errors import ERROR_RESPONSES
   11  
   12  api_router = APIRouter(prefix="/api", responses=ERROR_RESPONSES)
   13  for module in (health, status, teleop, motions, logs, config, ai, replay, faces, simulation):
   14      api_router.include_router(module.router)
   15  
   16  # Multi-robot registry, then the canonical robot-scoped routes. The registry's
   17  # static paths (/robots/active) are registered before /robots/{robot_id}.
   18  api_router.include_router(robots.router)
   19  api_router.include_router(robot_scoped.router)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Aggregates all REST routers under /api. New modules add a router here. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Every /api error response has the common body ``{"detail": ApiErrorBody}`` | Statement / continuation | Contributes Every /api error response has the common body ``{"detail": ApiErrorBody}`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | (Stage 06, ``app.api.errors``); OpenAPI documents it for every route. | Statement / continuation | Contributes (Stage 06, ``app.api.errors``); OpenAPI documents it for every route. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from fastapi import APIRouter | Python import | from fastapi import APIRouter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from app.api import ai, config, faces, health, logs, motions, replay, robot_scoped, robots, simulation, status, teleop | Python import | from app.api import ai, config, faces, health, logs, motions, replay, robot_scoped, robots, simulation, status, teleop | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from app.api.errors import ERROR_RESPONSES | Python import | from app.api.errors import ERROR_RESPONSES | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | api_router = APIRouter(prefix="/api", responses=ERROR_RESPONSES) | Assignment / annotation | Updates api_router from APIRouter(prefix='/api', responses=ERROR_RESPONSES). | Evaluated in module / file scope; state changes may affect later calls. | api_router |
| 13 | for module in (health, status, teleop, motions, logs, config, ai, replay, faces, simulation): | Iteration | Binds module for members of (health, status, teleop, motions, logs, config, ai, replay, faces, simulation). | Repeats the enclosed operations in module / file scope. | Loop body |
| 14 | api_router.include_router(module.router) | Function or method call | Applies api_router.include_router to module.router. | Runs when module / file scope reaches the expression. | api_router.include_router |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | # Multi-robot registry, then the canonical robot-scoped routes. The registry's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | # static paths (/robots/active) are registered before /robots/{robot_id}. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | api_router.include_router(robots.router) | Function or method call | Applies api_router.include_router to robots.router. | Runs when module / file scope reaches the expression. | api_router.include_router |
| 19 | api_router.include_router(robot_scoped.router) | Function or method call | Applies api_router.include_router to robot_scoped.router. | Runs when module / file scope reaches the expression. | api_router.include_router |

<a id="f-06778b3fefcdc5"></a>

#### 10.249 Booster_T2/dashboard/backend/app/api/simulation.py

- Package and format — · python · simulation. 143 lines.
- Role Live views from the local Gazebo corridor simulation..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/errors.py](#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86).
- Referenced by [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions fresh L26, available L30, RobotState L37, robot_state L46, status L57, stream L62, task_status L99, TaskInput L108, submit_task L113, MotionInput L128, submit_motion L133, read_frame L67, frames L74.

**Original source with line numbers**

```python
    1  """Live views from the local Gazebo corridor simulation."""
    2  
    3  import asyncio
    4  import json
    5  import os
    6  from pathlib import Path
    7  import socket
    8  import time
    9  from typing import Literal
   10  
   11  from fastapi import APIRouter, Request
   12  from fastapi.responses import StreamingResponse
   13  from pydantic import BaseModel, Field
   14  
   15  from app.api.errors import ApiProblem
   16  from app.models.common import ErrorCode
   17  
   18  
   19  View = Literal["gazebo", "rviz", "physical-rviz"]
   20  VIEWS = ("gazebo", "rviz", "physical-rviz")
   21  FRAME_DIR = Path(__file__).resolve().parents[5] / ".booster-runtime" / "dashboard-simulation"
   22  FRAME_TIMEOUT = 3.0
   23  router = APIRouter(prefix="/simulation", tags=["simulation"])
   24  
   25  
   26  def fresh(stamp):
   27      return 0 <= time.time() - stamp <= FRAME_TIMEOUT
   28  
   29  
   30  def available(view):
   31      try:
   32          return fresh((FRAME_DIR / f"{view}.jpg").stat().st_mtime)
   33      except FileNotFoundError:
   34          return False
   35  
   36  
   37  class RobotState(BaseModel):
   38      activity: str
   39      position: tuple[float, float, float]
   40      heading_deg: float
   41      speed_mps: float
   42      sim_seconds: float
   43      automatic: bool | None = None
   44  
   45  
   46  def robot_state() -> RobotState | None:
   47      try:
   48          with (FRAME_DIR / "robot.json").open() as file:
   49              if fresh(os.fstat(file.fileno()).st_mtime):
   50                  return RobotState.model_validate_json(file.read())
   51      except (FileNotFoundError, ValueError):
   52          pass
   53      return None
   54  
   55  
   56  @router.get("/status")
   57  def status() -> dict[str, bool | RobotState | None]:
   58      return {**{view: available(view) for view in VIEWS}, "robot": robot_state()}
   59  
   60  
   61  @router.get("/{view}/stream.mjpg", response_class=StreamingResponse)
   62  async def stream(view: View, request: Request) -> StreamingResponse:
   63      if not available(view):
   64          raise ApiProblem(ErrorCode.NOT_FOUND, f"No live {view} stream")
   65      path = FRAME_DIR / f"{view}.jpg"
   66  
   67      def read_frame(last_stamp):
   68          with path.open("rb") as file:
   69              stamp = os.fstat(file.fileno()).st_mtime_ns
   70              if not fresh(stamp / 1e9):
   71                  return None
   72              return stamp, file.read() if stamp != last_stamp else None
   73  
   74      async def frames():
   75          last_stamp = None
   76          while not await request.is_disconnected():
   77              try:
   78                  frame = await asyncio.to_thread(read_frame, last_stamp)
   79              except FileNotFoundError:
   80                  frame = None
   81              if frame is None:
   82                  await asyncio.sleep(0.2)
   83                  continue
   84              last_stamp, image = frame
   85              if image:
   86                  yield (
   87                      f"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: {len(image)}\r\n\r\n".encode()
   88                      + image + b"\r\n"
   89                  )
   90              await asyncio.sleep(0.1)
   91  
   92      return StreamingResponse(
   93          frames(), media_type="multipart/x-mixed-replace; boundary=frame",
   94          headers={"Cache-Control": "no-store"},
   95      )
   96  
   97  
   98  @router.get("/task")
   99  def task_status() -> dict[str, str | bool] | None:
  100      path = FRAME_DIR / "tasks.json"
  101      try:
  102          with path.open() as file:
  103              return json.load(file) if fresh(os.fstat(file.fileno()).st_mtime) else None
  104      except FileNotFoundError:
  105          return None
  106  
  107  
  108  class TaskInput(BaseModel):
  109      text: str = Field(min_length=1, max_length=120)
  110  
  111  
  112  @router.post("/task", status_code=202)
  113  def submit_task(task: TaskInput) -> dict[str, bool]:
  114      status = task_status()
  115      if status is None:
  116          raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Start the walking simulation with --click-to-walk --dashboard.")
  117      if not status.get("accepting_tasks", True):
  118          raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Wait for the T2 to complete the survey and return to the start.")
  119      try:
  120          with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender:
  121              sender.settimeout(0.3)
  122              sender.sendto(task.text.encode(), str(FRAME_DIR / "tasks.sock"))
  123      except OSError:
  124          raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The simulation task receiver is unavailable.") from None
  125      return {"accepted": True}
  126  
  127  
  128  class MotionInput(BaseModel):
  129      command: Literal["automatic", "manual", "forward", "backward", "left", "right", "stop"]
  130  
  131  
  132  @router.post("/motion", status_code=202)
  133  def submit_motion(motion: MotionInput) -> dict[str, bool]:
  134      state = robot_state()
  135      if state is None or state.automatic is None:
  136          raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The virtual walking controller is unavailable.")
  137      try:
  138          with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender:
  139              sender.setblocking(False)
  140              sender.sendto(motion.command.encode("ascii"), str(FRAME_DIR / "control.sock"))
  141      except OSError:
  142          raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The virtual walking controller is unavailable.") from None
  143      return {"accepted": True}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Live views from the local Gazebo corridor simulation.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import socket | Python import | import socket | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from typing import Literal | Python import | from typing import Literal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from fastapi import APIRouter, Request | Python import | from fastapi import APIRouter, Request | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from fastapi.responses import StreamingResponse | Python import | from fastapi.responses import StreamingResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.api.errors import ApiProblem | Python import | from app.api.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | View = Literal["gazebo", "rviz", "physical-rviz"] | Assignment / annotation | Updates View from Literal['gazebo', 'rviz', 'physical-rviz']. | Evaluated in module / file scope; state changes may affect later calls. | View |
| 20 | VIEWS = ("gazebo", "rviz", "physical-rviz") | Assignment / annotation | Updates VIEWS from ('gazebo', 'rviz', 'physical-rviz'). | Evaluated in module / file scope; state changes may affect later calls. | VIEWS |
| 21 | FRAME_DIR = Path(__file__).resolve().parents[5] / ".booster-runtime" / "dashboard-simulation" | Assignment / annotation | Updates FRAME_DIR from Path(__file__).resolve().parents[5] / '.booster-runtime' / 'dashboard-simulation'. | Evaluated in module / file scope; state changes may affect later calls. | FRAME_DIR |
| 22 | FRAME_TIMEOUT = 3.0 | Assignment / annotation | Updates FRAME_TIMEOUT from 3.0. | Evaluated in module / file scope; state changes may affect later calls. | FRAME_TIMEOUT |
| 23 | router = APIRouter(prefix="/simulation", tags=["simulation"]) | Assignment / annotation | Updates router from APIRouter(prefix='/simulation', tags=['simulation']). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def fresh(stamp): | Function definition | Binds fresh with arguments stamp . | Defines the callable during module or class initialization; body runs on invocation. | fresh |
| 27 | return 0 &lt;= time.time() - stamp &lt;= FRAME_TIMEOUT | Return | Exits with 0 &lt;= time.time() - stamp &lt;= FRAME_TIMEOUT. | Control and any result return to the caller. | Caller |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def available(view): | Function definition | Binds available with arguments view . | Defines the callable during module or class initialization; body runs on invocation. | available |
| 31 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in available; effects depend on adjacent lines. | Enclosing construct |
| 32 | return fresh((FRAME_DIR / f"{view}.jpg").stat().st_mtime) | Return | Exits with fresh((FRAME_DIR / f'{view}.jpg').stat().st_mtime). | Control and any result return to the caller. | Caller |
| 33 | except FileNotFoundError: | Statement / continuation | Contributes except FileNotFoundError: to the surrounding expression, declaration or configuration. | Interpreted in available; effects depend on adjacent lines. | Enclosing construct |
| 34 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | class RobotState(BaseModel): | Class definition | Binds RobotState with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotState |
| 38 | activity: str | Assignment / annotation | Updates activity from (annotation only). | Evaluated in RobotState; state changes may affect later calls. | activity |
| 39 | position: tuple[float, float, float] | Assignment / annotation | Updates position from (annotation only). | Evaluated in RobotState; state changes may affect later calls. | position |
| 40 | heading_deg: float | Assignment / annotation | Updates heading_deg from (annotation only). | Evaluated in RobotState; state changes may affect later calls. | heading_deg |
| 41 | speed_mps: float | Assignment / annotation | Updates speed_mps from (annotation only). | Evaluated in RobotState; state changes may affect later calls. | speed_mps |
| 42 | sim_seconds: float | Assignment / annotation | Updates sim_seconds from (annotation only). | Evaluated in RobotState; state changes may affect later calls. | sim_seconds |
| 43 | automatic: bool \| None = None | Assignment / annotation | Updates automatic from None. | Evaluated in RobotState; state changes may affect later calls. | automatic |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def robot_state() -&gt; RobotState \| None: | Function definition | Binds robot_state with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | robot_state |
| 47 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in robot_state; effects depend on adjacent lines. | Enclosing construct |
| 48 | with (FRAME_DIR / "robot.json").open() as file: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 49 | if fresh(os.fstat(file.fileno()).st_mtime): | Conditional | Checks fresh(os.fstat(file.fileno()).st_mtime). | Only the matching branch executes in robot_state. | Branch body |
| 50 | return RobotState.model_validate_json(file.read()) | Return | Exits with RobotState.model_validate_json(file.read()). | Control and any result return to the caller. | Caller |
| 51 | except (FileNotFoundError, ValueError): | Statement / continuation | Contributes except (FileNotFoundError, ValueError): to the surrounding expression, declaration or configuration. | Interpreted in robot_state; effects depend on adjacent lines. | Enclosing construct |
| 52 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | @router.get("/status") | Function or method call | Applies router.get to '/status'. | Runs when module / file scope reaches the expression. | router.get |
| 57 | def status() -&gt; dict[str, bool \| RobotState \| None]: | Function definition | Binds status with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | status |
| 58 | return {**{view: available(view) for view in VIEWS}, "robot": robot_state()} | Return | Exits with {**{view: available(view) for view in VIEWS}, 'robot': robot_state()}. | Control and any result return to the caller. | Caller |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | @router.get("/{view}/stream.mjpg", response_class=StreamingResponse) | Function or method call | Applies router.get to '/{view}/stream.mjpg'. | Runs when module / file scope reaches the expression. | router.get |
| 62 | async def stream(view: View, request: Request) -&gt; StreamingResponse: | Asynchronous function | Binds stream with arguments view: View, request: Request . | Body runs when called; await points may yield to the event loop. | stream |
| 63 | if not available(view): | Conditional | Checks not available(view). | Only the matching branch executes in stream. | Branch body |
| 64 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No live {view} stream") | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f'No live {view} stream'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 65 | path = FRAME_DIR / f"{view}.jpg" | Assignment / annotation | Updates path from FRAME_DIR / f'{view}.jpg'. | Evaluated in stream; state changes may affect later calls. | path |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def read_frame(last_stamp): | Function definition | Binds read_frame with arguments last_stamp . | Defines the callable during module or class initialization; body runs on invocation. | read_frame |
| 68 | with path.open("rb") as file: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 69 | stamp = os.fstat(file.fileno()).st_mtime_ns | Assignment / annotation | Updates stamp from os.fstat(file.fileno()).st_mtime_ns. | Evaluated in stream.read_frame; state changes may affect later calls. | stamp |
| 70 | if not fresh(stamp / 1e9): | Conditional | Checks not fresh(stamp / 1000000000.0). | Only the matching branch executes in stream.read_frame. | Branch body |
| 71 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 72 | return stamp, file.read() if stamp != last_stamp else None | Return | Exits with (stamp, file.read() if stamp != last_stamp else None). | Control and any result return to the caller. | Caller |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | async def frames(): | Asynchronous function | Binds frames with arguments (none) . | Body runs when called; await points may yield to the event loop. | frames |
| 75 | last_stamp = None | Assignment / annotation | Updates last_stamp from None. | Evaluated in stream.frames; state changes may affect later calls. | last_stamp |
| 76 | while not await request.is_disconnected(): | Conditional loop | Repeats while not await request.is_disconnected() is true. | Runs until the guard changes or control exits. | Loop body |
| 77 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in stream.frames; effects depend on adjacent lines. | Enclosing construct |
| 78 | frame = await asyncio.to_thread(read_frame, last_stamp) | Assignment / annotation | Updates frame from await asyncio.to_thread(read_frame, last_stamp). | Evaluated in stream.frames; state changes may affect later calls. | frame |
| 79 | except FileNotFoundError: | Statement / continuation | Contributes except FileNotFoundError: to the surrounding expression, declaration or configuration. | Interpreted in stream.frames; effects depend on adjacent lines. | Enclosing construct |
| 80 | frame = None | Assignment / annotation | Updates frame from None. | Evaluated in stream.frames; state changes may affect later calls. | frame |
| 81 | if frame is None: | Conditional | Checks frame is None. | Only the matching branch executes in stream.frames. | Branch body |
| 82 | await asyncio.sleep(0.2) | Function or method call | Applies asyncio.sleep to 0.2. | Runs when stream.frames reaches the expression. | asyncio.sleep |
| 83 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in stream.frames; effects depend on adjacent lines. | Enclosing construct |
| 84 | last_stamp, image = frame | Assignment / annotation | Updates (last_stamp, image) from frame. | Evaluated in stream.frames; state changes may affect later calls. | (last_stamp, image) |
| 85 | if image: | Conditional | Checks image. | Only the matching branch executes in stream.frames. | Branch body |
| 86 | yield ( | Statement / continuation | Contributes yield ( to the surrounding expression, declaration or configuration. | Interpreted in stream.frames; effects depend on adjacent lines. | Enclosing construct |
| 87 | f"--frame\\r\\nContent-Type: image/jpeg\\r\\nContent-Length: {len(image)}\\r\\n\\r\\n".encode() | Function or method call | Applies f'--frame\\r\\nContent-Type: image/jpeg\\r\\nContent-Length: {len(image)}\\r\\n\\r\\n'.encode to the configured arguments. | Runs when stream.frames reaches the expression. | f'--frame\\r\\nContent-Type: image/jpeg\\r\\nContent-Length: {len(image)}\\r\\n\\r\\n'.encode |
| 88 | + image + b"\\r\\n" | Statement / continuation | Contributes + image + b"\\r\\n" to the surrounding expression, declaration or configuration. | Interpreted in stream.frames; effects depend on adjacent lines. | Enclosing construct |
| 89 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | await asyncio.sleep(0.1) | Function or method call | Applies asyncio.sleep to 0.1. | Runs when stream.frames reaches the expression. | asyncio.sleep |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | return StreamingResponse( | Return | Exits with StreamingResponse(frames(), media_type='multipart/x-mixed-replace; boundary=frame', headers={'Cache-Control': 'no-store'}). | Control and any result return to the caller. | Caller |
| 93 | frames(), media_type="multipart/x-mixed-replace; boundary=frame", | Function or method call | Applies frames to the configured arguments. | Runs when stream reaches the expression. | frames |
| 94 | headers={"Cache-Control": "no-store"}, | Statement / continuation | Contributes headers={"Cache-Control": "no-store"}, to the surrounding expression, declaration or configuration. | Interpreted in stream; effects depend on adjacent lines. | Enclosing construct |
| 95 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | @router.get("/task") | Function or method call | Applies router.get to '/task'. | Runs when module / file scope reaches the expression. | router.get |
| 99 | def task_status() -&gt; dict[str, str \| bool] \| None: | Function definition | Binds task_status with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | task_status |
| 100 | path = FRAME_DIR / "tasks.json" | Assignment / annotation | Updates path from FRAME_DIR / 'tasks.json'. | Evaluated in task_status; state changes may affect later calls. | path |
| 101 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in task_status; effects depend on adjacent lines. | Enclosing construct |
| 102 | with path.open() as file: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 103 | return json.load(file) if fresh(os.fstat(file.fileno()).st_mtime) else None | Return | Exits with json.load(file) if fresh(os.fstat(file.fileno()).st_mtime) else None. | Control and any result return to the caller. | Caller |
| 104 | except FileNotFoundError: | Statement / continuation | Contributes except FileNotFoundError: to the surrounding expression, declaration or configuration. | Interpreted in task_status; effects depend on adjacent lines. | Enclosing construct |
| 105 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | class TaskInput(BaseModel): | Class definition | Binds TaskInput with bases BaseModel. | Class body is evaluated when the definition is reached. | TaskInput |
| 109 | text: str = Field(min_length=1, max_length=120) | Assignment / annotation | Updates text from Field(min_length=1, max_length=120). | Evaluated in TaskInput; state changes may affect later calls. | text |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | @router.post("/task", status_code=202) | Function or method call | Applies router.post to '/task'. | Runs when module / file scope reaches the expression. | router.post |
| 113 | def submit_task(task: TaskInput) -&gt; dict[str, bool]: | Function definition | Binds submit_task with arguments task: TaskInput . | Defines the callable during module or class initialization; body runs on invocation. | submit_task |
| 114 | status = task_status() | Assignment / annotation | Updates status from task_status(). | Evaluated in submit_task; state changes may affect later calls. | status |
| 115 | if status is None: | Conditional | Checks status is None. | Only the matching branch executes in submit_task. | Branch body |
| 116 | raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Start the walking simulation with --click-to-walk --dashboard.") | Exception | Raises ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, 'Start the walking simulation with --click-to-walk --dashboard.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 117 | if not status.get("accepting_tasks", True): | Conditional | Checks not status.get('accepting_tasks', True). | Only the matching branch executes in submit_task. | Branch body |
| 118 | raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Wait for the T2 to complete the survey and return to the start.") | Exception | Raises ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, 'Wait for the T2 to complete the survey and return to the start.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 119 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in submit_task; effects depend on adjacent lines. | Enclosing construct |
| 120 | with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 121 | sender.settimeout(0.3) | Function or method call | Applies sender.settimeout to 0.3. | Runs when submit_task reaches the expression. | sender.settimeout |
| 122 | sender.sendto(task.text.encode(), str(FRAME_DIR / "tasks.sock")) | Function or method call | Applies sender.sendto to task.text.encode(), str(FRAME_DIR / 'tasks.sock'). | Runs when submit_task reaches the expression. | sender.sendto |
| 123 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in submit_task; effects depend on adjacent lines. | Enclosing construct |
| 124 | raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The simulation task receiver is unavailable.") from None | Exception | Raises ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, 'The simulation task receiver is unavailable.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 125 | return {"accepted": True} | Return | Exits with {'accepted': True}. | Control and any result return to the caller. | Caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | class MotionInput(BaseModel): | Class definition | Binds MotionInput with bases BaseModel. | Class body is evaluated when the definition is reached. | MotionInput |
| 129 | command: Literal["automatic", "manual", "forward", "backward", "left", "right", "stop"] | Assignment / annotation | Updates command from (annotation only). | Evaluated in MotionInput; state changes may affect later calls. | command |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | @router.post("/motion", status_code=202) | Function or method call | Applies router.post to '/motion'. | Runs when module / file scope reaches the expression. | router.post |
| 133 | def submit_motion(motion: MotionInput) -&gt; dict[str, bool]: | Function definition | Binds submit_motion with arguments motion: MotionInput . | Defines the callable during module or class initialization; body runs on invocation. | submit_motion |
| 134 | state = robot_state() | Assignment / annotation | Updates state from robot_state(). | Evaluated in submit_motion; state changes may affect later calls. | state |
| 135 | if state is None or state.automatic is None: | Conditional | Checks state is None or state.automatic is None. | Only the matching branch executes in submit_motion. | Branch body |
| 136 | raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The virtual walking controller is unavailable.") | Exception | Raises ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, 'The virtual walking controller is unavailable.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 137 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in submit_motion; effects depend on adjacent lines. | Enclosing construct |
| 138 | with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 139 | sender.setblocking(False) | Function or method call | Applies sender.setblocking to False. | Runs when submit_motion reaches the expression. | sender.setblocking |
| 140 | sender.sendto(motion.command.encode("ascii"), str(FRAME_DIR / "control.sock")) | Function or method call | Applies sender.sendto to motion.command.encode('ascii'), str(FRAME_DIR / 'control.sock'). | Runs when submit_motion reaches the expression. | sender.sendto |
| 141 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in submit_motion; effects depend on adjacent lines. | Enclosing construct |
| 142 | raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The virtual walking controller is unavailable.") from None | Exception | Raises ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, 'The virtual walking controller is unavailable.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 143 | return {"accepted": True} | Return | Exits with {'accepted': True}. | Control and any result return to the caller. | Caller |

<a id="f-645f324708635c"></a>

#### 10.250 Booster_T2/dashboard/backend/app/api/status.py

- Package and format — · python · dashboard Python service. 27 lines.
- Role Status endpoints (legacy aliases, Stage 06)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/config.py](#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/api/logs.py](#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/app/api/teleop.py](#f-0d81e68e754ebd), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/evidence.py](part_038.md#f-e2d5c755ffb7b5), [Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py](part_038.md#f-c4b402bfd10788), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/booster_t2/translator.py](part_039.md#f-d55417454dfab9), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/audit.py](part_040.md#f-f4d68c3a0cacf8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](part_040.md#f-1899c265c24887), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](part_040.md#f-6bb586a2303358), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/app/services/faces_service.py](part_041.md#f-b0fda48646630d), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/app/services/telemetry_hub.py](part_043.md#f-6c8306be2be8bc), [Booster_T2/dashboard/backend/app/websocket/telemetry.py](part_043.md#f-fadf506236a631), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_api.py](part_045.md#f-c341c5e24800af), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](part_045.md#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_robot_identity.py](part_048.md#f-ec6fc19ba8f277), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_status_derivation.py](part_049.md#f-0601d0ba98edf7), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21), [Booster_T2/dashboard/backend/tests/test_translator.py](part_049.md#f-668bb12cd965f8).
- Definitions status L20, capabilities L25.

**Original source with line numbers**

```python
    1  """Status endpoints (legacy aliases, Stage 06).
    2  
    3  They serve the robot whose runtime the backend attached (Booster T2,
    4  ``services.feed_robot_id``) without naming it, through its adapter.
    5  Canonical: ``GET /api/robots/{robot_id}/telemetry`` and ``.../capabilities``.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from fastapi import APIRouter, Depends
   11  
   12  from app.api.deps import get_services
   13  from app.models.status import DashboardSnapshot, RobotCapabilityStatus
   14  from app.services.container import Services
   15  
   16  router = APIRouter(tags=["status (legacy)"], deprecated=True)
   17  
   18  
   19  @router.get("/status", response_model=DashboardSnapshot)
   20  def status(services: Services = Depends(get_services)) -> DashboardSnapshot:
   21      return services.robots.telemetry(services.feed_robot_id).snapshot()
   22  
   23  
   24  @router.get("/capabilities", response_model=list[RobotCapabilityStatus])
   25  def capabilities(services: Services = Depends(get_services)) -> list[RobotCapabilityStatus]:
   26      snap = services.robots.telemetry(services.feed_robot_id).snapshot()
   27      return [RobotCapabilityStatus(robot_id=snap.robot_id, **c.model_dump()) for c in snap.capabilities]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Status endpoints (legacy aliases, Stage 06). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | They serve the robot whose runtime the backend attached (Booster T2, | Statement / continuation | Contributes They serve the robot whose runtime the backend attached (Booster T2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``services.feed_robot_id``) without naming it, through its adapter. | Statement / continuation | Contributes ``services.feed_robot_id``) without naming it, through its adapter. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Canonical: ``GET /api/robots/{robot_id}/telemetry`` and ``.../capabilities``. | Statement / continuation | Contributes Canonical: ``GET /api/robots/{robot_id}/telemetry`` and ``.../capabilities``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from fastapi import APIRouter, Depends | Python import | from fastapi import APIRouter, Depends | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.models.status import DashboardSnapshot, RobotCapabilityStatus | Python import | from app.models.status import DashboardSnapshot, RobotCapabilityStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | router = APIRouter(tags=["status (legacy)"], deprecated=True) | Assignment / annotation | Updates router from APIRouter(tags=['status (legacy)'], deprecated=True). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | @router.get("/status", response_model=DashboardSnapshot) | Function or method call | Applies router.get to '/status'. | Runs when module / file scope reaches the expression. | router.get |
| 20 | def status(services: Services = Depends(get_services)) -&gt; DashboardSnapshot: | Function definition | Binds status with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | status |
| 21 | return services.robots.telemetry(services.feed_robot_id).snapshot() | Return | Exits with services.robots.telemetry(services.feed_robot_id).snapshot(). | Control and any result return to the caller. | Caller |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | @router.get("/capabilities", response_model=list[RobotCapabilityStatus]) | Function or method call | Applies router.get to '/capabilities'. | Runs when module / file scope reaches the expression. | router.get |
| 25 | def capabilities(services: Services = Depends(get_services)) -&gt; list[RobotCapabilityStatus]: | Function definition | Binds capabilities with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | capabilities |
| 26 | snap = services.robots.telemetry(services.feed_robot_id).snapshot() | Assignment / annotation | Updates snap from services.robots.telemetry(services.feed_robot_id).snapshot(). | Evaluated in capabilities; state changes may affect later calls. | snap |
| 27 | return [RobotCapabilityStatus(robot_id=snap.robot_id, **c.model_dump()) for c in snap.capabilities] | Return | Exits with [RobotCapabilityStatus(robot_id=snap.robot_id, **c.model_dump()) for c in snap.capabilities]. | Control and any result return to the caller. | Caller |

<a id="f-0d81e68e754ebd"></a>

#### 10.251 Booster_T2/dashboard/backend/app/api/teleop.py

- Package and format — · python · dashboard Python service. 53 lines.
- Role Teleop endpoints (deprecated legacy aliases, Stage 06; delegating since Stage 14)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/deps.py](#f-e81d3780576c3a), [Booster_T2/dashboard/backend/app/api/robot_scoped.py](#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/status.py](#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe).
- Referenced by [Booster_T2/dashboard/backend/app/api/router.py](#f-fc8fdcbf9d487c), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21).
- Definitions teleop_status L32, deadman L37, execute_request L42, cmd_vel L47, stop L52.

**Original source with line numbers**

```python
    1  """Teleop endpoints (deprecated legacy aliases, Stage 06; delegating since Stage 14).
    2  
    3  These serve the robot whose runtime the backend attached (Booster T2,
    4  ``services.feed_robot_id``) without naming it. The dashboard frontend no
    5  longer uses them (Stage 14, gap G43): they remain for external callers only.
    6  
    7  Each alias names that robot and calls the canonical robot-scoped handler
    8  (``/api/robots/{robot_id}/teleop/...``, ``app.api.robot_scoped``), so there is
    9  one implementation per teleop command: the same lookup, capability check,
   10  command target guard, Stage 10 lifecycle guard and robot teleop path. The
   11  handlers are looked up on the module at call time (``robot_scoped.<name>``).
   12  
   13  A ``200`` response means the request was *forwarded* to the teleop core.
   14  Whether the core accepted it is reported in ``GET /api/teleop/status``.
   15  Refusals are common error responses (``app.api.errors``).
   16  """
   17  
   18  from __future__ import annotations
   19  
   20  from fastapi import APIRouter, Depends
   21  
   22  from app.api import robot_scoped
   23  from app.api.deps import get_services
   24  from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest
   25  from app.models.status import TeleopStatusResponse
   26  from app.services.container import Services
   27  
   28  router = APIRouter(prefix="/teleop", tags=["teleop (legacy)"], deprecated=True)
   29  
   30  
   31  @router.get("/status", response_model=TeleopStatusResponse)
   32  def teleop_status(services: Services = Depends(get_services)) -> TeleopStatusResponse:
   33      return robot_scoped.robot_teleop_status(services.feed_robot_id, services)
   34  
   35  
   36  @router.post("/deadman", response_model=CommandResult)
   37  def deadman(body: DeadmanRequest, services: Services = Depends(get_services)) -> CommandResult:
   38      return robot_scoped.robot_deadman(services.feed_robot_id, body, services)
   39  
   40  
   41  @router.post("/execute-request", response_model=CommandResult)
   42  def execute_request(body: ExecuteRequest, services: Services = Depends(get_services)) -> CommandResult:
   43      return robot_scoped.robot_execute_request(services.feed_robot_id, body, services)
   44  
   45  
   46  @router.post("/cmd-vel", response_model=CommandResult)
   47  def cmd_vel(body: CmdVelRequest, services: Services = Depends(get_services)) -> CommandResult:
   48      return robot_scoped.robot_cmd_vel(services.feed_robot_id, body, services)
   49  
   50  
   51  @router.post("/stop", response_model=CommandResult)
   52  def stop(body: StopRequest | None = None, services: Services = Depends(get_services)) -> CommandResult:
   53      return robot_scoped.robot_stop(services.feed_robot_id, body, services)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Teleop endpoints (deprecated legacy aliases, Stage 06; delegating since Stage 14). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | These serve the robot whose runtime the backend attached (Booster T2, | Statement / continuation | Contributes These serve the robot whose runtime the backend attached (Booster T2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``services.feed_robot_id``) without naming it. The dashboard frontend no | Statement / continuation | Contributes ``services.feed_robot_id``) without naming it. The dashboard frontend no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | longer uses them (Stage 14, gap G43): they remain for external callers only. | Statement / continuation | Contributes longer uses them (Stage 14, gap G43): they remain for external callers only. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Each alias names that robot and calls the canonical robot-scoped handler | Statement / continuation | Contributes Each alias names that robot and calls the canonical robot-scoped handler to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | (``/api/robots/{robot_id}/teleop/...``, ``app.api.robot_scoped``), so there is | Statement / continuation | Contributes (``/api/robots/{robot_id}/teleop/...``, ``app.api.robot_scoped``), so there is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | one implementation per teleop command: the same lookup, capability check, | Statement / continuation | Contributes one implementation per teleop command: the same lookup, capability check, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | command target guard, Stage 10 lifecycle guard and robot teleop path. The | Statement / continuation | Contributes command target guard, Stage 10 lifecycle guard and robot teleop path. The to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | handlers are looked up on the module at call time (``robot_scoped.&lt;name&gt;``). | Statement / continuation | Contributes handlers are looked up on the module at call time (``robot_scoped.&lt;name&gt;``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | A ``200`` response means the request was *forwarded* to the teleop core. | Statement / continuation | Contributes A ``200`` response means the request was *forwarded* to the teleop core. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | Whether the core accepted it is reported in ``GET /api/teleop/status``. | Statement / continuation | Contributes Whether the core accepted it is reported in ``GET /api/teleop/status``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | Refusals are common error responses (``app.api.errors``). | Statement / continuation | Contributes Refusals are common error responses (``app.api.errors``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from fastapi import APIRouter, Depends | Python import | from fastapi import APIRouter, Depends | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from app.api import robot_scoped | Python import | from app.api import robot_scoped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.api.deps import get_services | Python import | from app.api.deps import get_services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest | Python import | from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.models.status import TeleopStatusResponse | Python import | from app.models.status import TeleopStatusResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.services.container import Services | Python import | from app.services.container import Services | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | router = APIRouter(prefix="/teleop", tags=["teleop (legacy)"], deprecated=True) | Assignment / annotation | Updates router from APIRouter(prefix='/teleop', tags=['teleop (legacy)'], deprecated=True). | Evaluated in module / file scope; state changes may affect later calls. | router |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | @router.get("/status", response_model=TeleopStatusResponse) | Function or method call | Applies router.get to '/status'. | Runs when module / file scope reaches the expression. | router.get |
| 32 | def teleop_status(services: Services = Depends(get_services)) -&gt; TeleopStatusResponse: | Function definition | Binds teleop_status with arguments services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | teleop_status |
| 33 | return robot_scoped.robot_teleop_status(services.feed_robot_id, services) | Return | Exits with robot_scoped.robot_teleop_status(services.feed_robot_id, services). | Control and any result return to the caller. | Caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | @router.post("/deadman", response_model=CommandResult) | Function or method call | Applies router.post to '/deadman'. | Runs when module / file scope reaches the expression. | router.post |
| 37 | def deadman(body: DeadmanRequest, services: Services = Depends(get_services)) -&gt; CommandResult: | Function definition | Binds deadman with arguments body: DeadmanRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | deadman |
| 38 | return robot_scoped.robot_deadman(services.feed_robot_id, body, services) | Return | Exits with robot_scoped.robot_deadman(services.feed_robot_id, body, services). | Control and any result return to the caller. | Caller |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | @router.post("/execute-request", response_model=CommandResult) | Function or method call | Applies router.post to '/execute-request'. | Runs when module / file scope reaches the expression. | router.post |
| 42 | def execute_request(body: ExecuteRequest, services: Services = Depends(get_services)) -&gt; CommandResult: | Function definition | Binds execute_request with arguments body: ExecuteRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | execute_request |
| 43 | return robot_scoped.robot_execute_request(services.feed_robot_id, body, services) | Return | Exits with robot_scoped.robot_execute_request(services.feed_robot_id, body, services). | Control and any result return to the caller. | Caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | @router.post("/cmd-vel", response_model=CommandResult) | Function or method call | Applies router.post to '/cmd-vel'. | Runs when module / file scope reaches the expression. | router.post |
| 47 | def cmd_vel(body: CmdVelRequest, services: Services = Depends(get_services)) -&gt; CommandResult: | Function definition | Binds cmd_vel with arguments body: CmdVelRequest, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | cmd_vel |
| 48 | return robot_scoped.robot_cmd_vel(services.feed_robot_id, body, services) | Return | Exits with robot_scoped.robot_cmd_vel(services.feed_robot_id, body, services). | Control and any result return to the caller. | Caller |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | @router.post("/stop", response_model=CommandResult) | Function or method call | Applies router.post to '/stop'. | Runs when module / file scope reaches the expression. | router.post |
| 52 | def stop(body: StopRequest \| None = None, services: Services = Depends(get_services)) -&gt; CommandResult: | Function definition | Binds stop with arguments body: StopRequest \| None=None, services: Services=Depends(get_services) . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 53 | return robot_scoped.robot_stop(services.feed_robot_id, body, services) | Return | Exits with robot_scoped.robot_stop(services.feed_robot_id, body, services). | Control and any result return to the caller. | Caller |

<a id="f-fa01e10295ae42"></a>

#### 10.252 Booster_T2/dashboard/backend/app/config/__init__.py

- Package and format — · python · dashboard Python service. 3 lines.
- Role init — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](#f-6684f8f072a5e0).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  from app.config.settings import Settings, get_settings, load_settings
    2  
    3  __all__ = ["Settings", "get_settings", "load_settings"]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from app.config.settings import Settings, get_settings, load_settings | Python import | from app.config.settings import Settings, get_settings, load_settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | __all__ = ["Settings", "get_settings", "load_settings"] | Assignment / annotation | Updates __all__ from ['Settings', 'get_settings', 'load_settings']. | Evaluated in module / file scope; state changes may affect later calls. | __all__ |

<a id="f-64e6a33bdae023"></a>

#### 10.253 Booster_T2/dashboard/backend/app/config/persistence.py

- Package and format — · python · dashboard Python service. 242 lines.
- Role Durable configuration (Stage 32): a versioned, human-readable JSON file written atomically..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/config.py](#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/api/errors.py](#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/config.py](part_036.md#f-6c99e62fb7c914), [Booster_T2/dashboard/backend/app/robots/booster_t2/config.py](part_038.md#f-84ec4e0967b45c), [Booster_T2/dashboard/backend/app/robots/unitree_r1/config.py](part_040.md#f-981096676fe3e9), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c).
- Referenced by [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3).
- Definitions ConfigDocumentError L45, ParsedDocument L50, _no_constants L60, parse_document L64, document L111, atomic_write L120, LoadResult L142, FileConfigStore L150, __init__ L153, path L175, revision L179, values L182, info L185, load L189, accept L212, save L219, backup L238.

**Original source with line numbers**

```python
    1  """Durable configuration (Stage 32): a versioned, human-readable JSON file written atomically.
    2  
    3  File ``<data_dir>/config/dashboard_config.json`` (the dashboard's own data
    4  directory; never inside a robot project), previous version kept as
    5  ``dashboard_config.prev.json``::
    6  
    7      {"schema_version": 1, "revision": 7, "saved_at": "2026-10-03T21:00:00Z",
    8       "values": {"dashboard": {"telemetry_hz": 10.0}, "booster_t2": {"stale.robot_state_ms": 1500}}}
    9  
   10  Only configurable values are stored (never runtime facts, hardware acceptance,
   11  physical permission, armed / initialized state or secrets: the config service
   12  passes persistable values only). Schema 0 (a flat ``{"values": {"<domain>.<key>":
   13  value}}``, no revision) is migrated on load; any newer schema is refused and the
   14  file is not overwritten. A write is serialize → temp file in the same directory
   15  → flush + fsync → previous file copied to the backup → atomic rename → directory
   16  fsync; a failure leaves the previous file intact.
   17  """
   18  
   19  from __future__ import annotations
   20  
   21  import json
   22  import os
   23  import re
   24  import tempfile
   25  import threading
   26  from dataclasses import dataclass, field
   27  from datetime import datetime, timezone
   28  from pathlib import Path
   29  from typing import Any, Callable, Optional
   30  
   31  from app.models.common import ErrorCode
   32  from app.models.config import ConfigIssue, PersistenceInfo
   33  from app.services.errors import ApiProblem
   34  
   35  CONFIG_FILE = "dashboard_config.json"
   36  BACKUP_FILE = "dashboard_config.prev.json"
   37  FILE_SCHEMA_VERSION = 1
   38  SUPPORTED_FILE_VERSIONS = (0, 1)
   39  MAX_FILE_BYTES = 256 * 1024
   40  STORABLE_DOMAINS = ("dashboard", "common", "booster_t2", "unitree_r1")
   41  KEY = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z0-9_]+)*$")
   42  DOC_KEYS = {"schema_version", "revision", "saved_at", "exported_at", "values", "note"}
   43  
   44  
   45  class ConfigDocumentError(ValueError):
   46      """The document is not a configuration document this backend reads."""
   47  
   48  
   49  @dataclass
   50  class ParsedDocument:
   51      schema_version: int
   52      revision: int
   53      # Flat "<domain>.<key>" -> value (structure checked; field validation is the config service's).
   54      values: dict[str, Any] = field(default_factory=dict)
   55      # (key, reason, detail) of entries refused for their structure (protected / unknown domains, bad keys).
   56      rejected: list[tuple[str, str, str]] = field(default_factory=list)
   57      migrated_from: Optional[int] = None
   58  
   59  
   60  def _no_constants(name: str) -> Any:
   61      raise ConfigDocumentError(f"{name} is not valid JSON data")
   62  
   63  
   64  def parse_document(text: str, *, max_bytes: int = MAX_FILE_BYTES) -> ParsedDocument:
   65      """A configuration document as data (strict JSON, size-limited); nothing in it is executed."""
   66      if len(text.encode("utf-8")) > max_bytes:
   67          raise ConfigDocumentError(f"larger than {max_bytes} bytes")
   68      try:
   69          doc = json.loads(text, parse_constant=_no_constants)
   70      except ValueError as exc:
   71          raise ConfigDocumentError(f"not valid JSON: {str(exc)[:120]}") from exc
   72      if not isinstance(doc, dict):
   73          raise ConfigDocumentError("the document must be a JSON object")
   74      version = doc.get("schema_version", 0)
   75      if isinstance(version, bool) or not isinstance(version, int):
   76          raise ConfigDocumentError("schema_version must be an integer")
   77      if version not in SUPPORTED_FILE_VERSIONS:
   78          raise ConfigDocumentError(f"schema_version {version} is not supported (supported: {list(SUPPORTED_FILE_VERSIONS)})")
   79      extra = set(doc) - DOC_KEYS
   80      if extra:
   81          raise ConfigDocumentError(f"unknown top-level fields {sorted(extra)[:5]}")
   82      revision = doc.get("revision", 0)
   83      if isinstance(revision, bool) or not isinstance(revision, int) or revision < 0:
   84          raise ConfigDocumentError("revision must be a non-negative integer")
   85      raw = doc.get("values", {})
   86      if not isinstance(raw, dict):
   87          raise ConfigDocumentError("values must be an object")
   88      parsed = ParsedDocument(schema_version=FILE_SCHEMA_VERSION, revision=revision, migrated_from=version if version != FILE_SCHEMA_VERSION else None)
   89      if version == 0:  # flat "<domain>.<key>": value
   90          items = [(str(k), v) for k, v in raw.items()]
   91      else:
   92          items = []
   93          for domain, group in raw.items():
   94              if not isinstance(group, dict):
   95                  parsed.rejected.append((str(domain)[:64], "invalid", "a domain must map keys to values"))
   96                  continue
   97              items += [(f"{domain}.{k}", v) for k, v in group.items()]
   98      for key, value in items:
   99          domain = key.split(".", 1)[0]
  100          if domain == "protected":
  101              parsed.rejected.append((key[:96], "protected", "Runtime and safety facts cannot be configured"))
  102          elif domain not in STORABLE_DOMAINS or not KEY.match(key) or "." not in key:
  103              parsed.rejected.append((key[:96], "unknown", "Not a configuration key"))
  104          elif isinstance(value, (dict, list)):
  105              parsed.rejected.append((key, "invalid", "a value must be a number, text or true / false"))
  106          else:
  107              parsed.values[key] = value
  108      return parsed
  109  
  110  
  111  def document(values: dict[str, Any], revision: int, *, stamp: str = "saved_at") -> dict[str, Any]:
  112      grouped: dict[str, dict[str, Any]] = {}
  113      for key in sorted(values):
  114          domain, rest = key.split(".", 1)
  115          grouped.setdefault(domain, {})[rest] = values[key]
  116      return {"schema_version": FILE_SCHEMA_VERSION, "revision": revision,
  117              stamp: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "values": grouped}
  118  
  119  
  120  def atomic_write(path: Path, data: bytes, *, replace: Callable[[str, str], None] = os.replace,
  121                   fsync: Callable[[int], None] = os.fsync) -> None:
  122      """Write ``data`` to ``path`` so that a reader sees the old or the new file, never a partial one."""
  123      fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
  124      try:
  125          with os.fdopen(fd, "wb") as f:
  126              f.write(data)
  127              f.flush()
  128              fsync(f.fileno())
  129          replace(tmp, str(path))
  130      except BaseException:
  131          if os.path.exists(tmp):
  132              os.unlink(tmp)
  133          raise
  134      dir_fd = os.open(path.parent, os.O_RDONLY)
  135      try:
  136          fsync(dir_fd)
  137      finally:
  138          os.close(dir_fd)
  139  
  140  
  141  @dataclass
  142  class LoadResult:
  143      values: dict[str, Any]
  144      revision: int
  145      issues: list[ConfigIssue]
  146      rejected: list[tuple[str, str, str]]
  147      loaded: bool
  148  
  149  
  150  class FileConfigStore:
  151      """The persisted configuration file (Stage 32). Replaces the Stage 31 memory store."""
  152  
  153      def __init__(self, directory: Path, forbidden_roots: tuple[Path, ...] = ()) -> None:
  154          self._dir = directory
  155          self._path = directory / CONFIG_FILE
  156          self._backup = directory / BACKUP_FILE
  157          self._lock = threading.Lock()
  158          self._revision = 0
  159          self._values: dict[str, Any] = {}
  160          self._loaded = False
  161          self._detail = ""
  162          # A newer-schema or unreadable file is never overwritten; a robot project is never written.
  163          self._writable = True
  164          resolved = directory.resolve()
  165          for root in forbidden_roots:
  166              root = root.resolve()
  167              if resolved == root or root in resolved.parents:
  168                  self._writable = False
  169                  self._detail = f"Persistence refused: {directory} is inside a robot project ({root})"
  170          # Test hooks (failure injection): the write primitives.
  171          self.replace: Callable[[str, str], None] = os.replace
  172          self.fsync: Callable[[int], None] = os.fsync
  173  
  174      @property
  175      def path(self) -> Path:
  176          return self._path
  177  
  178      @property
  179      def revision(self) -> int:
  180          return self._revision
  181  
  182      def values(self) -> dict[str, Any]:
  183          return dict(self._values)
  184  
  185      def info(self) -> PersistenceInfo:
  186          return PersistenceInfo(enabled=self._writable, location=str(self._path.relative_to(self._dir.parent)) if self._writable else "",
  187                                 loaded=self._loaded, detail=self._detail or f"Persisted to {CONFIG_FILE} in the dashboard data directory")
  188  
  189      def load(self) -> LoadResult:
  190          """Read the file. Any structural problem: nothing applied, an issue reported, the file kept as it is."""
  191          if not self._writable:
  192              return LoadResult({}, 0, [ConfigIssue(severity="error", code="persistence_refused", message=self._detail)], [], False)
  193          if not self._path.exists():
  194              self._detail = "No configuration file yet: defaults and environment apply"
  195              return LoadResult({}, 0, [], [], False)
  196          try:
  197              if self._path.stat().st_size > MAX_FILE_BYTES:
  198                  raise ConfigDocumentError(f"larger than {MAX_FILE_BYTES} bytes")
  199              parsed = parse_document(self._path.read_text(encoding="utf-8"))
  200          except (OSError, UnicodeDecodeError, ConfigDocumentError) as exc:
  201              future = isinstance(exc, ConfigDocumentError) and "is not supported" in str(exc)
  202              self._writable = not future  # never overwrite a file a newer dashboard wrote
  203              self._detail = f"{CONFIG_FILE} not applied: {exc}" + ("; the file is kept and not overwritten" if future else "")
  204              return LoadResult({}, 0, [ConfigIssue(severity="error", code="persisted_config_invalid", message=self._detail)], [], False)
  205          self._revision = parsed.revision
  206          issues = []
  207          if parsed.migrated_from is not None:
  208              issues.append(ConfigIssue(severity="info", code="persisted_config_migrated",
  209                                        message=f"{CONFIG_FILE} schema {parsed.migrated_from} read as schema {FILE_SCHEMA_VERSION}"))
  210          return LoadResult(dict(parsed.values), parsed.revision, issues, parsed.rejected, True)
  211  
  212      def accept(self, values: dict[str, Any], loaded: bool, detail: str = "") -> None:
  213          """What the config service accepted from the loaded file (all of it, or nothing)."""
  214          self._values = dict(values)
  215          self._loaded = loaded
  216          if detail:
  217              self._detail = detail
  218  
  219      def save(self, values: dict[str, Any], expected_revision: int) -> int:
  220          with self._lock:
  221              if not self._writable:
  222                  raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Configuration is not persisted: {self._detail}",
  223                                   details={"capability": "config_persistence"})
  224              if expected_revision != self._revision:
  225                  raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration changed meanwhile (revision {self._revision})",
  226                                   details={"expected": expected_revision, "current": self._revision})
  227              revision = self._revision + 1
  228              data = (json.dumps(document(values, revision), indent=2, sort_keys=True) + "\n").encode("utf-8")
  229              parse_document(data.decode("utf-8"))  # what is written is readable back
  230              self._dir.mkdir(parents=True, exist_ok=True)
  231              if self._path.exists():
  232                  atomic_write(self._backup, self._path.read_bytes(), replace=self.replace, fsync=self.fsync)
  233              atomic_write(self._path, data, replace=self.replace, fsync=self.fsync)
  234              self._revision, self._values, self._loaded = revision, dict(values), True
  235              self._detail = f"Persisted to {CONFIG_FILE} (revision {revision})"
  236              return revision
  237  
  238      def backup(self) -> Optional[ParsedDocument]:
  239          """The previous valid file, for rollback; None when there is none."""
  240          if not self._backup.exists():
  241              return None
  242          return parse_document(self._backup.read_text(encoding="utf-8"))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Durable configuration (Stage 32): a versioned, human-readable JSON file written atomically. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | File ``&lt;data_dir&gt;/config/dashboard_config.json`` (the dashboard's own data | Statement / continuation | Contributes File ``&lt;data_dir&gt;/config/dashboard_config.json`` (the dashboard's own data to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | directory; never inside a robot project), previous version kept as | Statement / continuation | Contributes directory; never inside a robot project), previous version kept as to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``dashboard_config.prev.json``:: | Statement / continuation | Contributes ``dashboard_config.prev.json``:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | {"schema_version": 1, "revision": 7, "saved_at": "2026-10-03T21:00:00Z", | Statement / continuation | Contributes {"schema_version": 1, "revision": 7, "saved_at": "2026-10-03T21:00:00Z", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | "values": {"dashboard": {"telemetry_hz": 10.0}, "booster_t2": {"stale.robot_state_ms": 1500}}} | Statement / continuation | Contributes "values": {"dashboard": {"telemetry_hz": 10.0}, "booster_t2": {"stale.robot_state_ms": 1500}}} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | Only configurable values are stored (never runtime facts, hardware acceptance, | Statement / continuation | Contributes Only configurable values are stored (never runtime facts, hardware acceptance, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | physical permission, armed / initialized state or secrets: the config service | Statement / continuation | Contributes physical permission, armed / initialized state or secrets: the config service to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | passes persistable values only). Schema 0 (a flat ``{"values": {"&lt;domain&gt;.&lt;key&gt;": | Statement / continuation | Contributes passes persistable values only). Schema 0 (a flat ``{"values": {"&lt;domain&gt;.&lt;key&gt;": to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | value}}``, no revision) is migrated on load; any newer schema is refused and the | Statement / continuation | Contributes value}}``, no revision) is migrated on load; any newer schema is refused and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | file is not overwritten. A write is serialize → temp file in the same directory | Statement / continuation | Contributes file is not overwritten. A write is serialize → temp file in the same directory to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | → flush + fsync → previous file copied to the backup → atomic rename → directory | Statement / continuation | Contributes → flush + fsync → previous file copied to the backup → atomic rename → directory to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | fsync; a failure leaves the previous file intact. | Statement / continuation | Contributes fsync; a failure leaves the previous file intact. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import tempfile | Python import | import tempfile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from datetime import datetime, timezone | Python import | from datetime import datetime, timezone | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.models.config import ConfigIssue, PersistenceInfo | Python import | from app.models.config import ConfigIssue, PersistenceInfo | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | CONFIG_FILE = "dashboard_config.json" | Assignment / annotation | Updates CONFIG_FILE from 'dashboard_config.json'. | Evaluated in module / file scope; state changes may affect later calls. | CONFIG_FILE |
| 36 | BACKUP_FILE = "dashboard_config.prev.json" | Assignment / annotation | Updates BACKUP_FILE from 'dashboard_config.prev.json'. | Evaluated in module / file scope; state changes may affect later calls. | BACKUP_FILE |
| 37 | FILE_SCHEMA_VERSION = 1 | Assignment / annotation | Updates FILE_SCHEMA_VERSION from 1. | Evaluated in module / file scope; state changes may affect later calls. | FILE_SCHEMA_VERSION |
| 38 | SUPPORTED_FILE_VERSIONS = (0, 1) | Assignment / annotation | Updates SUPPORTED_FILE_VERSIONS from (0, 1). | Evaluated in module / file scope; state changes may affect later calls. | SUPPORTED_FILE_VERSIONS |
| 39 | MAX_FILE_BYTES = 256 * 1024 | Assignment / annotation | Updates MAX_FILE_BYTES from 256 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_FILE_BYTES |
| 40 | STORABLE_DOMAINS = ("dashboard", "common", "booster_t2", "unitree_r1") | Assignment / annotation | Updates STORABLE_DOMAINS from ('dashboard', 'common', 'booster_t2', 'unitree_r1'). | Evaluated in module / file scope; state changes may affect later calls. | STORABLE_DOMAINS |
| 41 | KEY = re.compile(r"^[a-z][a-z0-9_]*(\\.[a-z0-9_]+)*$") | Assignment / annotation | Updates KEY from re.compile('^[a-z][a-z0-9_]*(\\\\.[a-z0-9_]+)*$'). | Evaluated in module / file scope; state changes may affect later calls. | KEY |
| 42 | DOC_KEYS = {"schema_version", "revision", "saved_at", "exported_at", "values", "note"} | Assignment / annotation | Updates DOC_KEYS from {'schema_version', 'revision', 'saved_at', 'exported_at', 'values', 'note'}. | Evaluated in module / file scope; state changes may affect later calls. | DOC_KEYS |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | class ConfigDocumentError(ValueError): | Class definition | Binds ConfigDocumentError with bases ValueError. | Class body is evaluated when the definition is reached. | ConfigDocumentError |
| 46 | """The document is not a configuration document this backend reads.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | class ParsedDocument: | Class definition | Binds ParsedDocument with bases object. | Class body is evaluated when the definition is reached. | ParsedDocument |
| 51 | schema_version: int | Assignment / annotation | Updates schema_version from (annotation only). | Evaluated in ParsedDocument; state changes may affect later calls. | schema_version |
| 52 | revision: int | Assignment / annotation | Updates revision from (annotation only). | Evaluated in ParsedDocument; state changes may affect later calls. | revision |
| 53 | # Flat "&lt;domain&gt;.&lt;key&gt;" -&gt; value (structure checked; field validation is the config service's). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | values: dict[str, Any] = field(default_factory=dict) | Assignment / annotation | Updates values from field(default_factory=dict). | Evaluated in ParsedDocument; state changes may affect later calls. | values |
| 55 | # (key, reason, detail) of entries refused for their structure (protected / unknown domains, bad keys). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | rejected: list[tuple[str, str, str]] = field(default_factory=list) | Assignment / annotation | Updates rejected from field(default_factory=list). | Evaluated in ParsedDocument; state changes may affect later calls. | rejected |
| 57 | migrated_from: Optional[int] = None | Assignment / annotation | Updates migrated_from from None. | Evaluated in ParsedDocument; state changes may affect later calls. | migrated_from |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def _no_constants(name: str) -&gt; Any: | Function definition | Binds _no_constants with arguments name: str . | Defines the callable during module or class initialization; body runs on invocation. | _no_constants |
| 61 | raise ConfigDocumentError(f"{name} is not valid JSON data") | Exception | Raises ConfigDocumentError(f'{name} is not valid JSON data'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def parse_document(text: str, *, max_bytes: int = MAX_FILE_BYTES) -&gt; ParsedDocument: | Function definition | Binds parse_document with arguments text: str, *, max_bytes: int=MAX_FILE_BYTES . | Defines the callable during module or class initialization; body runs on invocation. | parse_document |
| 65 | """A configuration document as data (strict JSON, size-limited); nothing in it is executed.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 66 | if len(text.encode("utf-8")) &gt; max_bytes: | Conditional | Checks len(text.encode('utf-8')) &gt; max_bytes. | Only the matching branch executes in parse_document. | Branch body |
| 67 | raise ConfigDocumentError(f"larger than {max_bytes} bytes") | Exception | Raises ConfigDocumentError(f'larger than {max_bytes} bytes'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 68 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in parse_document; effects depend on adjacent lines. | Enclosing construct |
| 69 | doc = json.loads(text, parse_constant=_no_constants) | Assignment / annotation | Updates doc from json.loads(text, parse_constant=_no_constants). | Evaluated in parse_document; state changes may affect later calls. | doc |
| 70 | except ValueError as exc: | Statement / continuation | Contributes except ValueError as exc: to the surrounding expression, declaration or configuration. | Interpreted in parse_document; effects depend on adjacent lines. | Enclosing construct |
| 71 | raise ConfigDocumentError(f"not valid JSON: {str(exc)[:120]}") from exc | Exception | Raises ConfigDocumentError(f'not valid JSON: {str(exc)[:120]}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 72 | if not isinstance(doc, dict): | Conditional | Checks not isinstance(doc, dict). | Only the matching branch executes in parse_document. | Branch body |
| 73 | raise ConfigDocumentError("the document must be a JSON object") | Exception | Raises ConfigDocumentError('the document must be a JSON object'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 74 | version = doc.get("schema_version", 0) | Assignment / annotation | Updates version from doc.get('schema_version', 0). | Evaluated in parse_document; state changes may affect later calls. | version |
| 75 | if isinstance(version, bool) or not isinstance(version, int): | Conditional | Checks isinstance(version, bool) or not isinstance(version, int). | Only the matching branch executes in parse_document. | Branch body |
| 76 | raise ConfigDocumentError("schema_version must be an integer") | Exception | Raises ConfigDocumentError('schema_version must be an integer'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 77 | if version not in SUPPORTED_FILE_VERSIONS: | Conditional | Checks version not in SUPPORTED_FILE_VERSIONS. | Only the matching branch executes in parse_document. | Branch body |
| 78 | raise ConfigDocumentError(f"schema_version {version} is not supported (supported: {list(SUPPORTED_FILE_VERSIONS)})") | Exception | Raises ConfigDocumentError(f'schema_version {version} is not supported (supported: {list(SUPPORTED_FILE_VERSIONS)})'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 79 | extra = set(doc) - DOC_KEYS | Assignment / annotation | Updates extra from set(doc) - DOC_KEYS. | Evaluated in parse_document; state changes may affect later calls. | extra |
| 80 | if extra: | Conditional | Checks extra. | Only the matching branch executes in parse_document. | Branch body |
| 81 | raise ConfigDocumentError(f"unknown top-level fields {sorted(extra)[:5]}") | Exception | Raises ConfigDocumentError(f'unknown top-level fields {sorted(extra)[:5]}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 82 | revision = doc.get("revision", 0) | Assignment / annotation | Updates revision from doc.get('revision', 0). | Evaluated in parse_document; state changes may affect later calls. | revision |
| 83 | if isinstance(revision, bool) or not isinstance(revision, int) or revision &lt; 0: | Conditional | Checks isinstance(revision, bool) or not isinstance(revision, int) or revision &lt; 0. | Only the matching branch executes in parse_document. | Branch body |
| 84 | raise ConfigDocumentError("revision must be a non-negative integer") | Exception | Raises ConfigDocumentError('revision must be a non-negative integer'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 85 | raw = doc.get("values", {}) | Assignment / annotation | Updates raw from doc.get('values', {}). | Evaluated in parse_document; state changes may affect later calls. | raw |
| 86 | if not isinstance(raw, dict): | Conditional | Checks not isinstance(raw, dict). | Only the matching branch executes in parse_document. | Branch body |
| 87 | raise ConfigDocumentError("values must be an object") | Exception | Raises ConfigDocumentError('values must be an object'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 88 | parsed = ParsedDocument(schema_version=FILE_SCHEMA_VERSION, revision=revision, migrated_from=version if version != FILE_SCHEMA_VERSION else None) | Assignment / annotation | Updates parsed from ParsedDocument(schema_version=FILE_SCHEMA_VERSION, revision=revision, migrated_from=version if version != FILE_SCHEMA_VERSION else None). | Evaluated in parse_document; state changes may affect later calls. | parsed |
| 89 | if version == 0:  # flat "&lt;domain&gt;.&lt;key&gt;": value | Conditional | Checks version == 0. | Only the matching branch executes in parse_document. | Branch body |
| 90 | items = [(str(k), v) for k, v in raw.items()] | Assignment / annotation | Updates items from [(str(k), v) for k, v in raw.items()]. | Evaluated in parse_document; state changes may affect later calls. | items |
| 91 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in parse_document; effects depend on adjacent lines. | Enclosing construct |
| 92 | items = [] | Assignment / annotation | Updates items from []. | Evaluated in parse_document; state changes may affect later calls. | items |
| 93 | for domain, group in raw.items(): | Iteration | Binds (domain, group) for members of raw.items(). | Repeats the enclosed operations in parse_document. | Loop body |
| 94 | if not isinstance(group, dict): | Conditional | Checks not isinstance(group, dict). | Only the matching branch executes in parse_document. | Branch body |
| 95 | parsed.rejected.append((str(domain)[:64], "invalid", "a domain must map keys to values")) | Function or method call | Applies parsed.rejected.append to (str(domain)[:64], 'invalid', 'a domain must map keys to values'). | Runs when parse_document reaches the expression. | parsed.rejected.append |
| 96 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in parse_document; effects depend on adjacent lines. | Enclosing construct |
| 97 | items += [(f"{domain}.{k}", v) for k, v in group.items()] | Assignment / annotation | Updates items from [(f'{domain}.{k}', v) for k, v in group.items()]. | Evaluated in parse_document; state changes may affect later calls. | items |
| 98 | for key, value in items: | Iteration | Binds (key, value) for members of items. | Repeats the enclosed operations in parse_document. | Loop body |
| 99 | domain = key.split(".", 1)[0] | Assignment / annotation | Updates domain from key.split('.', 1)[0]. | Evaluated in parse_document; state changes may affect later calls. | domain |
| 100 | if domain == "protected": | Conditional | Checks domain == 'protected'. | Only the matching branch executes in parse_document. | Branch body |
| 101 | parsed.rejected.append((key[:96], "protected", "Runtime and safety facts cannot be configured")) | Function or method call | Applies parsed.rejected.append to (key[:96], 'protected', 'Runtime and safety facts cannot be configured'). | Runs when parse_document reaches the expression. | parsed.rejected.append |
| 102 | elif domain not in STORABLE_DOMAINS or not KEY.match(key) or "." not in key: | Conditional | Checks domain not in STORABLE_DOMAINS or not KEY.match(key) or '.' not in key. | Only the matching branch executes in parse_document. | Branch body |
| 103 | parsed.rejected.append((key[:96], "unknown", "Not a configuration key")) | Function or method call | Applies parsed.rejected.append to (key[:96], 'unknown', 'Not a configuration key'). | Runs when parse_document reaches the expression. | parsed.rejected.append |
| 104 | elif isinstance(value, (dict, list)): | Conditional | Checks isinstance(value, (dict, list)). | Only the matching branch executes in parse_document. | Branch body |
| 105 | parsed.rejected.append((key, "invalid", "a value must be a number, text or true / false")) | Function or method call | Applies parsed.rejected.append to (key, 'invalid', 'a value must be a number, text or true / false'). | Runs when parse_document reaches the expression. | parsed.rejected.append |
| 106 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in parse_document; effects depend on adjacent lines. | Enclosing construct |
| 107 | parsed.values[key] = value | Assignment / annotation | Updates parsed.values[key] from value. | Evaluated in parse_document; state changes may affect later calls. | parsed.values[key] |
| 108 | return parsed | Return | Exits with parsed. | Control and any result return to the caller. | Caller |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def document(values: dict[str, Any], revision: int, *, stamp: str = "saved_at") -&gt; dict[str, Any]: | Function definition | Binds document with arguments values: dict[str, Any], revision: int, *, stamp: str='saved_at' . | Defines the callable during module or class initialization; body runs on invocation. | document |
| 112 | grouped: dict[str, dict[str, Any]] = {} | Assignment / annotation | Updates grouped from {}. | Evaluated in document; state changes may affect later calls. | grouped |
| 113 | for key in sorted(values): | Iteration | Binds key for members of sorted(values). | Repeats the enclosed operations in document. | Loop body |
| 114 | domain, rest = key.split(".", 1) | Assignment / annotation | Updates (domain, rest) from key.split('.', 1). | Evaluated in document; state changes may affect later calls. | (domain, rest) |
| 115 | grouped.setdefault(domain, {})[rest] = values[key] | Assignment / annotation | Updates grouped.setdefault(domain, {})[rest] from values[key]. | Evaluated in document; state changes may affect later calls. | grouped.setdefault(domain, {})[rest] |
| 116 | return {"schema_version": FILE_SCHEMA_VERSION, "revision": revision, | Return | Exits with {'schema_version': FILE_SCHEMA_VERSION, 'revision': revision, stamp: datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'values': groupe…. | Control and any result return to the caller. | Caller |
| 117 | stamp: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "values": grouped} | Function or method call | Applies datetime.now(timezone.utc).strftime to '%Y-%m-%dT%H:%M:%SZ'. | Runs when document reaches the expression. | datetime.now(timezone.utc).strftime |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def atomic_write(path: Path, data: bytes, *, replace: Callable[[str, str], None] = os.replace, | Function definition | Binds atomic_write with arguments path: Path, data: bytes, *, replace: Callable[[str, str], None]=os.replace, fsync: Callable[[int], None]=os.fsync . | Defines the callable during module or class initialization; body runs on invocation. | atomic_write |
| 121 | fsync: Callable[[int], None] = os.fsync) -&gt; None: | Statement / continuation | Contributes fsync: Callable[[int], None] = os.fsync) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in atomic_write; effects depend on adjacent lines. | Enclosing construct |
| 122 | """Write ``data`` to ``path`` so that a reader sees the old or the new file, never a partial one.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 123 | fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp") | Assignment / annotation | Updates (fd, tmp) from tempfile.mkstemp(dir=path.parent, prefix=f'.{path.name}.', suffix='.tmp'). | Evaluated in atomic_write; state changes may affect later calls. | (fd, tmp) |
| 124 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in atomic_write; effects depend on adjacent lines. | Enclosing construct |
| 125 | with os.fdopen(fd, "wb") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 126 | f.write(data) | Function or method call | Applies f.write to data. | Runs when atomic_write reaches the expression. | f.write |
| 127 | f.flush() | Function or method call | Applies f.flush to the configured arguments. | Runs when atomic_write reaches the expression. | f.flush |
| 128 | fsync(f.fileno()) | Function or method call | Applies fsync to f.fileno(). | Runs when atomic_write reaches the expression. | fsync |
| 129 | replace(tmp, str(path)) | Function or method call | Applies replace to tmp, str(path). | Runs when atomic_write reaches the expression. | replace |
| 130 | except BaseException: | Statement / continuation | Contributes except BaseException: to the surrounding expression, declaration or configuration. | Interpreted in atomic_write; effects depend on adjacent lines. | Enclosing construct |
| 131 | if os.path.exists(tmp): | Conditional | Checks os.path.exists(tmp). | Only the matching branch executes in atomic_write. | Branch body |
| 132 | os.unlink(tmp) | Function or method call | Applies os.unlink to tmp. | Runs when atomic_write reaches the expression. | os.unlink |
| 133 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 134 | dir_fd = os.open(path.parent, os.O_RDONLY) | Assignment / annotation | Updates dir_fd from os.open(path.parent, os.O_RDONLY). | Evaluated in atomic_write; state changes may affect later calls. | dir_fd |
| 135 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in atomic_write; effects depend on adjacent lines. | Enclosing construct |
| 136 | fsync(dir_fd) | Function or method call | Applies fsync to dir_fd. | Runs when atomic_write reaches the expression. | fsync |
| 137 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in atomic_write; effects depend on adjacent lines. | Enclosing construct |
| 138 | os.close(dir_fd) | Function or method call | Applies os.close to dir_fd. | Runs when atomic_write reaches the expression. | os.close |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | class LoadResult: | Class definition | Binds LoadResult with bases object. | Class body is evaluated when the definition is reached. | LoadResult |
| 143 | values: dict[str, Any] | Assignment / annotation | Updates values from (annotation only). | Evaluated in LoadResult; state changes may affect later calls. | values |
| 144 | revision: int | Assignment / annotation | Updates revision from (annotation only). | Evaluated in LoadResult; state changes may affect later calls. | revision |
| 145 | issues: list[ConfigIssue] | Assignment / annotation | Updates issues from (annotation only). | Evaluated in LoadResult; state changes may affect later calls. | issues |
| 146 | rejected: list[tuple[str, str, str]] | Assignment / annotation | Updates rejected from (annotation only). | Evaluated in LoadResult; state changes may affect later calls. | rejected |
| 147 | loaded: bool | Assignment / annotation | Updates loaded from (annotation only). | Evaluated in LoadResult; state changes may affect later calls. | loaded |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | class FileConfigStore: | Class definition | Binds FileConfigStore with bases object. | Class body is evaluated when the definition is reached. | FileConfigStore |
| 151 | """The persisted configuration file (Stage 32). Replaces the Stage 31 memory store.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def __init__(self, directory: Path, forbidden_roots: tuple[Path, ...] = ()) -&gt; None: | Function definition | Binds __init__ with arguments self, directory: Path, forbidden_roots: tuple[Path, ...]=() . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 154 | self._dir = directory | Assignment / annotation | Updates self._dir from directory. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._dir |
| 155 | self._path = directory / CONFIG_FILE | Assignment / annotation | Updates self._path from directory / CONFIG_FILE. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._path |
| 156 | self._backup = directory / BACKUP_FILE | Assignment / annotation | Updates self._backup from directory / BACKUP_FILE. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._backup |
| 157 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._lock |
| 158 | self._revision = 0 | Assignment / annotation | Updates self._revision from 0. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._revision |
| 159 | self._values: dict[str, Any] = {} | Assignment / annotation | Updates self._values from {}. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._values |
| 160 | self._loaded = False | Assignment / annotation | Updates self._loaded from False. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._loaded |
| 161 | self._detail = "" | Assignment / annotation | Updates self._detail from ''. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._detail |
| 162 | # A newer-schema or unreadable file is never overwritten; a robot project is never written. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 163 | self._writable = True | Assignment / annotation | Updates self._writable from True. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._writable |
| 164 | resolved = directory.resolve() | Assignment / annotation | Updates resolved from directory.resolve(). | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | resolved |
| 165 | for root in forbidden_roots: | Iteration | Binds root for members of forbidden_roots. | Repeats the enclosed operations in FileConfigStore.__init__. | Loop body |
| 166 | root = root.resolve() | Assignment / annotation | Updates root from root.resolve(). | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | root |
| 167 | if resolved == root or root in resolved.parents: | Conditional | Checks resolved == root or root in resolved.parents. | Only the matching branch executes in FileConfigStore.__init__. | Branch body |
| 168 | self._writable = False | Assignment / annotation | Updates self._writable from False. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._writable |
| 169 | self._detail = f"Persistence refused: {directory} is inside a robot project ({root})" | Assignment / annotation | Updates self._detail from f'Persistence refused: {directory} is inside a robot project ({root})'. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self._detail |
| 170 | # Test hooks (failure injection): the write primitives. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 171 | self.replace: Callable[[str, str], None] = os.replace | Assignment / annotation | Updates self.replace from os.replace. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self.replace |
| 172 | self.fsync: Callable[[int], None] = os.fsync | Assignment / annotation | Updates self.fsync from os.fsync. | Evaluated in FileConfigStore.__init__; state changes may affect later calls. | self.fsync |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in FileConfigStore; effects depend on adjacent lines. | Enclosing construct |
| 175 | def path(self) -&gt; Path: | Function definition | Binds path with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | path |
| 176 | return self._path | Return | Exits with self._path. | Control and any result return to the caller. | Caller |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in FileConfigStore; effects depend on adjacent lines. | Enclosing construct |
| 179 | def revision(self) -&gt; int: | Function definition | Binds revision with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | revision |
| 180 | return self._revision | Return | Exits with self._revision. | Control and any result return to the caller. | Caller |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | def values(self) -&gt; dict[str, Any]: | Function definition | Binds values with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | values |
| 183 | return dict(self._values) | Return | Exits with dict(self._values). | Control and any result return to the caller. | Caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | def info(self) -&gt; PersistenceInfo: | Function definition | Binds info with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | info |
| 186 | return PersistenceInfo(enabled=self._writable, location=str(self._path.relative_to(self._dir.parent)) if self._writable else "", | Return | Exits with PersistenceInfo(enabled=self._writable, location=str(self._path.relative_to(self._dir.parent)) if self._writable else '', loaded=self._loaded, d…. | Control and any result return to the caller. | Caller |
| 187 | loaded=self._loaded, detail=self._detail or f"Persisted to {CONFIG_FILE} in the dashboard data directory") | Statement / continuation | Contributes loaded=self._loaded, detail=self._detail or f"Persisted to {CONFIG_FILE} in the dashboard data directory") to the surrounding expression, declaration or configuration. | Interpreted in FileConfigStore.info; effects depend on adjacent lines. | Enclosing construct |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | def load(self) -&gt; LoadResult: | Function definition | Binds load with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | load |
| 190 | """Read the file. Any structural problem: nothing applied, an issue reported, the file kept as it is.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 191 | if not self._writable: | Conditional | Checks not self._writable. | Only the matching branch executes in FileConfigStore.load. | Branch body |
| 192 | return LoadResult({}, 0, [ConfigIssue(severity="error", code="persistence_refused", message=self._detail)], [], False) | Return | Exits with LoadResult({}, 0, [ConfigIssue(severity='error', code='persistence_refused', message=self._detail)], [], False). | Control and any result return to the caller. | Caller |
| 193 | if not self._path.exists(): | Conditional | Checks not self._path.exists(). | Only the matching branch executes in FileConfigStore.load. | Branch body |
| 194 | self._detail = "No configuration file yet: defaults and environment apply" | Assignment / annotation | Updates self._detail from 'No configuration file yet: defaults and environment apply'. | Evaluated in FileConfigStore.load; state changes may affect later calls. | self._detail |
| 195 | return LoadResult({}, 0, [], [], False) | Return | Exits with LoadResult({}, 0, [], [], False). | Control and any result return to the caller. | Caller |
| 196 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FileConfigStore.load; effects depend on adjacent lines. | Enclosing construct |
| 197 | if self._path.stat().st_size &gt; MAX_FILE_BYTES: | Conditional | Checks self._path.stat().st_size &gt; MAX_FILE_BYTES. | Only the matching branch executes in FileConfigStore.load. | Branch body |
| 198 | raise ConfigDocumentError(f"larger than {MAX_FILE_BYTES} bytes") | Exception | Raises ConfigDocumentError(f'larger than {MAX_FILE_BYTES} bytes'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 199 | parsed = parse_document(self._path.read_text(encoding="utf-8")) | API call | Invokes self._path.read_text with the resolved arguments. | encoding='utf-8'. Runs in FileConfigStore.load. | self._path.read_text |
| 200 | except (OSError, UnicodeDecodeError, ConfigDocumentError) as exc: | Statement / continuation | Contributes except (OSError, UnicodeDecodeError, ConfigDocumentError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in FileConfigStore.load; effects depend on adjacent lines. | Enclosing construct |
| 201 | future = isinstance(exc, ConfigDocumentError) and "is not supported" in str(exc) | Assignment / annotation | Updates future from isinstance(exc, ConfigDocumentError) and 'is not supported' in str(exc). | Evaluated in FileConfigStore.load; state changes may affect later calls. | future |
| 202 | self._writable = not future  # never overwrite a file a newer dashboard wrote | Assignment / annotation | Updates self._writable from not future. | Evaluated in FileConfigStore.load; state changes may affect later calls. | self._writable |
| 203 | self._detail = f"{CONFIG_FILE} not applied: {exc}" + ("; the file is kept and not overwritten" if future else "") | Assignment / annotation | Updates self._detail from f'{CONFIG_FILE} not applied: {exc}' + ('; the file is kept and not overwritten' if future else ''). | Evaluated in FileConfigStore.load; state changes may affect later calls. | self._detail |
| 204 | return LoadResult({}, 0, [ConfigIssue(severity="error", code="persisted_config_invalid", message=self._detail)], [], False) | Return | Exits with LoadResult({}, 0, [ConfigIssue(severity='error', code='persisted_config_invalid', message=self._detail)], [], False). | Control and any result return to the caller. | Caller |
| 205 | self._revision = parsed.revision | Assignment / annotation | Updates self._revision from parsed.revision. | Evaluated in FileConfigStore.load; state changes may affect later calls. | self._revision |
| 206 | issues = [] | Assignment / annotation | Updates issues from []. | Evaluated in FileConfigStore.load; state changes may affect later calls. | issues |
| 207 | if parsed.migrated_from is not None: | Conditional | Checks parsed.migrated_from is not None. | Only the matching branch executes in FileConfigStore.load. | Branch body |
| 208 | issues.append(ConfigIssue(severity="info", code="persisted_config_migrated", | Function or method call | Applies issues.append to ConfigIssue(severity='info', code='persisted_config_migrated', message=f'{CONFIG_FILE} schema {parsed.migrated_from} read as schema {FILE_SCHEMA…. | Runs when FileConfigStore.load reaches the expression. | issues.append |
| 209 | message=f"{CONFIG_FILE} schema {parsed.migrated_from} read as schema {FILE_SCHEMA_VERSION}")) | Statement / continuation | Contributes message=f"{CONFIG_FILE} schema {parsed.migrated_from} read as schema {FILE_SCHEMA_VERSION}")) to the surrounding expression, declaration or configuration. | Interpreted in FileConfigStore.load; effects depend on adjacent lines. | Enclosing construct |
| 210 | return LoadResult(dict(parsed.values), parsed.revision, issues, parsed.rejected, True) | Return | Exits with LoadResult(dict(parsed.values), parsed.revision, issues, parsed.rejected, True). | Control and any result return to the caller. | Caller |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | def accept(self, values: dict[str, Any], loaded: bool, detail: str = "") -&gt; None: | Function definition | Binds accept with arguments self, values: dict[str, Any], loaded: bool, detail: str='' . | Defines the callable during module or class initialization; body runs on invocation. | accept |
| 213 | """What the config service accepted from the loaded file (all of it, or nothing).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 214 | self._values = dict(values) | Assignment / annotation | Updates self._values from dict(values). | Evaluated in FileConfigStore.accept; state changes may affect later calls. | self._values |
| 215 | self._loaded = loaded | Assignment / annotation | Updates self._loaded from loaded. | Evaluated in FileConfigStore.accept; state changes may affect later calls. | self._loaded |
| 216 | if detail: | Conditional | Checks detail. | Only the matching branch executes in FileConfigStore.accept. | Branch body |
| 217 | self._detail = detail | Assignment / annotation | Updates self._detail from detail. | Evaluated in FileConfigStore.accept; state changes may affect later calls. | self._detail |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | def save(self, values: dict[str, Any], expected_revision: int) -&gt; int: | Function definition | Binds save with arguments self, values: dict[str, Any], expected_revision: int . | Defines the callable during module or class initialization; body runs on invocation. | save |
| 220 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 221 | if not self._writable: | Conditional | Checks not self._writable. | Only the matching branch executes in FileConfigStore.save. | Branch body |
| 222 | raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Configuration is not persisted: {self._detail}", | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'Configuration is not persisted: {self._detail}', details={'capability': 'config_persistence'}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 223 | details={"capability": "config_persistence"}) | Statement / continuation | Contributes details={"capability": "config_persistence"}) to the surrounding expression, declaration or configuration. | Interpreted in FileConfigStore.save; effects depend on adjacent lines. | Enclosing construct |
| 224 | if expected_revision != self._revision: | Conditional | Checks expected_revision != self._revision. | Only the matching branch executes in FileConfigStore.save. | Branch body |
| 225 | raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration changed meanwhile (revision {self._revision})", | Exception | Raises ApiProblem(ErrorCode.REVISION_CONFLICT, f'Configuration changed meanwhile (revision {self._revision})', details={'expected': expected_revision, …. | Unwinds until a compatible handler catches it. | Exception handlers |
| 226 | details={"expected": expected_revision, "current": self._revision}) | Statement / continuation | Contributes details={"expected": expected_revision, "current": self._revision}) to the surrounding expression, declaration or configuration. | Interpreted in FileConfigStore.save; effects depend on adjacent lines. | Enclosing construct |
| 227 | revision = self._revision + 1 | Assignment / annotation | Updates revision from self._revision + 1. | Evaluated in FileConfigStore.save; state changes may affect later calls. | revision |
| 228 | data = (json.dumps(document(values, revision), indent=2, sort_keys=True) + "\\n").encode("utf-8") | Assignment / annotation | Updates data from (json.dumps(document(values, revision), indent=2, sort_keys=True) + '\\n').encode('utf-8'). | Evaluated in FileConfigStore.save; state changes may affect later calls. | data |
| 229 | parse_document(data.decode("utf-8"))  # what is written is readable back | Function or method call | Applies parse_document to data.decode('utf-8'). | Runs when FileConfigStore.save reaches the expression. | parse_document |
| 230 | self._dir.mkdir(parents=True, exist_ok=True) | Function or method call | Applies self._dir.mkdir to the configured arguments. | Runs when FileConfigStore.save reaches the expression. | self._dir.mkdir |
| 231 | if self._path.exists(): | Conditional | Checks self._path.exists(). | Only the matching branch executes in FileConfigStore.save. | Branch body |
| 232 | atomic_write(self._backup, self._path.read_bytes(), replace=self.replace, fsync=self.fsync) | Function or method call | Applies atomic_write to self._backup, self._path.read_bytes(). | Runs when FileConfigStore.save reaches the expression. | atomic_write |
| 233 | atomic_write(self._path, data, replace=self.replace, fsync=self.fsync) | Function or method call | Applies atomic_write to self._path, data. | Runs when FileConfigStore.save reaches the expression. | atomic_write |
| 234 | self._revision, self._values, self._loaded = revision, dict(values), True | Assignment / annotation | Updates (self._revision, self._values, self._loaded) from (revision, dict(values), True). | Evaluated in FileConfigStore.save; state changes may affect later calls. | (self._revision, self._values, self._loaded) |
| 235 | self._detail = f"Persisted to {CONFIG_FILE} (revision {revision})" | Assignment / annotation | Updates self._detail from f'Persisted to {CONFIG_FILE} (revision {revision})'. | Evaluated in FileConfigStore.save; state changes may affect later calls. | self._detail |
| 236 | return revision | Return | Exits with revision. | Control and any result return to the caller. | Caller |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | def backup(self) -&gt; Optional[ParsedDocument]: | Function definition | Binds backup with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | backup |
| 239 | """The previous valid file, for rollback; None when there is none.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 240 | if not self._backup.exists(): | Conditional | Checks not self._backup.exists(). | Only the matching branch executes in FileConfigStore.backup. | Branch body |
| 241 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 242 | return parse_document(self._backup.read_text(encoding="utf-8")) | API call | Invokes self._backup.read_text with the resolved arguments. | encoding='utf-8'. Runs in FileConfigStore.backup. | self._backup.read_text |

<a id="f-c19f91981537a1"></a>

#### 10.254 Booster_T2/dashboard/backend/app/config/schema.py

- Package and format — · python · dashboard Python service. 127 lines.
- Role Configuration field specifications (Stage 31): what each setting is, where it lives, who may change it..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](#f-6684f8f072a5e0).
- Referenced by [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/config.py](part_038.md#f-84ec4e0967b45c), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/config.py](part_040.md#f-981096676fe3e9), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/tests/test_config.py](part_046.md#f-30e2ceb74c04ad), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3).
- Definitions FieldSpec L27, validate L58, _ro L88, dashboard_specs L96, persistable L54.

**Original source with line numbers**

```python
    1  """Configuration field specifications (Stage 31): what each setting is, where it lives, who may change it.
    2  
    3  Common code declares only dashboard and common-policy fields here. A robot's
    4  own fields are declared by its adapter (``RobotAdapter.config_fields()``), so
    5  no robot's topics, limits or identity appear as common configuration.
    6  Protected runtime / safety facts are not specs: the config service reads them
    7  from the runtime manager, health and the physical execution policy, and they
    8  can never be edited or persisted.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import math
   14  import re
   15  from dataclasses import dataclass, field
   16  from typing import Any, Callable, Optional
   17  
   18  from app import __version__
   19  from app.config.settings import Settings
   20  
   21  # (value, effective lookup) -> error text or None; for checks across fields (e.g. a default below a limit).
   22  CrossCheck = Callable[[Any, Callable[[str], Any]], Optional[str]]
   23  MAX_TEXT = 256
   24  
   25  
   26  @dataclass(frozen=True)
   27  class FieldSpec:
   28      key: str
   29      domain: str
   30      label: str
   31      type: str
   32      # The value this process started with (code default, environment, or a persisted value applied at startup).
   33      read: Callable[[Settings], Any]
   34      default: Any
   35      description: str = ""
   36      robot_id: Optional[str] = None
   37      env: Optional[str] = None
   38      # Dotted ``Settings`` attribute a persisted value is applied to at startup (restart-required fields).
   39      settings_path: Optional[str] = None
   40      units: Optional[str] = None
   41      editable: bool = False
   42      # False = applied live through a hook; True = takes effect at the next start.
   43      restart_required: bool = True
   44      sensitive: bool = False
   45      enum_values: tuple[str, ...] = ()
   46      minimum: Optional[float] = None
   47      maximum: Optional[float] = None
   48      pattern: Optional[str] = None
   49      read_only_reason: str = ""
   50      check: Optional[CrossCheck] = None
   51      tags: tuple[str, ...] = field(default=())
   52  
   53      @property
   54      def persistable(self) -> bool:
   55          return self.editable
   56  
   57  
   58  def validate(spec: FieldSpec, value: Any) -> tuple[Any, Optional[str]]:
   59      """``(value, None)`` when valid (ints accepted for floats), else ``(None, reason)``. Never coerces strings."""
   60      t = spec.type
   61      if t == "bool":
   62          if not isinstance(value, bool):
   63              return None, "must be true or false"
   64      elif t == "int":
   65          if isinstance(value, bool) or not isinstance(value, int):
   66              return None, "must be an integer"
   67      elif t == "float":
   68          if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
   69              return None, "must be a finite number"
   70          value = float(value)
   71      elif t in ("str", "enum", "path"):
   72          if not isinstance(value, str) or len(value) > MAX_TEXT:
   73              return None, f"must be text of at most {MAX_TEXT} characters"
   74          if t == "enum" and value not in spec.enum_values:
   75              return None, f"must be one of {list(spec.enum_values)}"
   76      else:
   77          return None, f"unsupported type {t}"
   78      if t in ("int", "float"):
   79          if spec.minimum is not None and value < spec.minimum:
   80              return None, f"must be at least {spec.minimum}"
   81          if spec.maximum is not None and value > spec.maximum:
   82              return None, f"must be at most {spec.maximum}"
   83      if spec.pattern is not None and isinstance(value, str) and not re.fullmatch(spec.pattern, value):
   84          return None, f"must match {spec.pattern}"
   85      return value, None
   86  
   87  
   88  def _ro(reason: str) -> dict[str, Any]:
   89      return {"read_only_reason": reason}
   90  
   91  
   92  LOCAL_ONLY = "The dashboard binds loopback only, by design"
   93  ENV_OWNED = "Set by its environment variable when the backend starts"
   94  
   95  
   96  def dashboard_specs() -> list[FieldSpec]:
   97      """Generic dashboard settings and the common policy values shared by every robot."""
   98      return [
   99          FieldSpec("dashboard.version", "dashboard", "Dashboard version", "str", lambda s: __version__, __version__,
  100                    **_ro("A fact of the installed code")),
  101          FieldSpec("dashboard.host", "dashboard", "Listen address", "str", lambda s: s.host, "127.0.0.1", **_ro(LOCAL_ONLY)),
  102          FieldSpec("dashboard.port", "dashboard", "Listen port", "int", lambda s: s.port, 8000, env="DASHBOARD_PORT",
  103                    **_ro("Chosen by the start script (DASHBOARD_PORT)")),
  104          FieldSpec("dashboard.mock_mode", "dashboard", "Mock mode", "bool", lambda s: s.mock_mode, True, env="DASHBOARD_MOCK_MODE",
  105                    settings_path="mock_mode", editable=True,
  106                    description="Simulated robot data instead of ROS 2 (labelled MOCK everywhere)"),
  107          FieldSpec("dashboard.mock_scenario", "dashboard", "Mock scenario", "enum", lambda s: s.mock_scenario, "demo",
  108                    env="DASHBOARD_MOCK_SCENARIO", settings_path="mock_scenario", editable=True, enum_values=("demo", "idle")),
  109          FieldSpec("dashboard.telemetry_hz", "dashboard", "Telemetry rate", "float", lambda s: s.telemetry_hz, 5.0,
  110                    env="DASHBOARD_TELEMETRY_HZ", settings_path="telemetry_hz", units="Hz", editable=True, restart_required=False,
  111                    minimum=0.5, maximum=20.0, description="WebSocket snapshot rate (applied live)"),
  112          FieldSpec("dashboard.log_buffer_size", "dashboard", "Log buffer", "int", lambda s: s.log_buffer_size, 2000,
  113                    env="DASHBOARD_LOG_BUFFER", settings_path="log_buffer_size", units="entries", editable=True,
  114                    minimum=100, maximum=100_000, description="In-memory log entries kept (lost on restart)"),
  115          FieldSpec("dashboard.data_dir", "dashboard", "Data directory", "path", lambda s: s.data_dir or "", "",
  116                    env="DASHBOARD_DATA_DIR", description="Dashboard-owned replay and configuration files",
  117                    **_ro("Where configuration is persisted: environment only")),
  118          FieldSpec("common.local_only", "common", "Local only", "bool", lambda s: True, True, **_ro(LOCAL_ONLY)),
  119          FieldSpec("common.log_query_limit", "common", "Log query limit", "int", lambda s: 2000, 2000, units="entries",
  120                    **_ro("A bound of the log API")),
  121          FieldSpec("common.replay_import_limit", "common", "Replay import limit", "int", lambda s: 8 * 1024 * 1024,
  122                    8 * 1024 * 1024, units="bytes", **_ro("A bound of the replay import")),
  123          FieldSpec("common.ai_planner", "common", "AI planner", "str", lambda s: "mock", "mock",
  124                    **_ro("No language-model planner is integrated (deterministic mock only)")),
  125          FieldSpec("common.command_target", "common", "Command target", "str", lambda s: "explicit robot id", "explicit robot id",
  126                    **_ro("Commands always name their robot; 'active' is for reads only")),
  127      ]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Configuration field specifications (Stage 31): what each setting is, where it lives, who may change it. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Common code declares only dashboard and common-policy fields here. A robot's | Statement / continuation | Contributes Common code declares only dashboard and common-policy fields here. A robot's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | own fields are declared by its adapter (``RobotAdapter.config_fields()``), so | Statement / continuation | Contributes own fields are declared by its adapter (``RobotAdapter.config_fields()``), so to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | no robot's topics, limits or identity appear as common configuration. | Statement / continuation | Contributes no robot's topics, limits or identity appear as common configuration. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Protected runtime / safety facts are not specs: the config service reads them | Statement / continuation | Contributes Protected runtime / safety facts are not specs: the config service reads them to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | from the runtime manager, health and the physical execution policy, and they | Statement / continuation | Contributes from the runtime manager, health and the physical execution policy, and they to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | can never be edited or persisted. | Statement / continuation | Contributes can never be edited or persisted. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from app import __version__ | Python import | from app import __version__ | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | # (value, effective lookup) -&gt; error text or None; for checks across fields (e.g. a default below a limit). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | CrossCheck = Callable[[Any, Callable[[str], Any]], Optional[str]] | Assignment / annotation | Updates CrossCheck from Callable[[Any, Callable[[str], Any]], Optional[str]]. | Evaluated in module / file scope; state changes may affect later calls. | CrossCheck |
| 23 | MAX_TEXT = 256 | Assignment / annotation | Updates MAX_TEXT from 256. | Evaluated in module / file scope; state changes may affect later calls. | MAX_TEXT |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 27 | class FieldSpec: | Class definition | Binds FieldSpec with bases object. | Class body is evaluated when the definition is reached. | FieldSpec |
| 28 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in FieldSpec; state changes may affect later calls. | key |
| 29 | domain: str | Assignment / annotation | Updates domain from (annotation only). | Evaluated in FieldSpec; state changes may affect later calls. | domain |
| 30 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in FieldSpec; state changes may affect later calls. | label |
| 31 | type: str | Assignment / annotation | Updates type from (annotation only). | Evaluated in FieldSpec; state changes may affect later calls. | type |
| 32 | # The value this process started with (code default, environment, or a persisted value applied at startup). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | read: Callable[[Settings], Any] | Assignment / annotation | Updates read from (annotation only). | Evaluated in FieldSpec; state changes may affect later calls. | read |
| 34 | default: Any | Assignment / annotation | Updates default from (annotation only). | Evaluated in FieldSpec; state changes may affect later calls. | default |
| 35 | description: str = "" | Assignment / annotation | Updates description from ''. | Evaluated in FieldSpec; state changes may affect later calls. | description |
| 36 | robot_id: Optional[str] = None | Assignment / annotation | Updates robot_id from None. | Evaluated in FieldSpec; state changes may affect later calls. | robot_id |
| 37 | env: Optional[str] = None | Assignment / annotation | Updates env from None. | Evaluated in FieldSpec; state changes may affect later calls. | env |
| 38 | # Dotted ``Settings`` attribute a persisted value is applied to at startup (restart-required fields). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | settings_path: Optional[str] = None | Assignment / annotation | Updates settings_path from None. | Evaluated in FieldSpec; state changes may affect later calls. | settings_path |
| 40 | units: Optional[str] = None | Assignment / annotation | Updates units from None. | Evaluated in FieldSpec; state changes may affect later calls. | units |
| 41 | editable: bool = False | Assignment / annotation | Updates editable from False. | Evaluated in FieldSpec; state changes may affect later calls. | editable |
| 42 | # False = applied live through a hook; True = takes effect at the next start. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | restart_required: bool = True | Assignment / annotation | Updates restart_required from True. | Evaluated in FieldSpec; state changes may affect later calls. | restart_required |
| 44 | sensitive: bool = False | Assignment / annotation | Updates sensitive from False. | Evaluated in FieldSpec; state changes may affect later calls. | sensitive |
| 45 | enum_values: tuple[str, ...] = () | Assignment / annotation | Updates enum_values from (). | Evaluated in FieldSpec; state changes may affect later calls. | enum_values |
| 46 | minimum: Optional[float] = None | Assignment / annotation | Updates minimum from None. | Evaluated in FieldSpec; state changes may affect later calls. | minimum |
| 47 | maximum: Optional[float] = None | Assignment / annotation | Updates maximum from None. | Evaluated in FieldSpec; state changes may affect later calls. | maximum |
| 48 | pattern: Optional[str] = None | Assignment / annotation | Updates pattern from None. | Evaluated in FieldSpec; state changes may affect later calls. | pattern |
| 49 | read_only_reason: str = "" | Assignment / annotation | Updates read_only_reason from ''. | Evaluated in FieldSpec; state changes may affect later calls. | read_only_reason |
| 50 | check: Optional[CrossCheck] = None | Assignment / annotation | Updates check from None. | Evaluated in FieldSpec; state changes may affect later calls. | check |
| 51 | tags: tuple[str, ...] = field(default=()) | Assignment / annotation | Updates tags from field(default=()). | Evaluated in FieldSpec; state changes may affect later calls. | tags |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in FieldSpec; effects depend on adjacent lines. | Enclosing construct |
| 54 | def persistable(self) -&gt; bool: | Function definition | Binds persistable with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | persistable |
| 55 | return self.editable | Return | Exits with self.editable. | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def validate(spec: FieldSpec, value: Any) -&gt; tuple[Any, Optional[str]]: | Function definition | Binds validate with arguments spec: FieldSpec, value: Any . | Defines the callable during module or class initialization; body runs on invocation. | validate |
| 59 | """``(value, None)`` when valid (ints accepted for floats), else ``(None, reason)``. Never coerces strings.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 60 | t = spec.type | Assignment / annotation | Updates t from spec.type. | Evaluated in validate; state changes may affect later calls. | t |
| 61 | if t == "bool": | Conditional | Checks t == 'bool'. | Only the matching branch executes in validate. | Branch body |
| 62 | if not isinstance(value, bool): | Conditional | Checks not isinstance(value, bool). | Only the matching branch executes in validate. | Branch body |
| 63 | return None, "must be true or false" | Return | Exits with (None, 'must be true or false'). | Control and any result return to the caller. | Caller |
| 64 | elif t == "int": | Conditional | Checks t == 'int'. | Only the matching branch executes in validate. | Branch body |
| 65 | if isinstance(value, bool) or not isinstance(value, int): | Conditional | Checks isinstance(value, bool) or not isinstance(value, int). | Only the matching branch executes in validate. | Branch body |
| 66 | return None, "must be an integer" | Return | Exits with (None, 'must be an integer'). | Control and any result return to the caller. | Caller |
| 67 | elif t == "float": | Conditional | Checks t == 'float'. | Only the matching branch executes in validate. | Branch body |
| 68 | if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value): | Conditional | Checks isinstance(value, bool) or not isinstance(value, (int, float)) or (not math.isfinite(value)). | Only the matching branch executes in validate. | Branch body |
| 69 | return None, "must be a finite number" | Return | Exits with (None, 'must be a finite number'). | Control and any result return to the caller. | Caller |
| 70 | value = float(value) | Assignment / annotation | Updates value from float(value). | Evaluated in validate; state changes may affect later calls. | value |
| 71 | elif t in ("str", "enum", "path"): | Conditional | Checks t in ('str', 'enum', 'path'). | Only the matching branch executes in validate. | Branch body |
| 72 | if not isinstance(value, str) or len(value) &gt; MAX_TEXT: | Conditional | Checks not isinstance(value, str) or len(value) &gt; MAX_TEXT. | Only the matching branch executes in validate. | Branch body |
| 73 | return None, f"must be text of at most {MAX_TEXT} characters" | Return | Exits with (None, f'must be text of at most {MAX_TEXT} characters'). | Control and any result return to the caller. | Caller |
| 74 | if t == "enum" and value not in spec.enum_values: | Conditional | Checks t == 'enum' and value not in spec.enum_values. | Only the matching branch executes in validate. | Branch body |
| 75 | return None, f"must be one of {list(spec.enum_values)}" | Return | Exits with (None, f'must be one of {list(spec.enum_values)}'). | Control and any result return to the caller. | Caller |
| 76 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in validate; effects depend on adjacent lines. | Enclosing construct |
| 77 | return None, f"unsupported type {t}" | Return | Exits with (None, f'unsupported type {t}'). | Control and any result return to the caller. | Caller |
| 78 | if t in ("int", "float"): | Conditional | Checks t in ('int', 'float'). | Only the matching branch executes in validate. | Branch body |
| 79 | if spec.minimum is not None and value &lt; spec.minimum: | Conditional | Checks spec.minimum is not None and value &lt; spec.minimum. | Only the matching branch executes in validate. | Branch body |
| 80 | return None, f"must be at least {spec.minimum}" | Return | Exits with (None, f'must be at least {spec.minimum}'). | Control and any result return to the caller. | Caller |
| 81 | if spec.maximum is not None and value &gt; spec.maximum: | Conditional | Checks spec.maximum is not None and value &gt; spec.maximum. | Only the matching branch executes in validate. | Branch body |
| 82 | return None, f"must be at most {spec.maximum}" | Return | Exits with (None, f'must be at most {spec.maximum}'). | Control and any result return to the caller. | Caller |
| 83 | if spec.pattern is not None and isinstance(value, str) and not re.fullmatch(spec.pattern, value): | Conditional | Checks spec.pattern is not None and isinstance(value, str) and (not re.fullmatch(spec.pattern, value)). | Only the matching branch executes in validate. | Branch body |
| 84 | return None, f"must match {spec.pattern}" | Return | Exits with (None, f'must match {spec.pattern}'). | Control and any result return to the caller. | Caller |
| 85 | return value, None | Return | Exits with (value, None). | Control and any result return to the caller. | Caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def _ro(reason: str) -&gt; dict[str, Any]: | Function definition | Binds _ro with arguments reason: str . | Defines the callable during module or class initialization; body runs on invocation. | _ro |
| 89 | return {"read_only_reason": reason} | Return | Exits with {'read_only_reason': reason}. | Control and any result return to the caller. | Caller |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | LOCAL_ONLY = "The dashboard binds loopback only, by design" | Assignment / annotation | Updates LOCAL_ONLY from 'The dashboard binds loopback only, by design'. | Evaluated in module / file scope; state changes may affect later calls. | LOCAL_ONLY |
| 93 | ENV_OWNED = "Set by its environment variable when the backend starts" | Assignment / annotation | Updates ENV_OWNED from 'Set by its environment variable when the backend starts'. | Evaluated in module / file scope; state changes may affect later calls. | ENV_OWNED |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def dashboard_specs() -&gt; list[FieldSpec]: | Function definition | Binds dashboard_specs with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | dashboard_specs |
| 97 | """Generic dashboard settings and the common policy values shared by every robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 98 | return [ | Return | Exits with [FieldSpec('dashboard.version', 'dashboard', 'Dashboard version', 'str', lambda s: __version__, __version__, **_ro('A fact of the installed code…. | Control and any result return to the caller. | Caller |
| 99 | FieldSpec("dashboard.version", "dashboard", "Dashboard version", "str", lambda s: __version__, __version__, | Function or method call | Applies FieldSpec to 'dashboard.version', 'dashboard', 'Dashboard version', 'str', lambda s: __version__, __version__. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 100 | **_ro("A fact of the installed code")), | Function or method call | Applies _ro to 'A fact of the installed code'. | Runs when dashboard_specs reaches the expression. | _ro |
| 101 | FieldSpec("dashboard.host", "dashboard", "Listen address", "str", lambda s: s.host, "127.0.0.1", **_ro(LOCAL_ONLY)), | Function or method call | Applies FieldSpec to 'dashboard.host', 'dashboard', 'Listen address', 'str', lambda s: s.host, '127.0.0.1'. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 102 | FieldSpec("dashboard.port", "dashboard", "Listen port", "int", lambda s: s.port, 8000, env="DASHBOARD_PORT", | Function or method call | Applies FieldSpec to 'dashboard.port', 'dashboard', 'Listen port', 'int', lambda s: s.port, 8000. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 103 | **_ro("Chosen by the start script (DASHBOARD_PORT)")), | Function or method call | Applies _ro to 'Chosen by the start script (DASHBOARD_PORT)'. | Runs when dashboard_specs reaches the expression. | _ro |
| 104 | FieldSpec("dashboard.mock_mode", "dashboard", "Mock mode", "bool", lambda s: s.mock_mode, True, env="DASHBOARD_MOCK_MODE", | Function or method call | Applies FieldSpec to 'dashboard.mock_mode', 'dashboard', 'Mock mode', 'bool', lambda s: s.mock_mode, True. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 105 | settings_path="mock_mode", editable=True, | Statement / continuation | Contributes settings_path="mock_mode", editable=True, to the surrounding expression, declaration or configuration. | Interpreted in dashboard_specs; effects depend on adjacent lines. | Enclosing construct |
| 106 | description="Simulated robot data instead of ROS 2 (labelled MOCK everywhere)"), | Statement / continuation | Contributes description="Simulated robot data instead of ROS 2 (labelled MOCK everywhere)"), to the surrounding expression, declaration or configuration. | Interpreted in dashboard_specs; effects depend on adjacent lines. | Enclosing construct |
| 107 | FieldSpec("dashboard.mock_scenario", "dashboard", "Mock scenario", "enum", lambda s: s.mock_scenario, "demo", | Function or method call | Applies FieldSpec to 'dashboard.mock_scenario', 'dashboard', 'Mock scenario', 'enum', lambda s: s.mock_scenario, 'demo'. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 108 | env="DASHBOARD_MOCK_SCENARIO", settings_path="mock_scenario", editable=True, enum_values=("demo", "idle")), | Statement / continuation | Contributes env="DASHBOARD_MOCK_SCENARIO", settings_path="mock_scenario", editable=True, enum_values=("demo", "idle")), to the surrounding expression, declaration or configuration. | Interpreted in dashboard_specs; effects depend on adjacent lines. | Enclosing construct |
| 109 | FieldSpec("dashboard.telemetry_hz", "dashboard", "Telemetry rate", "float", lambda s: s.telemetry_hz, 5.0, | Function or method call | Applies FieldSpec to 'dashboard.telemetry_hz', 'dashboard', 'Telemetry rate', 'float', lambda s: s.telemetry_hz, 5.0. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 110 | env="DASHBOARD_TELEMETRY_HZ", settings_path="telemetry_hz", units="Hz", editable=True, restart_required=False, | Statement / continuation | Contributes env="DASHBOARD_TELEMETRY_HZ", settings_path="telemetry_hz", units="Hz", editable=True, restart_required=False, to the surrounding expression, declaration or configuration. | Interpreted in dashboard_specs; effects depend on adjacent lines. | Enclosing construct |
| 111 | minimum=0.5, maximum=20.0, description="WebSocket snapshot rate (applied live)"), | Statement / continuation | Contributes minimum=0.5, maximum=20.0, description="WebSocket snapshot rate (applied live)"), to the surrounding expression, declaration or configuration. | Interpreted in dashboard_specs; effects depend on adjacent lines. | Enclosing construct |
| 112 | FieldSpec("dashboard.log_buffer_size", "dashboard", "Log buffer", "int", lambda s: s.log_buffer_size, 2000, | Function or method call | Applies FieldSpec to 'dashboard.log_buffer_size', 'dashboard', 'Log buffer', 'int', lambda s: s.log_buffer_size, 2000. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 113 | env="DASHBOARD_LOG_BUFFER", settings_path="log_buffer_size", units="entries", editable=True, | Statement / continuation | Contributes env="DASHBOARD_LOG_BUFFER", settings_path="log_buffer_size", units="entries", editable=True, to the surrounding expression, declaration or configuration. | Interpreted in dashboard_specs; effects depend on adjacent lines. | Enclosing construct |
| 114 | minimum=100, maximum=100_000, description="In-memory log entries kept (lost on restart)"), | Statement / continuation | Contributes minimum=100, maximum=100_000, description="In-memory log entries kept (lost on restart)"), to the surrounding expression, declaration or configuration. | Interpreted in dashboard_specs; effects depend on adjacent lines. | Enclosing construct |
| 115 | FieldSpec("dashboard.data_dir", "dashboard", "Data directory", "path", lambda s: s.data_dir or "", "", | Function or method call | Applies FieldSpec to 'dashboard.data_dir', 'dashboard', 'Data directory', 'path', lambda s: s.data_dir or '', ''. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 116 | env="DASHBOARD_DATA_DIR", description="Dashboard-owned replay and configuration files", | Statement / continuation | Contributes env="DASHBOARD_DATA_DIR", description="Dashboard-owned replay and configuration files", to the surrounding expression, declaration or configuration. | Interpreted in dashboard_specs; effects depend on adjacent lines. | Enclosing construct |
| 117 | **_ro("Where configuration is persisted: environment only")), | Function or method call | Applies _ro to 'Where configuration is persisted: environment only'. | Runs when dashboard_specs reaches the expression. | _ro |
| 118 | FieldSpec("common.local_only", "common", "Local only", "bool", lambda s: True, True, **_ro(LOCAL_ONLY)), | Function or method call | Applies FieldSpec to 'common.local_only', 'common', 'Local only', 'bool', lambda s: True, True. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 119 | FieldSpec("common.log_query_limit", "common", "Log query limit", "int", lambda s: 2000, 2000, units="entries", | Function or method call | Applies FieldSpec to 'common.log_query_limit', 'common', 'Log query limit', 'int', lambda s: 2000, 2000. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 120 | **_ro("A bound of the log API")), | Function or method call | Applies _ro to 'A bound of the log API'. | Runs when dashboard_specs reaches the expression. | _ro |
| 121 | FieldSpec("common.replay_import_limit", "common", "Replay import limit", "int", lambda s: 8 * 1024 * 1024, | Function or method call | Applies FieldSpec to 'common.replay_import_limit', 'common', 'Replay import limit', 'int', lambda s: 8 * 1024 * 1024, 8 * 1024 * 1024. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 122 | 8 * 1024 * 1024, units="bytes", **_ro("A bound of the replay import")), | Function or method call | Applies _ro to 'A bound of the replay import'. | Runs when dashboard_specs reaches the expression. | _ro |
| 123 | FieldSpec("common.ai_planner", "common", "AI planner", "str", lambda s: "mock", "mock", | Function or method call | Applies FieldSpec to 'common.ai_planner', 'common', 'AI planner', 'str', lambda s: 'mock', 'mock'. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 124 | **_ro("No language-model planner is integrated (deterministic mock only)")), | Function or method call | Applies _ro to 'No language-model planner is integrated (deterministic mock only)'. | Runs when dashboard_specs reaches the expression. | _ro |
| 125 | FieldSpec("common.command_target", "common", "Command target", "str", lambda s: "explicit robot id", "explicit robot id", | Function or method call | Applies FieldSpec to 'common.command_target', 'common', 'Command target', 'str', lambda s: 'explicit robot id', 'explicit robot id'. | Runs when dashboard_specs reaches the expression. | FieldSpec |
| 126 | **_ro("Commands always name their robot; 'active' is for reads only")), | Function or method call | Applies _ro to "Commands always name their robot; 'active' is for reads only". | Runs when dashboard_specs reaches the expression. | _ro |
| 127 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6684f8f072a5e0"></a>

#### 10.255 Booster_T2/dashboard/backend/app/config/settings.py

- Package and format — · python · dashboard Python service. 185 lines.
- Role Dashboard backend settings..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/config/__init__.py](#f-fa01e10295ae42), [Booster_T2/dashboard/backend/app/config/schema.py](#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/config.py](part_038.md#f-84ec4e0967b45c), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py](part_039.md#f-e8f80e038c4c94), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/status_bridge.py](part_039.md#f-5755d45554d367), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py](part_039.md#f-99219b48a5c7d4), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](part_045.md#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_booster_sdk_motion_wiring.py](part_045.md#f-1eac67a6508c79), [Booster_T2/dashboard/backend/tests/test_command_target_guard.py](part_045.md#f-14d35e15cdc0cb), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_config.py](part_046.md#f-30e2ceb74c04ad), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb), [Booster_T2/dashboard/backend/tests/test_identity_contract.py](part_046.md#f-3b52bfb50b4310), [Booster_T2/dashboard/backend/tests/test_local_only.py](part_046.md#f-ac3c5e4f36ed79), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_mock_core.py](part_047.md#f-ad20a077f638cc), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9), [Booster_T2/dashboard/backend/tests/test_robot_identity.py](part_048.md#f-ec6fc19ba8f277), [Booster_T2/dashboard/backend/tests/test_robot_selection.py](part_048.md#f-969482375dd55e), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_ros_domain.py](part_048.md#f-c5fe4084b67e10), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_status_derivation.py](part_049.md#f-0601d0ba98edf7), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4).
- Definitions _env_bool L19, _env_int L26, _env_float L37, TopicNames L49, RobotTopicNames L61, LocomotionLimits L80, TeleopDefaults L95, Settings L102, load_settings L155, get_settings L184, mode L151.

**Original source with line numbers**

```python
    1  """Dashboard backend settings.
    2  
    3  All settings come from environment variables (prefix ``DASHBOARD_``) so the
    4  same code runs on a laptop in mock mode and on the robot workstation against
    5  ROS 2 without edits.
    6  
    7  Settings are display/plumbing configuration only. Nothing here can enable
    8  physical execution: execution authority lives in the C++ core / ROS 2 layer.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import os
   14  from dataclasses import dataclass, field
   15  from functools import lru_cache
   16  from typing import Optional
   17  
   18  
   19  def _env_bool(name: str, default: bool) -> bool:
   20      raw = os.environ.get(name)
   21      if raw is None:
   22          return default
   23      return raw.strip().lower() in {"1", "true", "yes", "on"}
   24  
   25  
   26  def _env_int(name: str, default: int, minimum: int, maximum: int) -> int:
   27      raw = os.environ.get(name)
   28      if raw is None:
   29          return default
   30      try:
   31          value = int(raw)
   32      except ValueError:
   33          return default
   34      return max(minimum, min(maximum, value))
   35  
   36  
   37  def _env_float(name: str, default: float, minimum: float, maximum: float) -> float:
   38      raw = os.environ.get(name)
   39      if raw is None:
   40          return default
   41      try:
   42          value = float(raw)
   43      except ValueError:
   44          return default
   45      return max(minimum, min(maximum, value))
   46  
   47  
   48  @dataclass(frozen=True)
   49  class TopicNames:
   50      """ROS 2 topic names published/consumed by booster_t2_ros_bridge."""
   51  
   52      bridge_status: str = "/booster_t2/bridge/status"
   53      bridge_capabilities: str = "/booster_t2/bridge/capabilities"
   54      teleop_status: str = "/booster_t2/teleop/status"
   55      teleop_cmd_vel: str = "/booster_t2/teleop/cmd_vel"
   56      teleop_deadman: str = "/booster_t2/teleop/deadman"
   57      teleop_execute_enable: str = "/booster_t2/teleop/execute_enable"
   58  
   59  
   60  @dataclass(frozen=True)
   61  class RobotTopicNames:
   62      """Topics published by the robot itself (Booster SDK DDS, rt/<name>).
   63  
   64      Types come from booster_interface (ros2_ws/src/booster_ros2_interface).
   65      Read-only: the dashboard never subscribes to or publishes LowCmd.
   66      """
   67  
   68      low_state: str = "/low_state"
   69      robot_states: str = "/robot_states"
   70      odometer: str = "/odometer_state"
   71      fall_down: str = "/fall_down"
   72      # AI service subtitles (ASR + robot replies); published only while it runs.
   73      ai_subtitle: str = "/ai_subtitle"
   74      # Battery (sensor_msgs/BatteryState): the SDK's rt/battery_state, republished by
   75      # booster_t2_actions_node (booster_t2_ros_bridge); booster_interface has no battery type.
   76      battery: str = "/booster_t2/battery_state"
   77  
   78  
   79  @dataclass(frozen=True)
   80  class LocomotionLimits:
   81      """Mirror of the ROS teleop core limits (docs/section35/SECTION35.md).
   82  
   83      Used for input validation and display. The ROS teleop core remains the
   84      authority; these values never widen what the core accepts.
   85      """
   86  
   87      # Raised 2026-10-02 from 0.25 / 0.25 / 0.50 (kept in sync with
   88      # RosTeleopCore::kMaxV* and the C++ core validators).
   89      vx_max: float = 2.0
   90      vy_max: float = 0.50
   91      vyaw_max: float = 1.00
   92  
   93  
   94  @dataclass(frozen=True)
   95  class TeleopDefaults:
   96      vx: float = 0.80
   97      vy: float = 0.30
   98      vyaw: float = 0.50
   99  
  100  
  101  @dataclass(frozen=True)
  102  class Settings:
  103      mock_mode: bool = True
  104      # "demo" scripts a fake operator so every UI state can be exercised;
  105      # "idle" publishes mock status with no simulated operator input.
  106      mock_scenario: str = "demo"
  107      # The dashboard is local-only: the backend always binds loopback.
  108      host: str = "127.0.0.1"
  109      port: int = 8000
  110      telemetry_hz: float = 5.0
  111      ros_domain_id: int = 0
  112      ros_namespace: str = ""
  113      # Topic stale thresholds. The bridge publishes every 500 ms and the teleop
  114      # node every 100 ms, so these allow several missed messages.
  115      bridge_stale_ms: int = 2000
  116      capabilities_stale_ms: int = 2000
  117      teleop_stale_ms: int = 1000
  118      # Teleop core watchdog (display only, the ROS node owns the real value).
  119      teleop_watchdog_ms: int = 500
  120      # The backend republishes deadman=false if the UI stops refreshing a held
  121      # deadman within this lease. This is link hygiene, not a safety system.
  122      deadman_lease_ms: int = 1000
  123      log_buffer_size: int = 2000
  124      topics: TopicNames = field(default_factory=TopicNames)
  125      robot_topics: RobotTopicNames = field(default_factory=RobotTopicNames)
  126      # Camera image topics shown on the Teleop page. Empty = discover every sensor_msgs
  127      # Image / CompressedImage topic on the ROS 2 graph (head, waist, colour, depth);
  128      # otherwise only these topics (comma separated, DASHBOARD_CAMERA_TOPICS).
  129      camera_topics: tuple[str, ...] = ()
  130      # Robot topic thresholds. Publish rates are not documented, so these are
  131      # configurable; fall_down may be event-driven and is never marked stale.
  132      robot_stale_ms: int = 1000
  133      robot_states_stale_ms: int = 3000
  134      # The SDK's battery publish rate is not documented: allow a slow publisher.
  135      battery_stale_ms: int = 5000
  136      # Robot messages are summarised at most this often (low_state can be ~500 Hz).
  137      robot_summary_hz: float = 10.0
  138      limits: LocomotionLimits = field(default_factory=LocomotionLimits)
  139      teleop_defaults: TeleopDefaults = field(default_factory=TeleopDefaults)
  140      # Dashboard-owned data directory (Stage 29: replay/; outside every robot project). None = none
  141      # (tests): no dashboard replay root, nothing written.
  142      data_dir: Optional[str] = None
  143      # Dual-robot mock mode: host a simulated Unitree R1 next to the Booster mock feed
  144      # (``DASHBOARD_UNITREE_R1_MOCK``, on by default when started from the environment; mock mode only).
  145      unitree_r1_mock: bool = False
  146      # Sensors page Compute: sample the dashboard computer's own CPU / memory / GPU load
  147      # (``DASHBOARD_HOST_STATS``, on when started from the environment; tests opt in).
  148      host_stats: bool = False
  149  
  150      @property
  151      def mode(self) -> str:
  152          return "MOCK" if self.mock_mode else "ROS"
  153  
  154  
  155  def load_settings() -> Settings:
  156      scenario = os.environ.get("DASHBOARD_MOCK_SCENARIO", "demo").strip().lower()
  157      return Settings(
  158          mock_mode=_env_bool("DASHBOARD_MOCK_MODE", True),
  159          mock_scenario=scenario if scenario in {"demo", "idle"} else "demo",
  160          port=_env_int("DASHBOARD_PORT", 8000, 1, 65535),
  161          telemetry_hz=_env_float("DASHBOARD_TELEMETRY_HZ", 5.0, 0.5, 20.0),
  162          ros_domain_id=_env_int("ROS_DOMAIN_ID", 0, 0, 232),
  163          ros_namespace=os.environ.get("DASHBOARD_ROS_NAMESPACE", ""),
  164          log_buffer_size=_env_int("DASHBOARD_LOG_BUFFER", 2000, 100, 100_000),
  165          robot_topics=RobotTopicNames(
  166              low_state=os.environ.get("DASHBOARD_ROBOT_LOW_STATE_TOPIC", "/low_state"),
  167              robot_states=os.environ.get("DASHBOARD_ROBOT_STATES_TOPIC", "/robot_states"),
  168              odometer=os.environ.get("DASHBOARD_ROBOT_ODOMETER_TOPIC", "/odometer_state"),
  169              fall_down=os.environ.get("DASHBOARD_ROBOT_FALL_DOWN_TOPIC", "/fall_down"),
  170              ai_subtitle=os.environ.get("DASHBOARD_ROBOT_AI_SUBTITLE_TOPIC", "/ai_subtitle"),
  171              battery=os.environ.get("DASHBOARD_ROBOT_BATTERY_TOPIC", "/booster_t2/battery_state"),
  172          ),
  173          camera_topics=tuple(t.strip() for t in os.environ.get("DASHBOARD_CAMERA_TOPICS", "").split(",") if t.strip()),
  174          robot_stale_ms=_env_int("DASHBOARD_ROBOT_STALE_MS", 1000, 100, 60_000),
  175          robot_states_stale_ms=_env_int("DASHBOARD_ROBOT_STATES_STALE_MS", 3000, 100, 60_000),
  176          battery_stale_ms=_env_int("DASHBOARD_ROBOT_BATTERY_STALE_MS", 5000, 100, 600_000),
  177          unitree_r1_mock=_env_bool("DASHBOARD_UNITREE_R1_MOCK", True),
  178          host_stats=_env_bool("DASHBOARD_HOST_STATS", True),
  179          data_dir=os.environ.get("DASHBOARD_DATA_DIR") or os.path.join(os.path.expanduser("~"), ".local", "share", "robot_dashboard"),
  180      )
  181  
  182  
  183  @lru_cache(maxsize=1)
  184  def get_settings() -> Settings:
  185      return load_settings()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Dashboard backend settings. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | All settings come from environment variables (prefix ``DASHBOARD_``) so the | Statement / continuation | Contributes All settings come from environment variables (prefix ``DASHBOARD_``) so the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | same code runs on a laptop in mock mode and on the robot workstation against | Statement / continuation | Contributes same code runs on a laptop in mock mode and on the robot workstation against to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ROS 2 without edits. | Statement / continuation | Contributes ROS 2 without edits. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Settings are display/plumbing configuration only. Nothing here can enable | Statement / continuation | Contributes Settings are display/plumbing configuration only. Nothing here can enable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | physical execution: execution authority lives in the C++ core / ROS 2 layer. | Statement / continuation | Contributes physical execution: execution authority lives in the C++ core / ROS 2 layer. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from functools import lru_cache | Python import | from functools import lru_cache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def _env_bool(name: str, default: bool) -&gt; bool: | Function definition | Binds _env_bool with arguments name: str, default: bool . | Defines the callable during module or class initialization; body runs on invocation. | _env_bool |
| 20 | raw = os.environ.get(name) | Assignment / annotation | Updates raw from os.environ.get(name). | Evaluated in _env_bool; state changes may affect later calls. | raw |
| 21 | if raw is None: | Conditional | Checks raw is None. | Only the matching branch executes in _env_bool. | Branch body |
| 22 | return default | Return | Exits with default. | Control and any result return to the caller. | Caller |
| 23 | return raw.strip().lower() in {"1", "true", "yes", "on"} | Return | Exits with raw.strip().lower() in {'1', 'true', 'yes', 'on'}. | Control and any result return to the caller. | Caller |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def _env_int(name: str, default: int, minimum: int, maximum: int) -&gt; int: | Function definition | Binds _env_int with arguments name: str, default: int, minimum: int, maximum: int . | Defines the callable during module or class initialization; body runs on invocation. | _env_int |
| 27 | raw = os.environ.get(name) | Assignment / annotation | Updates raw from os.environ.get(name). | Evaluated in _env_int; state changes may affect later calls. | raw |
| 28 | if raw is None: | Conditional | Checks raw is None. | Only the matching branch executes in _env_int. | Branch body |
| 29 | return default | Return | Exits with default. | Control and any result return to the caller. | Caller |
| 30 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _env_int; effects depend on adjacent lines. | Enclosing construct |
| 31 | value = int(raw) | Assignment / annotation | Updates value from int(raw). | Evaluated in _env_int; state changes may affect later calls. | value |
| 32 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in _env_int; effects depend on adjacent lines. | Enclosing construct |
| 33 | return default | Return | Exits with default. | Control and any result return to the caller. | Caller |
| 34 | return max(minimum, min(maximum, value)) | Return | Exits with max(minimum, min(maximum, value)). | Control and any result return to the caller. | Caller |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def _env_float(name: str, default: float, minimum: float, maximum: float) -&gt; float: | Function definition | Binds _env_float with arguments name: str, default: float, minimum: float, maximum: float . | Defines the callable during module or class initialization; body runs on invocation. | _env_float |
| 38 | raw = os.environ.get(name) | Assignment / annotation | Updates raw from os.environ.get(name). | Evaluated in _env_float; state changes may affect later calls. | raw |
| 39 | if raw is None: | Conditional | Checks raw is None. | Only the matching branch executes in _env_float. | Branch body |
| 40 | return default | Return | Exits with default. | Control and any result return to the caller. | Caller |
| 41 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _env_float; effects depend on adjacent lines. | Enclosing construct |
| 42 | value = float(raw) | Assignment / annotation | Updates value from float(raw). | Evaluated in _env_float; state changes may affect later calls. | value |
| 43 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in _env_float; effects depend on adjacent lines. | Enclosing construct |
| 44 | return default | Return | Exits with default. | Control and any result return to the caller. | Caller |
| 45 | return max(minimum, min(maximum, value)) | Return | Exits with max(minimum, min(maximum, value)). | Control and any result return to the caller. | Caller |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 49 | class TopicNames: | Class definition | Binds TopicNames with bases object. | Class body is evaluated when the definition is reached. | TopicNames |
| 50 | """ROS 2 topic names published/consumed by booster_t2_ros_bridge.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | bridge_status: str = "/booster_t2/bridge/status" | Assignment / annotation | Updates bridge_status from '/booster_t2/bridge/status'. | Evaluated in TopicNames; state changes may affect later calls. | bridge_status |
| 53 | bridge_capabilities: str = "/booster_t2/bridge/capabilities" | Assignment / annotation | Updates bridge_capabilities from '/booster_t2/bridge/capabilities'. | Evaluated in TopicNames; state changes may affect later calls. | bridge_capabilities |
| 54 | teleop_status: str = "/booster_t2/teleop/status" | Assignment / annotation | Updates teleop_status from '/booster_t2/teleop/status'. | Evaluated in TopicNames; state changes may affect later calls. | teleop_status |
| 55 | teleop_cmd_vel: str = "/booster_t2/teleop/cmd_vel" | Assignment / annotation | Updates teleop_cmd_vel from '/booster_t2/teleop/cmd_vel'. | Evaluated in TopicNames; state changes may affect later calls. | teleop_cmd_vel |
| 56 | teleop_deadman: str = "/booster_t2/teleop/deadman" | Assignment / annotation | Updates teleop_deadman from '/booster_t2/teleop/deadman'. | Evaluated in TopicNames; state changes may affect later calls. | teleop_deadman |
| 57 | teleop_execute_enable: str = "/booster_t2/teleop/execute_enable" | Assignment / annotation | Updates teleop_execute_enable from '/booster_t2/teleop/execute_enable'. | Evaluated in TopicNames; state changes may affect later calls. | teleop_execute_enable |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 61 | class RobotTopicNames: | Class definition | Binds RobotTopicNames with bases object. | Class body is evaluated when the definition is reached. | RobotTopicNames |
| 62 | """Topics published by the robot itself (Booster SDK DDS, rt/&lt;name&gt;). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | Types come from booster_interface (ros2_ws/src/booster_ros2_interface). | Statement / continuation | Contributes Types come from booster_interface (ros2_ws/src/booster_ros2_interface). to the surrounding expression, declaration or configuration. | Interpreted in RobotTopicNames; effects depend on adjacent lines. | Enclosing construct |
| 65 | Read-only: the dashboard never subscribes to or publishes LowCmd. | Statement / continuation | Contributes Read-only: the dashboard never subscribes to or publishes LowCmd. to the surrounding expression, declaration or configuration. | Interpreted in RobotTopicNames; effects depend on adjacent lines. | Enclosing construct |
| 66 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotTopicNames; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | low_state: str = "/low_state" | Assignment / annotation | Updates low_state from '/low_state'. | Evaluated in RobotTopicNames; state changes may affect later calls. | low_state |
| 69 | robot_states: str = "/robot_states" | Assignment / annotation | Updates robot_states from '/robot_states'. | Evaluated in RobotTopicNames; state changes may affect later calls. | robot_states |
| 70 | odometer: str = "/odometer_state" | Assignment / annotation | Updates odometer from '/odometer_state'. | Evaluated in RobotTopicNames; state changes may affect later calls. | odometer |
| 71 | fall_down: str = "/fall_down" | Assignment / annotation | Updates fall_down from '/fall_down'. | Evaluated in RobotTopicNames; state changes may affect later calls. | fall_down |
| 72 | # AI service subtitles (ASR + robot replies); published only while it runs. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | ai_subtitle: str = "/ai_subtitle" | Assignment / annotation | Updates ai_subtitle from '/ai_subtitle'. | Evaluated in RobotTopicNames; state changes may affect later calls. | ai_subtitle |
| 74 | # Battery (sensor_msgs/BatteryState): the SDK's rt/battery_state, republished by | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | # booster_t2_actions_node (booster_t2_ros_bridge); booster_interface has no battery type. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | battery: str = "/booster_t2/battery_state" | Assignment / annotation | Updates battery from '/booster_t2/battery_state'. | Evaluated in RobotTopicNames; state changes may affect later calls. | battery |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 80 | class LocomotionLimits: | Class definition | Binds LocomotionLimits with bases object. | Class body is evaluated when the definition is reached. | LocomotionLimits |
| 81 | """Mirror of the ROS teleop core limits (docs/section35/SECTION35.md). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | Used for input validation and display. The ROS teleop core remains the | Statement / continuation | Contributes Used for input validation and display. The ROS teleop core remains the to the surrounding expression, declaration or configuration. | Interpreted in LocomotionLimits; effects depend on adjacent lines. | Enclosing construct |
| 84 | authority; these values never widen what the core accepts. | Statement / continuation | Contributes authority; these values never widen what the core accepts. to the surrounding expression, declaration or configuration. | Interpreted in LocomotionLimits; effects depend on adjacent lines. | Enclosing construct |
| 85 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in LocomotionLimits; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | # Raised 2026-10-02 from 0.25 / 0.25 / 0.50 (kept in sync with | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | # RosTeleopCore::kMaxV* and the C++ core validators). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | vx_max: float = 2.0 | Assignment / annotation | Updates vx_max from 2.0. | Evaluated in LocomotionLimits; state changes may affect later calls. | vx_max |
| 90 | vy_max: float = 0.50 | Assignment / annotation | Updates vy_max from 0.5. | Evaluated in LocomotionLimits; state changes may affect later calls. | vy_max |
| 91 | vyaw_max: float = 1.00 | Assignment / annotation | Updates vyaw_max from 1.0. | Evaluated in LocomotionLimits; state changes may affect later calls. | vyaw_max |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 95 | class TeleopDefaults: | Class definition | Binds TeleopDefaults with bases object. | Class body is evaluated when the definition is reached. | TeleopDefaults |
| 96 | vx: float = 0.80 | Assignment / annotation | Updates vx from 0.8. | Evaluated in TeleopDefaults; state changes may affect later calls. | vx |
| 97 | vy: float = 0.30 | Assignment / annotation | Updates vy from 0.3. | Evaluated in TeleopDefaults; state changes may affect later calls. | vy |
| 98 | vyaw: float = 0.50 | Assignment / annotation | Updates vyaw from 0.5. | Evaluated in TeleopDefaults; state changes may affect later calls. | vyaw |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 102 | class Settings: | Class definition | Binds Settings with bases object. | Class body is evaluated when the definition is reached. | Settings |
| 103 | mock_mode: bool = True | Assignment / annotation | Updates mock_mode from True. | Evaluated in Settings; state changes may affect later calls. | mock_mode |
| 104 | # "demo" scripts a fake operator so every UI state can be exercised; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | # "idle" publishes mock status with no simulated operator input. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | mock_scenario: str = "demo" | Assignment / annotation | Updates mock_scenario from 'demo'. | Evaluated in Settings; state changes may affect later calls. | mock_scenario |
| 107 | # The dashboard is local-only: the backend always binds loopback. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | host: str = "127.0.0.1" | Assignment / annotation | Updates host from '127.0.0.1'. | Evaluated in Settings; state changes may affect later calls. | host |
| 109 | port: int = 8000 | Assignment / annotation | Updates port from 8000. | Evaluated in Settings; state changes may affect later calls. | port |
| 110 | telemetry_hz: float = 5.0 | Assignment / annotation | Updates telemetry_hz from 5.0. | Evaluated in Settings; state changes may affect later calls. | telemetry_hz |
| 111 | ros_domain_id: int = 0 | Assignment / annotation | Updates ros_domain_id from 0. | Evaluated in Settings; state changes may affect later calls. | ros_domain_id |
| 112 | ros_namespace: str = "" | Assignment / annotation | Updates ros_namespace from ''. | Evaluated in Settings; state changes may affect later calls. | ros_namespace |
| 113 | # Topic stale thresholds. The bridge publishes every 500 ms and the teleop | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | # node every 100 ms, so these allow several missed messages. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | bridge_stale_ms: int = 2000 | Assignment / annotation | Updates bridge_stale_ms from 2000. | Evaluated in Settings; state changes may affect later calls. | bridge_stale_ms |
| 116 | capabilities_stale_ms: int = 2000 | Assignment / annotation | Updates capabilities_stale_ms from 2000. | Evaluated in Settings; state changes may affect later calls. | capabilities_stale_ms |
| 117 | teleop_stale_ms: int = 1000 | Assignment / annotation | Updates teleop_stale_ms from 1000. | Evaluated in Settings; state changes may affect later calls. | teleop_stale_ms |
| 118 | # Teleop core watchdog (display only, the ROS node owns the real value). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | teleop_watchdog_ms: int = 500 | Assignment / annotation | Updates teleop_watchdog_ms from 500. | Evaluated in Settings; state changes may affect later calls. | teleop_watchdog_ms |
| 120 | # The backend republishes deadman=false if the UI stops refreshing a held | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | # deadman within this lease. This is link hygiene, not a safety system. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | deadman_lease_ms: int = 1000 | Assignment / annotation | Updates deadman_lease_ms from 1000. | Evaluated in Settings; state changes may affect later calls. | deadman_lease_ms |
| 123 | log_buffer_size: int = 2000 | Assignment / annotation | Updates log_buffer_size from 2000. | Evaluated in Settings; state changes may affect later calls. | log_buffer_size |
| 124 | topics: TopicNames = field(default_factory=TopicNames) | Assignment / annotation | Updates topics from field(default_factory=TopicNames). | Evaluated in Settings; state changes may affect later calls. | topics |
| 125 | robot_topics: RobotTopicNames = field(default_factory=RobotTopicNames) | Assignment / annotation | Updates robot_topics from field(default_factory=RobotTopicNames). | Evaluated in Settings; state changes may affect later calls. | robot_topics |
| 126 | # Camera image topics shown on the Teleop page. Empty = discover every sensor_msgs | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | # Image / CompressedImage topic on the ROS 2 graph (head, waist, colour, depth); | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 128 | # otherwise only these topics (comma separated, DASHBOARD_CAMERA_TOPICS). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 129 | camera_topics: tuple[str, ...] = () | Assignment / annotation | Updates camera_topics from (). | Evaluated in Settings; state changes may affect later calls. | camera_topics |
| 130 | # Robot topic thresholds. Publish rates are not documented, so these are | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 | # configurable; fall_down may be event-driven and is never marked stale. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | robot_stale_ms: int = 1000 | Assignment / annotation | Updates robot_stale_ms from 1000. | Evaluated in Settings; state changes may affect later calls. | robot_stale_ms |
| 133 | robot_states_stale_ms: int = 3000 | Assignment / annotation | Updates robot_states_stale_ms from 3000. | Evaluated in Settings; state changes may affect later calls. | robot_states_stale_ms |
| 134 | # The SDK's battery publish rate is not documented: allow a slow publisher. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | battery_stale_ms: int = 5000 | Assignment / annotation | Updates battery_stale_ms from 5000. | Evaluated in Settings; state changes may affect later calls. | battery_stale_ms |
| 136 | # Robot messages are summarised at most this often (low_state can be ~500 Hz). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | robot_summary_hz: float = 10.0 | Assignment / annotation | Updates robot_summary_hz from 10.0. | Evaluated in Settings; state changes may affect later calls. | robot_summary_hz |
| 138 | limits: LocomotionLimits = field(default_factory=LocomotionLimits) | Assignment / annotation | Updates limits from field(default_factory=LocomotionLimits). | Evaluated in Settings; state changes may affect later calls. | limits |
| 139 | teleop_defaults: TeleopDefaults = field(default_factory=TeleopDefaults) | Assignment / annotation | Updates teleop_defaults from field(default_factory=TeleopDefaults). | Evaluated in Settings; state changes may affect later calls. | teleop_defaults |
| 140 | # Dashboard-owned data directory (Stage 29: replay/; outside every robot project). None = none | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | # (tests): no dashboard replay root, nothing written. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | data_dir: Optional[str] = None | Assignment / annotation | Updates data_dir from None. | Evaluated in Settings; state changes may affect later calls. | data_dir |
| 143 | # Dual-robot mock mode: host a simulated Unitree R1 next to the Booster mock feed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | # (``DASHBOARD_UNITREE_R1_MOCK``, on by default when started from the environment; mock mode only). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 145 | unitree_r1_mock: bool = False | Assignment / annotation | Updates unitree_r1_mock from False. | Evaluated in Settings; state changes may affect later calls. | unitree_r1_mock |
| 146 | # Sensors page Compute: sample the dashboard computer's own CPU / memory / GPU load | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 | # (``DASHBOARD_HOST_STATS``, on when started from the environment; tests opt in). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | host_stats: bool = False | Assignment / annotation | Updates host_stats from False. | Evaluated in Settings; state changes may affect later calls. | host_stats |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in Settings; effects depend on adjacent lines. | Enclosing construct |
| 151 | def mode(self) -&gt; str: | Function definition | Binds mode with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | mode |
| 152 | return "MOCK" if self.mock_mode else "ROS" | Return | Exits with 'MOCK' if self.mock_mode else 'ROS'. | Control and any result return to the caller. | Caller |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def load_settings() -&gt; Settings: | Function definition | Binds load_settings with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | load_settings |
| 156 | scenario = os.environ.get("DASHBOARD_MOCK_SCENARIO", "demo").strip().lower() | Assignment / annotation | Updates scenario from os.environ.get('DASHBOARD_MOCK_SCENARIO', 'demo').strip().lower(). | Evaluated in load_settings; state changes may affect later calls. | scenario |
| 157 | return Settings( | Return | Exits with Settings(mock_mode=_env_bool('DASHBOARD_MOCK_MODE', True), mock_scenario=scenario if scenario in {'demo', 'idle'} else 'demo', port=_env_int('DA…. | Control and any result return to the caller. | Caller |
| 158 | mock_mode=_env_bool("DASHBOARD_MOCK_MODE", True), | Function or method call | Applies _env_bool to 'DASHBOARD_MOCK_MODE', True. | Runs when load_settings reaches the expression. | _env_bool |
| 159 | mock_scenario=scenario if scenario in {"demo", "idle"} else "demo", | Statement / continuation | Contributes mock_scenario=scenario if scenario in {"demo", "idle"} else "demo", to the surrounding expression, declaration or configuration. | Interpreted in load_settings; effects depend on adjacent lines. | Enclosing construct |
| 160 | port=_env_int("DASHBOARD_PORT", 8000, 1, 65535), | Function or method call | Applies _env_int to 'DASHBOARD_PORT', 8000, 1, 65535. | Runs when load_settings reaches the expression. | _env_int |
| 161 | telemetry_hz=_env_float("DASHBOARD_TELEMETRY_HZ", 5.0, 0.5, 20.0), | Function or method call | Applies _env_float to 'DASHBOARD_TELEMETRY_HZ', 5.0, 0.5, 20.0. | Runs when load_settings reaches the expression. | _env_float |
| 162 | ros_domain_id=_env_int("ROS_DOMAIN_ID", 0, 0, 232), | Function or method call | Applies _env_int to 'ROS_DOMAIN_ID', 0, 0, 232. | Runs when load_settings reaches the expression. | _env_int |
| 163 | ros_namespace=os.environ.get("DASHBOARD_ROS_NAMESPACE", ""), | Function or method call | Applies os.environ.get to 'DASHBOARD_ROS_NAMESPACE', ''. | Runs when load_settings reaches the expression. | os.environ.get |
| 164 | log_buffer_size=_env_int("DASHBOARD_LOG_BUFFER", 2000, 100, 100_000), | Function or method call | Applies _env_int to 'DASHBOARD_LOG_BUFFER', 2000, 100, 100000. | Runs when load_settings reaches the expression. | _env_int |
| 165 | robot_topics=RobotTopicNames( | Function or method call | Applies RobotTopicNames to the configured arguments. | Runs when load_settings reaches the expression. | RobotTopicNames |
| 166 | low_state=os.environ.get("DASHBOARD_ROBOT_LOW_STATE_TOPIC", "/low_state"), | Function or method call | Applies os.environ.get to 'DASHBOARD_ROBOT_LOW_STATE_TOPIC', '/low_state'. | Runs when load_settings reaches the expression. | os.environ.get |
| 167 | robot_states=os.environ.get("DASHBOARD_ROBOT_STATES_TOPIC", "/robot_states"), | Function or method call | Applies os.environ.get to 'DASHBOARD_ROBOT_STATES_TOPIC', '/robot_states'. | Runs when load_settings reaches the expression. | os.environ.get |
| 168 | odometer=os.environ.get("DASHBOARD_ROBOT_ODOMETER_TOPIC", "/odometer_state"), | Function or method call | Applies os.environ.get to 'DASHBOARD_ROBOT_ODOMETER_TOPIC', '/odometer_state'. | Runs when load_settings reaches the expression. | os.environ.get |
| 169 | fall_down=os.environ.get("DASHBOARD_ROBOT_FALL_DOWN_TOPIC", "/fall_down"), | Function or method call | Applies os.environ.get to 'DASHBOARD_ROBOT_FALL_DOWN_TOPIC', '/fall_down'. | Runs when load_settings reaches the expression. | os.environ.get |
| 170 | ai_subtitle=os.environ.get("DASHBOARD_ROBOT_AI_SUBTITLE_TOPIC", "/ai_subtitle"), | Function or method call | Applies os.environ.get to 'DASHBOARD_ROBOT_AI_SUBTITLE_TOPIC', '/ai_subtitle'. | Runs when load_settings reaches the expression. | os.environ.get |
| 171 | battery=os.environ.get("DASHBOARD_ROBOT_BATTERY_TOPIC", "/booster_t2/battery_state"), | Function or method call | Applies os.environ.get to 'DASHBOARD_ROBOT_BATTERY_TOPIC', '/booster_t2/battery_state'. | Runs when load_settings reaches the expression. | os.environ.get |
| 172 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | camera_topics=tuple(t.strip() for t in os.environ.get("DASHBOARD_CAMERA_TOPICS", "").split(",") if t.strip()), | Function or method call | Applies tuple to (t.strip() for t in os.environ.get('DASHBOARD_CAMERA_TOPICS', '').split(',') if t.strip()). | Runs when load_settings reaches the expression. | tuple |
| 174 | robot_stale_ms=_env_int("DASHBOARD_ROBOT_STALE_MS", 1000, 100, 60_000), | Function or method call | Applies _env_int to 'DASHBOARD_ROBOT_STALE_MS', 1000, 100, 60000. | Runs when load_settings reaches the expression. | _env_int |
| 175 | robot_states_stale_ms=_env_int("DASHBOARD_ROBOT_STATES_STALE_MS", 3000, 100, 60_000), | Function or method call | Applies _env_int to 'DASHBOARD_ROBOT_STATES_STALE_MS', 3000, 100, 60000. | Runs when load_settings reaches the expression. | _env_int |
| 176 | battery_stale_ms=_env_int("DASHBOARD_ROBOT_BATTERY_STALE_MS", 5000, 100, 600_000), | Function or method call | Applies _env_int to 'DASHBOARD_ROBOT_BATTERY_STALE_MS', 5000, 100, 600000. | Runs when load_settings reaches the expression. | _env_int |
| 177 | unitree_r1_mock=_env_bool("DASHBOARD_UNITREE_R1_MOCK", True), | Function or method call | Applies _env_bool to 'DASHBOARD_UNITREE_R1_MOCK', True. | Runs when load_settings reaches the expression. | _env_bool |
| 178 | host_stats=_env_bool("DASHBOARD_HOST_STATS", True), | Function or method call | Applies _env_bool to 'DASHBOARD_HOST_STATS', True. | Runs when load_settings reaches the expression. | _env_bool |
| 179 | data_dir=os.environ.get("DASHBOARD_DATA_DIR") or os.path.join(os.path.expanduser("~"), ".local", "share", "robot_dashboard"), | Function or method call | Applies os.environ.get to 'DASHBOARD_DATA_DIR'. | Runs when load_settings reaches the expression. | os.environ.get |
| 180 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | @lru_cache(maxsize=1) | Function or method call | Applies lru_cache to the configured arguments. | Runs when module / file scope reaches the expression. | lru_cache |
| 184 | def get_settings() -&gt; Settings: | Function definition | Binds get_settings with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | get_settings |
| 185 | return load_settings() | Return | Exits with load_settings(). | Control and any result return to the caller. | Caller |

