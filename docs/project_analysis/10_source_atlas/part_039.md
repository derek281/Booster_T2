# Source atlas · Part 39

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_038.md) · [Next part](part_040.md)

<a id="f-bf56eb6f27e318"></a>

#### 10.307 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_msg_convert.py

- Package and format — · python · dashboard Python service. 188 lines.
- Role Convert booster_interface messages into canonical plain dicts..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py](#f-e8f80e038c4c94), [Booster_T2/dashboard/backend/tests/test_ai.py](part_044.md#f-d113d26d59aac0), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions _f L93, _vec L101, _r L105, low_state_to_dict L110, robot_states_to_dict L139, odometer_to_dict L147, battery_to_dict L155, fall_down_to_dict L172, subtitle_to_dict L179, r3 L159.

**Original source with line numbers**

```python
    1  """Convert booster_interface messages into canonical plain dicts.
    2  
    3  Pure functions over duck-typed message objects (attribute access only), so
    4  they are testable without ROS. The mock feed produces dicts of the same
    5  shape, which keeps one translation path for mock and real data.
    6  
    7  Enum values come from the Booster SDK (robot/common/robot_shared.hpp,
    8  idl/b1/FallDownState.h).
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import math
   14  from typing import Any, Iterable, Optional
   15  
   16  ROBOT_MODES = {-1: "UNKNOWN", 0: "DAMPING", 1: "PREPARE", 2: "WALKING", 3: "CUSTOM", 4: "SOCCER"}
   17  
   18  BODY_CONTROLS = {
   19      0: "UNKNOWN",
   20      1: "DAMPING",
   21      2: "PREPARE",
   22      3: "HUMANLIKE_GAIT",
   23      4: "PRONE_BODY",
   24      5: "SOCCER_GAIT",
   25      6: "CUSTOM",
   26      7: "GET_UP",
   27      8: "WHOLE_BODY_DANCE",
   28      9: "SHOOT",
   29      10: "INSIDE_FOOT",
   30      11: "GOALIE",
   31      12: "WBC_GAIT",
   32      13: "LION_DANCE_PREPARE_POSE",
   33      14: "VISUAL_KICK_V1",
   34  }
   35  
   36  ACTIONS = {
   37      0: "UNKNOWN",
   38      1: "HAND_SHAKE",
   39      2: "HAND_WAVE",
   40      3: "HAND_CONTROL",
   41      4: "DANCE_NEW_YEAR",
   42      5: "DANCE_NEZHA",
   43      6: "DANCE_TOWARDS_FUTURE",
   44      7: "GESTURE_DABBING",
   45      8: "GESTURE_ULTRAMAN",
   46      9: "GESTURE_RESPECT",
   47      10: "GESTURE_CHEER",
   48      11: "GESTURE_LUCKY_CAT",
   49      12: "GESTURE_BOXING",
   50      13: "ZERO_TORQUE_DRAG",
   51      14: "RECORD_TRAJ",
   52      15: "RUN_RECORDED_TRAJ",
   53  }
   54  
   55  FALL_STATES = {0: "IS_READY", 1: "IS_FALLING", 2: "HAS_FALLEN", 3: "IS_GETTING_UP"}
   56  
   57  # T2 joint layout: JointIndexWith7DofArm in robot/b1/b1_api_const.hpp
   58  # (kJointCnt7DofArm = 29). Names are only applied when the motor count
   59  # matches this table exactly; any other layout is shown by index.
   60  T2_JOINT_NAMES = (
   61      "head_yaw",
   62      "head_pitch",
   63      "left_shoulder_pitch",
   64      "left_shoulder_roll",
   65      "left_elbow_pitch",
   66      "left_elbow_yaw",
   67      "left_wrist_pitch",
   68      "left_wrist_yaw",
   69      "left_hand_roll",
   70      "right_shoulder_pitch",
   71      "right_shoulder_roll",
   72      "right_elbow_pitch",
   73      "right_elbow_yaw",
   74      "right_wrist_pitch",
   75      "right_wrist_yaw",
   76      "right_hand_roll",
   77      "waist",
   78      "left_hip_pitch",
   79      "left_hip_roll",
   80      "left_hip_yaw",
   81      "left_knee_pitch",
   82      "crank_up_left",
   83      "crank_down_left",
   84      "right_hip_pitch",
   85      "right_hip_roll",
   86      "right_hip_yaw",
   87      "right_knee_pitch",
   88      "crank_up_right",
   89      "crank_down_right",
   90  )
   91  
   92  
   93  def _f(value: Any) -> Optional[float]:
   94      try:
   95          v = float(value)
   96      except (TypeError, ValueError):
   97          return None
   98      return v if math.isfinite(v) else None
   99  
  100  
  101  def _vec(values: Iterable[Any]) -> list[Optional[float]]:
  102      return [_f(v) for v in values]
  103  
  104  
  105  def _r(value: Any, digits: int = 4) -> Optional[float]:
  106      v = _f(value)
  107      return None if v is None else round(v, digits)
  108  
  109  
  110  def low_state_to_dict(msg: Any) -> dict[str, Any]:
  111      imu = msg.imu_state
  112      # Serial = joint-space states; fall back to parallel if not populated.
  113      motors = list(msg.motor_state_serial) or list(msg.motor_state_parallel)
  114      temps = [int(m.temperature) for m in motors]
  115      hottest = max(range(len(temps)), key=temps.__getitem__) if temps else None
  116      return {
  117          "imu": {"rpy": _vec(imu.rpy), "gyro": _vec(imu.gyro), "acc": _vec(imu.acc)},
  118          "motors": {
  119              "count": len(motors),
  120              "max_temp_c": max(temps) if temps else None,
  121              "mean_temp_c": round(sum(temps) / len(temps), 1) if temps else None,
  122              "hottest_index": hottest,
  123              "lost_total": int(sum(int(m.lost) for m in motors)),
  124          },
  125          # Read-only per-joint state (motor order as published).
  126          "joints": [
  127              {
  128                  "q": _r(m.q),
  129                  "dq": _r(m.dq),
  130                  "tau": _r(m.tau_est),
  131                  "temp": int(m.temperature),
  132                  "lost": int(m.lost),
  133              }
  134              for m in motors
  135          ],
  136      }
  137  
  138  
  139  def robot_states_to_dict(msg: Any) -> dict[str, Any]:
  140      return {
  141          "current_mode": int(msg.current_mode),
  142          "current_body_control": int(msg.current_body_control),
  143          "current_actions": [int(a) for a in msg.current_actions],
  144      }
  145  
  146  
  147  def odometer_to_dict(msg: Any) -> dict[str, Any]:
  148      return {"x": _f(msg.x), "y": _f(msg.y), "theta": _f(msg.theta)}
  149  
  150  
  151  # sensor_msgs/BatteryState.power_supply_status
  152  POWER_SUPPLY_CHARGING = {1: True, 4: True, 2: False, 3: False}  # charging, full / discharging, not charging
  153  
  154  
  155  def battery_to_dict(msg: Any) -> dict[str, Any]:
  156      """sensor_msgs/BatteryState: percentage 0..1 (NaN = unknown) becomes percent; unknowns stay None."""
  157      fraction = _f(msg.percentage)
  158  
  159      def r3(value: Any) -> Optional[float]:  # float32 on the wire: 48.6 arrives as 48.599998
  160          v = _f(value)
  161          return round(v, 3) if v is not None else None
  162  
  163      return {
  164          "percent": round(fraction * 100.0, 1) if fraction is not None else None,
  165          "voltage": r3(msg.voltage),
  166          "current": r3(msg.current),
  167          "temperature": r3(msg.temperature),
  168          "charging": POWER_SUPPLY_CHARGING.get(int(msg.power_supply_status)),
  169      }
  170  
  171  
  172  def fall_down_to_dict(msg: Any) -> dict[str, Any]:
  173      return {
  174          "fall_down_state": int(msg.fall_down_state),
  175          "is_recovery_available": bool(msg.is_recovery_available),
  176      }
  177  
  178  
  179  def subtitle_to_dict(msg: Any) -> dict[str, Any]:
  180      return {
  181          "text": str(msg.text),
  182          "language": str(msg.language),
  183          "user_id": str(msg.user_id),
  184          "seq": int(msg.seq),
  185          "definite": bool(msg.definite),
  186          "paragraph": bool(msg.paragraph),
  187          "round_id": int(msg.round_id),
  188      }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Convert booster_interface messages into canonical plain dicts. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Pure functions over duck-typed message objects (attribute access only), so | Statement / continuation | Contributes Pure functions over duck-typed message objects (attribute access only), so to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | they are testable without ROS. The mock feed produces dicts of the same | Statement / continuation | Contributes they are testable without ROS. The mock feed produces dicts of the same to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | shape, which keeps one translation path for mock and real data. | Statement / continuation | Contributes shape, which keeps one translation path for mock and real data. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Enum values come from the Booster SDK (robot/common/robot_shared.hpp, | Statement / continuation | Contributes Enum values come from the Booster SDK (robot/common/robot_shared.hpp, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | idl/b1/FallDownState.h). | Statement / continuation | Contributes idl/b1/FallDownState.h). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from typing import Any, Iterable, Optional | Python import | from typing import Any, Iterable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | ROBOT_MODES = {-1: "UNKNOWN", 0: "DAMPING", 1: "PREPARE", 2: "WALKING", 3: "CUSTOM", 4: "SOCCER"} | Assignment / annotation | Updates ROBOT_MODES from {-1: 'UNKNOWN', 0: 'DAMPING', 1: 'PREPARE', 2: 'WALKING', 3: 'CUSTOM', 4: 'SOCCER'}. | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_MODES |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | BODY_CONTROLS = { | Assignment / annotation | Updates BODY_CONTROLS from {0: 'UNKNOWN', 1: 'DAMPING', 2: 'PREPARE', 3: 'HUMANLIKE_GAIT', 4: 'PRONE_BODY', 5: 'SOCCER_GAIT', 6: 'CUSTOM', 7: 'GET_UP', 8: 'WHOLE_BODY_DANCE', 9: 'SHOOT',…. | Evaluated in module / file scope; state changes may affect later calls. | BODY_CONTROLS |
| 19 | 0: "UNKNOWN", | Statement / continuation | Contributes 0: "UNKNOWN", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | 1: "DAMPING", | Statement / continuation | Contributes 1: "DAMPING", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | 2: "PREPARE", | Statement / continuation | Contributes 2: "PREPARE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | 3: "HUMANLIKE_GAIT", | Statement / continuation | Contributes 3: "HUMANLIKE_GAIT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | 4: "PRONE_BODY", | Statement / continuation | Contributes 4: "PRONE_BODY", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | 5: "SOCCER_GAIT", | Statement / continuation | Contributes 5: "SOCCER_GAIT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | 6: "CUSTOM", | Statement / continuation | Contributes 6: "CUSTOM", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | 7: "GET_UP", | Statement / continuation | Contributes 7: "GET_UP", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | 8: "WHOLE_BODY_DANCE", | Statement / continuation | Contributes 8: "WHOLE_BODY_DANCE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | 9: "SHOOT", | Statement / continuation | Contributes 9: "SHOOT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | 10: "INSIDE_FOOT", | Statement / continuation | Contributes 10: "INSIDE_FOOT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | 11: "GOALIE", | Statement / continuation | Contributes 11: "GOALIE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | 12: "WBC_GAIT", | Statement / continuation | Contributes 12: "WBC_GAIT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | 13: "LION_DANCE_PREPARE_POSE", | Statement / continuation | Contributes 13: "LION_DANCE_PREPARE_POSE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | 14: "VISUAL_KICK_V1", | Statement / continuation | Contributes 14: "VISUAL_KICK_V1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | ACTIONS = { | Assignment / annotation | Updates ACTIONS from {0: 'UNKNOWN', 1: 'HAND_SHAKE', 2: 'HAND_WAVE', 3: 'HAND_CONTROL', 4: 'DANCE_NEW_YEAR', 5: 'DANCE_NEZHA', 6: 'DANCE_TOWARDS_FUTURE', 7: 'GESTURE_DABBING', 8: '…. | Evaluated in module / file scope; state changes may affect later calls. | ACTIONS |
| 37 | 0: "UNKNOWN", | Statement / continuation | Contributes 0: "UNKNOWN", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | 1: "HAND_SHAKE", | Statement / continuation | Contributes 1: "HAND_SHAKE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | 2: "HAND_WAVE", | Statement / continuation | Contributes 2: "HAND_WAVE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | 3: "HAND_CONTROL", | Statement / continuation | Contributes 3: "HAND_CONTROL", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | 4: "DANCE_NEW_YEAR", | Statement / continuation | Contributes 4: "DANCE_NEW_YEAR", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | 5: "DANCE_NEZHA", | Statement / continuation | Contributes 5: "DANCE_NEZHA", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | 6: "DANCE_TOWARDS_FUTURE", | Statement / continuation | Contributes 6: "DANCE_TOWARDS_FUTURE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | 7: "GESTURE_DABBING", | Statement / continuation | Contributes 7: "GESTURE_DABBING", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | 8: "GESTURE_ULTRAMAN", | Statement / continuation | Contributes 8: "GESTURE_ULTRAMAN", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | 9: "GESTURE_RESPECT", | Statement / continuation | Contributes 9: "GESTURE_RESPECT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | 10: "GESTURE_CHEER", | Statement / continuation | Contributes 10: "GESTURE_CHEER", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | 11: "GESTURE_LUCKY_CAT", | Statement / continuation | Contributes 11: "GESTURE_LUCKY_CAT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | 12: "GESTURE_BOXING", | Statement / continuation | Contributes 12: "GESTURE_BOXING", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | 13: "ZERO_TORQUE_DRAG", | Statement / continuation | Contributes 13: "ZERO_TORQUE_DRAG", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | 14: "RECORD_TRAJ", | Statement / continuation | Contributes 14: "RECORD_TRAJ", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | 15: "RUN_RECORDED_TRAJ", | Statement / continuation | Contributes 15: "RUN_RECORDED_TRAJ", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | FALL_STATES = {0: "IS_READY", 1: "IS_FALLING", 2: "HAS_FALLEN", 3: "IS_GETTING_UP"} | Assignment / annotation | Updates FALL_STATES from {0: 'IS_READY', 1: 'IS_FALLING', 2: 'HAS_FALLEN', 3: 'IS_GETTING_UP'}. | Evaluated in module / file scope; state changes may affect later calls. | FALL_STATES |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | # T2 joint layout: JointIndexWith7DofArm in robot/b1/b1_api_const.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | # (kJointCnt7DofArm = 29). Names are only applied when the motor count | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | # matches this table exactly; any other layout is shown by index. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | T2_JOINT_NAMES = ( | Assignment / annotation | Updates T2_JOINT_NAMES from ('head_yaw', 'head_pitch', 'left_shoulder_pitch', 'left_shoulder_roll', 'left_elbow_pitch', 'left_elbow_yaw', 'left_wrist_pitch', 'left_wrist_yaw', 'left_hand_…. | Evaluated in module / file scope; state changes may affect later calls. | T2_JOINT_NAMES |
| 61 | "head_yaw", | Statement / continuation | Contributes "head_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "head_pitch", | Statement / continuation | Contributes "head_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | "left_shoulder_pitch", | Statement / continuation | Contributes "left_shoulder_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "left_shoulder_roll", | Statement / continuation | Contributes "left_shoulder_roll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "left_elbow_pitch", | Statement / continuation | Contributes "left_elbow_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "left_elbow_yaw", | Statement / continuation | Contributes "left_elbow_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | "left_wrist_pitch", | Statement / continuation | Contributes "left_wrist_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "left_wrist_yaw", | Statement / continuation | Contributes "left_wrist_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "left_hand_roll", | Statement / continuation | Contributes "left_hand_roll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | "right_shoulder_pitch", | Statement / continuation | Contributes "right_shoulder_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | "right_shoulder_roll", | Statement / continuation | Contributes "right_shoulder_roll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | "right_elbow_pitch", | Statement / continuation | Contributes "right_elbow_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | "right_elbow_yaw", | Statement / continuation | Contributes "right_elbow_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "right_wrist_pitch", | Statement / continuation | Contributes "right_wrist_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | "right_wrist_yaw", | Statement / continuation | Contributes "right_wrist_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | "right_hand_roll", | Statement / continuation | Contributes "right_hand_roll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | "waist", | Statement / continuation | Contributes "waist", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | "left_hip_pitch", | Statement / continuation | Contributes "left_hip_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | "left_hip_roll", | Statement / continuation | Contributes "left_hip_roll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | "left_hip_yaw", | Statement / continuation | Contributes "left_hip_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | "left_knee_pitch", | Statement / continuation | Contributes "left_knee_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | "crank_up_left", | Statement / continuation | Contributes "crank_up_left", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | "crank_down_left", | Statement / continuation | Contributes "crank_down_left", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | "right_hip_pitch", | Statement / continuation | Contributes "right_hip_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | "right_hip_roll", | Statement / continuation | Contributes "right_hip_roll", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | "right_hip_yaw", | Statement / continuation | Contributes "right_hip_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | "right_knee_pitch", | Statement / continuation | Contributes "right_knee_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | "crank_up_right", | Statement / continuation | Contributes "crank_up_right", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | "crank_down_right", | Statement / continuation | Contributes "crank_down_right", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def _f(value: Any) -&gt; Optional[float]: | Function definition | Binds _f with arguments value: Any . | Defines the callable during module or class initialization; body runs on invocation. | _f |
| 94 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _f; effects depend on adjacent lines. | Enclosing construct |
| 95 | v = float(value) | Assignment / annotation | Updates v from float(value). | Evaluated in _f; state changes may affect later calls. | v |
| 96 | except (TypeError, ValueError): | Statement / continuation | Contributes except (TypeError, ValueError): to the surrounding expression, declaration or configuration. | Interpreted in _f; effects depend on adjacent lines. | Enclosing construct |
| 97 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 98 | return v if math.isfinite(v) else None | Return | Exits with v if math.isfinite(v) else None. | Control and any result return to the caller. | Caller |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | def _vec(values: Iterable[Any]) -&gt; list[Optional[float]]: | Function definition | Binds _vec with arguments values: Iterable[Any] . | Defines the callable during module or class initialization; body runs on invocation. | _vec |
| 102 | return [_f(v) for v in values] | Return | Exits with [_f(v) for v in values]. | Control and any result return to the caller. | Caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def _r(value: Any, digits: int = 4) -&gt; Optional[float]: | Function definition | Binds _r with arguments value: Any, digits: int=4 . | Defines the callable during module or class initialization; body runs on invocation. | _r |
| 106 | v = _f(value) | Assignment / annotation | Updates v from _f(value). | Evaluated in _r; state changes may affect later calls. | v |
| 107 | return None if v is None else round(v, digits) | Return | Exits with None if v is None else round(v, digits). | Control and any result return to the caller. | Caller |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def low_state_to_dict(msg: Any) -&gt; dict[str, Any]: | Function definition | Binds low_state_to_dict with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | low_state_to_dict |
| 111 | imu = msg.imu_state | Assignment / annotation | Updates imu from msg.imu_state. | Evaluated in low_state_to_dict; state changes may affect later calls. | imu |
| 112 | # Serial = joint-space states; fall back to parallel if not populated. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | motors = list(msg.motor_state_serial) or list(msg.motor_state_parallel) | Assignment / annotation | Updates motors from list(msg.motor_state_serial) or list(msg.motor_state_parallel). | Evaluated in low_state_to_dict; state changes may affect later calls. | motors |
| 114 | temps = [int(m.temperature) for m in motors] | Assignment / annotation | Updates temps from [int(m.temperature) for m in motors]. | Evaluated in low_state_to_dict; state changes may affect later calls. | temps |
| 115 | hottest = max(range(len(temps)), key=temps.__getitem__) if temps else None | Assignment / annotation | Updates hottest from max(range(len(temps)), key=temps.__getitem__) if temps else None. | Evaluated in low_state_to_dict; state changes may affect later calls. | hottest |
| 116 | return { | Return | Exits with {'imu': {'rpy': _vec(imu.rpy), 'gyro': _vec(imu.gyro), 'acc': _vec(imu.acc)}, 'motors': {'count': len(motors), 'max_temp_c': max(temps) if temps…. | Control and any result return to the caller. | Caller |
| 117 | "imu": {"rpy": _vec(imu.rpy), "gyro": _vec(imu.gyro), "acc": _vec(imu.acc)}, | Function or method call | Applies _vec to imu.rpy. | Runs when low_state_to_dict reaches the expression. | _vec |
| 118 | "motors": { | Statement / continuation | Contributes "motors": { to the surrounding expression, declaration or configuration. | Interpreted in low_state_to_dict; effects depend on adjacent lines. | Enclosing construct |
| 119 | "count": len(motors), | Function or method call | Applies len to motors. | Runs when low_state_to_dict reaches the expression. | len |
| 120 | "max_temp_c": max(temps) if temps else None, | Function or method call | Applies max to temps. | Runs when low_state_to_dict reaches the expression. | max |
| 121 | "mean_temp_c": round(sum(temps) / len(temps), 1) if temps else None, | Function or method call | Applies round to sum(temps) / len(temps), 1. | Runs when low_state_to_dict reaches the expression. | round |
| 122 | "hottest_index": hottest, | Statement / continuation | Contributes "hottest_index": hottest, to the surrounding expression, declaration or configuration. | Interpreted in low_state_to_dict; effects depend on adjacent lines. | Enclosing construct |
| 123 | "lost_total": int(sum(int(m.lost) for m in motors)), | Function or method call | Applies int to sum((int(m.lost) for m in motors)). | Runs when low_state_to_dict reaches the expression. | int |
| 124 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | # Read-only per-joint state (motor order as published). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | "joints": [ | Statement / continuation | Contributes "joints": [ to the surrounding expression, declaration or configuration. | Interpreted in low_state_to_dict; effects depend on adjacent lines. | Enclosing construct |
| 127 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | "q": _r(m.q), | Function or method call | Applies _r to m.q. | Runs when low_state_to_dict reaches the expression. | _r |
| 129 | "dq": _r(m.dq), | Function or method call | Applies _r to m.dq. | Runs when low_state_to_dict reaches the expression. | _r |
| 130 | "tau": _r(m.tau_est), | Function or method call | Applies _r to m.tau_est. | Runs when low_state_to_dict reaches the expression. | _r |
| 131 | "temp": int(m.temperature), | Function or method call | Applies int to m.temperature. | Runs when low_state_to_dict reaches the expression. | int |
| 132 | "lost": int(m.lost), | Function or method call | Applies int to m.lost. | Runs when low_state_to_dict reaches the expression. | int |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | for m in motors | Statement / continuation | Contributes for m in motors to the surrounding expression, declaration or configuration. | Interpreted in low_state_to_dict; effects depend on adjacent lines. | Enclosing construct |
| 135 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | def robot_states_to_dict(msg: Any) -&gt; dict[str, Any]: | Function definition | Binds robot_states_to_dict with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | robot_states_to_dict |
| 140 | return { | Return | Exits with {'current_mode': int(msg.current_mode), 'current_body_control': int(msg.current_body_control), 'current_actions': [int(a) for a in msg.current_a…. | Control and any result return to the caller. | Caller |
| 141 | "current_mode": int(msg.current_mode), | Function or method call | Applies int to msg.current_mode. | Runs when robot_states_to_dict reaches the expression. | int |
| 142 | "current_body_control": int(msg.current_body_control), | Function or method call | Applies int to msg.current_body_control. | Runs when robot_states_to_dict reaches the expression. | int |
| 143 | "current_actions": [int(a) for a in msg.current_actions], | Function or method call | Applies int to a. | Runs when robot_states_to_dict reaches the expression. | int |
| 144 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | def odometer_to_dict(msg: Any) -&gt; dict[str, Any]: | Function definition | Binds odometer_to_dict with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | odometer_to_dict |
| 148 | return {"x": _f(msg.x), "y": _f(msg.y), "theta": _f(msg.theta)} | Return | Exits with {'x': _f(msg.x), 'y': _f(msg.y), 'theta': _f(msg.theta)}. | Control and any result return to the caller. | Caller |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | # sensor_msgs/BatteryState.power_supply_status | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 | POWER_SUPPLY_CHARGING = {1: True, 4: True, 2: False, 3: False}  # charging, full / discharging, not charging | Assignment / annotation | Updates POWER_SUPPLY_CHARGING from {1: True, 4: True, 2: False, 3: False}. | Evaluated in module / file scope; state changes may affect later calls. | POWER_SUPPLY_CHARGING |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def battery_to_dict(msg: Any) -&gt; dict[str, Any]: | Function definition | Binds battery_to_dict with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | battery_to_dict |
| 156 | """sensor_msgs/BatteryState: percentage 0..1 (NaN = unknown) becomes percent; unknowns stay None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 157 | fraction = _f(msg.percentage) | Assignment / annotation | Updates fraction from _f(msg.percentage). | Evaluated in battery_to_dict; state changes may affect later calls. | fraction |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | def r3(value: Any) -&gt; Optional[float]:  # float32 on the wire: 48.6 arrives as 48.599998 | Function definition | Binds r3 with arguments value: Any . | Defines the callable during module or class initialization; body runs on invocation. | r3 |
| 160 | v = _f(value) | Assignment / annotation | Updates v from _f(value). | Evaluated in battery_to_dict.r3; state changes may affect later calls. | v |
| 161 | return round(v, 3) if v is not None else None | Return | Exits with round(v, 3) if v is not None else None. | Control and any result return to the caller. | Caller |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | return { | Return | Exits with {'percent': round(fraction * 100.0, 1) if fraction is not None else None, 'voltage': r3(msg.voltage), 'current': r3(msg.current), 'temperature':…. | Control and any result return to the caller. | Caller |
| 164 | "percent": round(fraction * 100.0, 1) if fraction is not None else None, | Function or method call | Applies round to fraction * 100.0, 1. | Runs when battery_to_dict reaches the expression. | round |
| 165 | "voltage": r3(msg.voltage), | Function or method call | Applies r3 to msg.voltage. | Runs when battery_to_dict reaches the expression. | r3 |
| 166 | "current": r3(msg.current), | Function or method call | Applies r3 to msg.current. | Runs when battery_to_dict reaches the expression. | r3 |
| 167 | "temperature": r3(msg.temperature), | Function or method call | Applies r3 to msg.temperature. | Runs when battery_to_dict reaches the expression. | r3 |
| 168 | "charging": POWER_SUPPLY_CHARGING.get(int(msg.power_supply_status)), | Function or method call | Applies POWER_SUPPLY_CHARGING.get to int(msg.power_supply_status). | Runs when battery_to_dict reaches the expression. | POWER_SUPPLY_CHARGING.get |
| 169 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | def fall_down_to_dict(msg: Any) -&gt; dict[str, Any]: | Function definition | Binds fall_down_to_dict with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | fall_down_to_dict |
| 173 | return { | Return | Exits with {'fall_down_state': int(msg.fall_down_state), 'is_recovery_available': bool(msg.is_recovery_available)}. | Control and any result return to the caller. | Caller |
| 174 | "fall_down_state": int(msg.fall_down_state), | Function or method call | Applies int to msg.fall_down_state. | Runs when fall_down_to_dict reaches the expression. | int |
| 175 | "is_recovery_available": bool(msg.is_recovery_available), | Function or method call | Applies bool to msg.is_recovery_available. | Runs when fall_down_to_dict reaches the expression. | bool |
| 176 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | def subtitle_to_dict(msg: Any) -&gt; dict[str, Any]: | Function definition | Binds subtitle_to_dict with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | subtitle_to_dict |
| 180 | return { | Return | Exits with {'text': str(msg.text), 'language': str(msg.language), 'user_id': str(msg.user_id), 'seq': int(msg.seq), 'definite': bool(msg.definite), 'paragr…. | Control and any result return to the caller. | Caller |
| 181 | "text": str(msg.text), | Function or method call | Applies str to msg.text. | Runs when subtitle_to_dict reaches the expression. | str |
| 182 | "language": str(msg.language), | Function or method call | Applies str to msg.language. | Runs when subtitle_to_dict reaches the expression. | str |
| 183 | "user_id": str(msg.user_id), | Function or method call | Applies str to msg.user_id. | Runs when subtitle_to_dict reaches the expression. | str |
| 184 | "seq": int(msg.seq), | Function or method call | Applies int to msg.seq. | Runs when subtitle_to_dict reaches the expression. | int |
| 185 | "definite": bool(msg.definite), | Function or method call | Applies bool to msg.definite. | Runs when subtitle_to_dict reaches the expression. | bool |
| 186 | "paragraph": bool(msg.paragraph), | Function or method call | Applies bool to msg.paragraph. | Runs when subtitle_to_dict reaches the expression. | bool |
| 187 | "round_id": int(msg.round_id), | Function or method call | Applies int to msg.round_id. | Runs when subtitle_to_dict reaches the expression. | int |
| 188 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e8f80e038c4c94"></a>

#### 10.308 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py

- Package and format — · python · dashboard Python service. 94 lines.
- Role Read-only subscriptions to the robot's own state topics..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_msg_convert.py](#f-bf56eb6f27e318), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/subtitle_log.py](#f-4e5df9dffb2237).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](#f-1df37cda30938b), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d).
- Definitions _Throttle L26, RobotStateBridge L55, __init__ L27, __call__ L37, __init__ L56, on_subtitle L88.

**Original source with line numbers**

```python
    1  """Read-only subscriptions to the robot's own state topics.
    2  
    3  The Booster SDK on the robot publishes rt/low_state, rt/robot_states, ...
    4  with booster_interface types, which ROS 2 sees as /low_state, ... . Each
    5  callback counts every message (for the receive rate) but converts and caches
    6  at most `summary_hz` times per second, so a ~500 Hz low_state stream costs
    7  little Python time.
    8  
    9  Never subscribes to or publishes LowCmd / MotorCmd / joint control topics.
   10  """
   11  
   12  from __future__ import annotations
   13  
   14  import json
   15  import time
   16  from typing import Any, Callable
   17  
   18  from app.config.settings import RobotTopicNames
   19  from app.robots.booster_t2.ros import robot_msg_convert as conv
   20  from app.robots.booster_t2.ros.topic_cache import TopicCache
   21  from app.robots.booster_t2.subtitle_log import SubtitleLog
   22  
   23  RATE_WINDOW_S = 1.0
   24  
   25  
   26  class _Throttle:
   27      def __init__(self, topic: str, cache: TopicCache, convert: Callable[[Any], dict], period_s: float) -> None:
   28          self.topic = topic
   29          self.cache = cache
   30          self.convert = convert
   31          self.period_s = period_s
   32          self.last_emit = 0.0
   33          self.window_start = time.monotonic()
   34          self.window_count = 0
   35          self.rate_hz: float | None = None
   36  
   37      def __call__(self, msg: Any) -> None:
   38          now = time.monotonic()
   39          self.window_count += 1
   40          elapsed = now - self.window_start
   41          if elapsed >= RATE_WINDOW_S:
   42              self.rate_hz = self.window_count / elapsed
   43              self.window_start, self.window_count = now, 0
   44          if now - self.last_emit < self.period_s:
   45              return
   46          self.last_emit = now
   47          try:
   48              data = self.convert(msg)
   49          except Exception as exc:  # noqa: BLE001 - malformed message must not kill the executor
   50              data = {"error": f"conversion failed: {exc}"}
   51          data["rx_rate_hz"] = round(self.rate_hz, 1) if self.rate_hz is not None else None
   52          self.cache.put(self.topic, json.dumps(data))
   53  
   54  
   55  class RobotStateBridge:
   56      def __init__(
   57          self,
   58          node: Any,
   59          cache: TopicCache,
   60          topics: RobotTopicNames,
   61          summary_hz: float,
   62          subtitles: SubtitleLog | None = None,
   63      ) -> None:
   64          # Imported lazily: requires ros2_ws/install/setup.bash (booster_interface).
   65          from booster_interface.msg import FallDownState, LowState, Odometer, RobotStatesMsg, Subtitle
   66          from rclpy.qos import QoSProfile, ReliabilityPolicy, qos_profile_sensor_data
   67          from sensor_msgs.msg import BatteryState
   68  
   69          period = 1.0 / summary_hz
   70          specs = (
   71              (LowState, topics.low_state, conv.low_state_to_dict),
   72              (RobotStatesMsg, topics.robot_states, conv.robot_states_to_dict),
   73              (Odometer, topics.odometer, conv.odometer_to_dict),
   74              (FallDownState, topics.fall_down, conv.fall_down_to_dict),
   75              # The SDK's rt/battery_state, republished by booster_t2_actions_node.
   76              (BatteryState, topics.battery, conv.battery_to_dict),
   77          )
   78          # Sensor-data QoS (best effort) matches both reliable and best-effort publishers.
   79          self._subscriptions = [
   80              node.create_subscription(msg_type, topic, _Throttle(topic, cache, fn, period), qos_profile_sensor_data)
   81              for msg_type, topic, fn in specs
   82          ]
   83          if subtitles is not None:
   84              # Every subtitle chunk matters (no throttling); best effort with a
   85              # deeper queue matches both reliable and best-effort publishers.
   86              qos = QoSProfile(depth=50, reliability=ReliabilityPolicy.BEST_EFFORT)
   87  
   88              def on_subtitle(msg: Any) -> None:
   89                  try:
   90                      subtitles.add(conv.subtitle_to_dict(msg))
   91                  except Exception:  # noqa: BLE001 - malformed message must not kill the executor
   92                      pass
   93  
   94              self._subscriptions.append(node.create_subscription(Subtitle, topics.ai_subtitle, on_subtitle, qos))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Read-only subscriptions to the robot's own state topics. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The Booster SDK on the robot publishes rt/low_state, rt/robot_states, ... | Statement / continuation | Contributes The Booster SDK on the robot publishes rt/low_state, rt/robot_states, ... to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | with booster_interface types, which ROS 2 sees as /low_state, ... . Each | Statement / continuation | Contributes with booster_interface types, which ROS 2 sees as /low_state, ... . Each to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | callback counts every message (for the receive rate) but converts and caches | Statement / continuation | Contributes callback counts every message (for the receive rate) but converts and caches to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | at most `summary_hz` times per second, so a ~500 Hz low_state stream costs | Statement / continuation | Contributes at most `summary_hz` times per second, so a ~500 Hz low_state stream costs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | little Python time. | Statement / continuation | Contributes little Python time. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | Never subscribes to or publishes LowCmd / MotorCmd / joint control topics. | Statement / continuation | Contributes Never subscribes to or publishes LowCmd / MotorCmd / joint control topics. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from typing import Any, Callable | Python import | from typing import Any, Callable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from app.config.settings import RobotTopicNames | Python import | from app.config.settings import RobotTopicNames | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.booster_t2.ros import robot_msg_convert as conv | Python import | from app.robots.booster_t2.ros import robot_msg_convert as conv | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.booster_t2.ros.topic_cache import TopicCache | Python import | from app.robots.booster_t2.ros.topic_cache import TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.booster_t2.subtitle_log import SubtitleLog | Python import | from app.robots.booster_t2.subtitle_log import SubtitleLog | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | RATE_WINDOW_S = 1.0 | Assignment / annotation | Updates RATE_WINDOW_S from 1.0. | Evaluated in module / file scope; state changes may affect later calls. | RATE_WINDOW_S |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | class _Throttle: | Class definition | Binds _Throttle with bases object. | Class body is evaluated when the definition is reached. | _Throttle |
| 27 | def __init__(self, topic: str, cache: TopicCache, convert: Callable[[Any], dict], period_s: float) -&gt; None: | Function definition | Binds __init__ with arguments self, topic: str, cache: TopicCache, convert: Callable[[Any], dict], period_s: float . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 28 | self.topic = topic | Assignment / annotation | Updates self.topic from topic. | Evaluated in _Throttle.__init__; state changes may affect later calls. | self.topic |
| 29 | self.cache = cache | Assignment / annotation | Updates self.cache from cache. | Evaluated in _Throttle.__init__; state changes may affect later calls. | self.cache |
| 30 | self.convert = convert | Assignment / annotation | Updates self.convert from convert. | Evaluated in _Throttle.__init__; state changes may affect later calls. | self.convert |
| 31 | self.period_s = period_s | Assignment / annotation | Updates self.period_s from period_s. | Evaluated in _Throttle.__init__; state changes may affect later calls. | self.period_s |
| 32 | self.last_emit = 0.0 | Assignment / annotation | Updates self.last_emit from 0.0. | Evaluated in _Throttle.__init__; state changes may affect later calls. | self.last_emit |
| 33 | self.window_start = time.monotonic() | Assignment / annotation | Updates self.window_start from time.monotonic(). | Evaluated in _Throttle.__init__; state changes may affect later calls. | self.window_start |
| 34 | self.window_count = 0 | Assignment / annotation | Updates self.window_count from 0. | Evaluated in _Throttle.__init__; state changes may affect later calls. | self.window_count |
| 35 | self.rate_hz: float \| None = None | Assignment / annotation | Updates self.rate_hz from None. | Evaluated in _Throttle.__init__; state changes may affect later calls. | self.rate_hz |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def __call__(self, msg: Any) -&gt; None: | Function definition | Binds __call__ with arguments self, msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | __call__ |
| 38 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in _Throttle.__call__; state changes may affect later calls. | now |
| 39 | self.window_count += 1 | Assignment / annotation | Updates self.window_count from 1. | Evaluated in _Throttle.__call__; state changes may affect later calls. | self.window_count |
| 40 | elapsed = now - self.window_start | Assignment / annotation | Updates elapsed from now - self.window_start. | Evaluated in _Throttle.__call__; state changes may affect later calls. | elapsed |
| 41 | if elapsed &gt;= RATE_WINDOW_S: | Conditional | Checks elapsed &gt;= RATE_WINDOW_S. | Only the matching branch executes in _Throttle.__call__. | Branch body |
| 42 | self.rate_hz = self.window_count / elapsed | Assignment / annotation | Updates self.rate_hz from self.window_count / elapsed. | Evaluated in _Throttle.__call__; state changes may affect later calls. | self.rate_hz |
| 43 | self.window_start, self.window_count = now, 0 | Assignment / annotation | Updates (self.window_start, self.window_count) from (now, 0). | Evaluated in _Throttle.__call__; state changes may affect later calls. | (self.window_start, self.window_count) |
| 44 | if now - self.last_emit &lt; self.period_s: | Conditional | Checks now - self.last_emit &lt; self.period_s. | Only the matching branch executes in _Throttle.__call__. | Branch body |
| 45 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 46 | self.last_emit = now | Assignment / annotation | Updates self.last_emit from now. | Evaluated in _Throttle.__call__; state changes may affect later calls. | self.last_emit |
| 47 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _Throttle.__call__; effects depend on adjacent lines. | Enclosing construct |
| 48 | data = self.convert(msg) | Assignment / annotation | Updates data from self.convert(msg). | Evaluated in _Throttle.__call__; state changes may affect later calls. | data |
| 49 | except Exception as exc:  # noqa: BLE001 - malformed message must not kill the executor | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - malformed message must not kill the executor to the surrounding expression, declaration or configuration. | Interpreted in _Throttle.__call__; effects depend on adjacent lines. | Enclosing construct |
| 50 | data = {"error": f"conversion failed: {exc}"} | Assignment / annotation | Updates data from {'error': f'conversion failed: {exc}'}. | Evaluated in _Throttle.__call__; state changes may affect later calls. | data |
| 51 | data["rx_rate_hz"] = round(self.rate_hz, 1) if self.rate_hz is not None else None | Assignment / annotation | Updates data['rx_rate_hz'] from round(self.rate_hz, 1) if self.rate_hz is not None else None. | Evaluated in _Throttle.__call__; state changes may affect later calls. | data['rx_rate_hz'] |
| 52 | self.cache.put(self.topic, json.dumps(data)) | Function or method call | Applies self.cache.put to self.topic, json.dumps(data). | Runs when _Throttle.__call__ reaches the expression. | self.cache.put |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | class RobotStateBridge: | Class definition | Binds RobotStateBridge with bases object. | Class body is evaluated when the definition is reached. | RobotStateBridge |
| 56 | def __init__( | Function definition | Binds __init__ with arguments self, node: Any, cache: TopicCache, topics: RobotTopicNames, summary_hz: float, subtitles: SubtitleLog \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 57 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 58 | node: Any, | Statement / continuation | Contributes node: Any, to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 59 | cache: TopicCache, | Statement / continuation | Contributes cache: TopicCache, to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 60 | topics: RobotTopicNames, | Statement / continuation | Contributes topics: RobotTopicNames, to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 61 | summary_hz: float, | Statement / continuation | Contributes summary_hz: float, to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 62 | subtitles: SubtitleLog \| None = None, | Statement / continuation | Contributes subtitles: SubtitleLog \| None = None, to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 63 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 64 | # Imported lazily: requires ros2_ws/install/setup.bash (booster_interface). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | from booster_interface.msg import FallDownState, LowState, Odometer, RobotStatesMsg, Subtitle | Python import | from booster_interface.msg import FallDownState, LowState, Odometer, RobotStatesMsg, Subtitle | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 66 | from rclpy.qos import QoSProfile, ReliabilityPolicy, qos_profile_sensor_data | Python import | from rclpy.qos import QoSProfile, ReliabilityPolicy, qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 67 | from sensor_msgs.msg import BatteryState | Python import | from sensor_msgs.msg import BatteryState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | period = 1.0 / summary_hz | Assignment / annotation | Updates period from 1.0 / summary_hz. | Evaluated in RobotStateBridge.__init__; state changes may affect later calls. | period |
| 70 | specs = ( | Assignment / annotation | Updates specs from ((LowState, topics.low_state, conv.low_state_to_dict), (RobotStatesMsg, topics.robot_states, conv.robot_states_to_dict), (Odometer, topics.odometer, conv.odome…. | Evaluated in RobotStateBridge.__init__; state changes may affect later calls. | specs |
| 71 | (LowState, topics.low_state, conv.low_state_to_dict), | Statement / continuation | Contributes (LowState, topics.low_state, conv.low_state_to_dict), to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 72 | (RobotStatesMsg, topics.robot_states, conv.robot_states_to_dict), | Statement / continuation | Contributes (RobotStatesMsg, topics.robot_states, conv.robot_states_to_dict), to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 73 | (Odometer, topics.odometer, conv.odometer_to_dict), | Statement / continuation | Contributes (Odometer, topics.odometer, conv.odometer_to_dict), to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 74 | (FallDownState, topics.fall_down, conv.fall_down_to_dict), | Statement / continuation | Contributes (FallDownState, topics.fall_down, conv.fall_down_to_dict), to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 75 | # The SDK's rt/battery_state, republished by booster_t2_actions_node. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | (BatteryState, topics.battery, conv.battery_to_dict), | Statement / continuation | Contributes (BatteryState, topics.battery, conv.battery_to_dict), to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 77 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | # Sensor-data QoS (best effort) matches both reliable and best-effort publishers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | self._subscriptions = [ | Assignment / annotation | Updates self._subscriptions from [node.create_subscription(msg_type, topic, _Throttle(topic, cache, fn, period), qos_profile_sensor_data) for msg_type, topic, fn in specs]. | Evaluated in RobotStateBridge.__init__; state changes may affect later calls. | self._subscriptions |
| 80 | node.create_subscription(msg_type, topic, _Throttle(topic, cache, fn, period), qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | msg_type, topic, _Throttle(topic, cache, fn, period), qos_profile_sensor_data. Runs in RobotStateBridge.__init__. | node.create_subscription |
| 81 | for msg_type, topic, fn in specs | Statement / continuation | Contributes for msg_type, topic, fn in specs to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 82 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | if subtitles is not None: | Conditional | Checks subtitles is not None. | Only the matching branch executes in RobotStateBridge.__init__. | Branch body |
| 84 | # Every subtitle chunk matters (no throttling); best effort with a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | # deeper queue matches both reliable and best-effort publishers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | qos = QoSProfile(depth=50, reliability=ReliabilityPolicy.BEST_EFFORT) | Assignment / annotation | Updates qos from QoSProfile(depth=50, reliability=ReliabilityPolicy.BEST_EFFORT). | Evaluated in RobotStateBridge.__init__; state changes may affect later calls. | qos |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def on_subtitle(msg: Any) -&gt; None: | Function definition | Binds on_subtitle with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | on_subtitle |
| 89 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__.on_subtitle; effects depend on adjacent lines. | Enclosing construct |
| 90 | subtitles.add(conv.subtitle_to_dict(msg)) | Function or method call | Applies subtitles.add to conv.subtitle_to_dict(msg). | Runs when RobotStateBridge.__init__.on_subtitle reaches the expression. | subtitles.add |
| 91 | except Exception:  # noqa: BLE001 - malformed message must not kill the executor | Statement / continuation | Contributes except Exception: # noqa: BLE001 - malformed message must not kill the executor to the surrounding expression, declaration or configuration. | Interpreted in RobotStateBridge.__init__.on_subtitle; effects depend on adjacent lines. | Enclosing construct |
| 92 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | self._subscriptions.append(node.create_subscription(Subtitle, topics.ai_subtitle, on_subtitle, qos)) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Subtitle, topics.ai_subtitle, on_subtitle, qos. Runs in RobotStateBridge.__init__. | node.create_subscription |

<a id="f-1df37cda30938b"></a>

#### 10.309 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py

- Package and format — · python · dashboard Python service. 255 lines.
- Role Owns the rclpy context, the dashboard node and its executor thread..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/audio.py](part_036.md#f-5b049c67ca26c3), [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](part_037.md#f-2c0b4738934fe0), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/audio_bridge.py](part_038.md#f-7888c5e1dfb4e6), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/camera_bridge.py](part_038.md#f-81fde5024c6690), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/mapping_bridge.py](part_038.md#f-ebf66fa17dee1a), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py](#f-e8f80e038c4c94), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/status_bridge.py](#f-5755d45554d367), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py](#f-99219b48a5c7d4), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/subtitle_log.py](#f-4e5df9dffb2237), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/services/mapping_store.py](part_042.md#f-a2c0f84de4f29f), [Booster_T2/python/booster_t2_actions/rpc_backend.py](part_077.md#f-7157800e38d463).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/tests/test_ros_domain.py](part_048.md#f-c5fe4084b67e10).
- Definitions RosManager L28, __init__ L33, motion_rpc L60, start L67, _spin L153, _refresh_graph L159, stop L184, backend_ros_link L208, ros_robot_link L233, _require_teleop L243, publish_cmd_vel L248, publish_deadman L251, publish_execute_request L254.

**Original source with line numbers**

```python
    1  """Owns the rclpy context, the dashboard node and its executor thread.
    2  
    3  rclpy is imported lazily so the backend (and its tests) run in mock mode on
    4  machines without ROS 2. In ROS mode, start the backend from a shell where
    5  ``/opt/ros/humble/setup.bash`` and ``ros2_ws/install/setup.bash`` are sourced.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import logging
   11  import threading
   12  from typing import Any, Optional
   13  
   14  from app.config.settings import Settings
   15  from app.models.status import DataSource, Link, LinkState
   16  from app.robots.booster_t2.adapter import BOOSTER_T2_ID
   17  from app.robots.booster_t2.audio import AudioStore
   18  from app.robots.booster_t2.cameras import CameraStore, classify_topic, discover_cameras
   19  from app.robots.booster_t2.ros.topic_cache import TopicCache
   20  from app.robots.booster_t2.subtitle_log import SubtitleLog
   21  from app.services.mapping_store import GRAPH_TYPES, GraphTopic, MappingStore
   22  
   23  logger = logging.getLogger(__name__)
   24  
   25  NODE_NAME = "booster_t2_dashboard"
   26  
   27  
   28  class RosManager:
   29      source = DataSource.ROS
   30      # Subscribes and publishes the Booster T2 bridge and robot topics only.
   31      robot_id = BOOSTER_T2_ID
   32  
   33      def __init__(self, settings: Settings) -> None:
   34          self._settings = settings
   35          self.cache = TopicCache()
   36          self.subtitles = SubtitleLog()
   37          # Camera frames for the Teleop panels (read by BoosterT2Adapter.camera_streams);
   38          # streams are added as their topics appear on the ROS 2 graph.
   39          self.cameras = CameraStore()
   40          # The robot's microphone (Sensors page); capture sessions are opened while it is read.
   41          self.audio = AudioStore()
   42          self._audio_bridge: Any = None
   43          # RTAB-Map mapping (Navigation page): its outputs and the graph's camera / IMU topics.
   44          self.mapping = MappingStore(classify=classify_topic)
   45          self._mapping_bridge: Any = None
   46          self._context: Any = None
   47          self._node: Any = None
   48          self._executor: Any = None
   49          self._thread: Optional[threading.Thread] = None
   50          self._action_call: Any = None
   51          self._teleop: Any = None
   52          self._status_bridge: Any = None
   53          self._start_error: Optional[str] = None
   54          self._robot_error: Optional[str] = None
   55          self._robot_bridge: Any = None
   56          self._camera_bridge: Any = None
   57          self._graph_lock = threading.Lock()
   58          self._publisher_counts: dict[str, int] = {}
   59  
   60      def motion_rpc(self, api_id: int, body: str, timeout_s: float) -> tuple[int, str]:
   61          from booster_t2_actions.rpc_backend import RpcServiceUnavailable
   62          if self._action_call is None:
   63              raise RpcServiceUnavailable("ROS motion transport is not running")
   64          # Allow for both the local ROS hop and the SDK's one-second RPC wait.
   65          return self._action_call(api_id, body, timeout_s + 1.0)
   66  
   67      async def start(self) -> None:
   68          try:
   69              import rclpy
   70              from rclpy.context import Context
   71              from rclpy.executors import SingleThreadedExecutor
   72  
   73              from app.robots.booster_t2.ros.status_bridge import StatusBridge
   74              from app.robots.booster_t2.ros.teleop_bridge import TeleopBridge
   75          except ImportError as exc:
   76              self._start_error = (
   77                  f"rclpy unavailable ({exc}). Source /opt/ros/humble/setup.bash "
   78                  "or set DASHBOARD_MOCK_MODE=true."
   79              )
   80              logger.error(self._start_error)
   81              return
   82  
   83          try:
   84              self._context = Context()
   85              # Explicit, so a persisted Settings value applies and the domain shown is the one joined
   86              # (ROS_DOMAIN_ID still wins: it overrides the persisted value in Settings).
   87              rclpy.init(context=self._context, domain_id=self._settings.ros_domain_id)
   88              self._node = rclpy.create_node(
   89                  NODE_NAME,
   90                  namespace=self._settings.ros_namespace or None,
   91                  context=self._context,
   92              )
   93              topics = self._settings.topics
   94              self._status_bridge = StatusBridge(self._node, self.cache, topics)
   95              self._teleop = TeleopBridge(self._node, topics)
   96              from app.robots.booster_t2.actions import load_action_package
   97              load_action_package()
   98              from booster_t2_actions.rpc_backend import rclpy_rpc_call
   99              self._action_call = rclpy_rpc_call(self._node, "/booster_t2/actions/rpc")
  100              try:
  101                  from app.robots.booster_t2.ros.robot_state_bridge import RobotStateBridge
  102  
  103                  self._robot_bridge = RobotStateBridge(
  104                      self._node,
  105                      self.cache,
  106                      self._settings.robot_topics,
  107                      self._settings.robot_summary_hz,
  108                      self.subtitles,
  109                  )
  110              except ImportError as exc:
  111                  self._robot_error = (
  112                      f"booster_interface not available ({exc}). Build ros2_ws and source "
  113                      "ros2_ws/install/setup.bash before starting the dashboard."
  114                  )
  115                  logger.error(self._robot_error)
  116              try:
  117                  from app.robots.booster_t2.ros.camera_bridge import CameraBridge
  118  
  119                  self._camera_bridge = CameraBridge(self._node, self.cameras)
  120              except ImportError as exc:
  121                  self.cameras.set_setup_error(f"Camera images unavailable: sensor_msgs not importable ({exc})")
  122                  logger.error("camera bridge not started: %s", exc)
  123              try:
  124                  from app.robots.booster_t2.ros.audio_bridge import AudioBridge
  125  
  126                  self._audio_bridge = AudioBridge(self._node, self.audio)
  127              except ImportError as exc:
  128                  self.audio.set_setup_error(
  129                      f"Microphone unavailable: booster_msgs not importable ({exc}). Build ros2_ws "
  130                      "(colcon build --packages-select booster_msgs) and source ros2_ws/install/setup.bash."
  131                  )
  132                  logger.error("audio bridge not started: %s", exc)
  133              try:
  134                  from app.robots.booster_t2.ros.mapping_bridge import MappingBridge
  135  
  136                  self._mapping_bridge = MappingBridge(self._node, self.mapping)
  137              except ImportError as exc:
  138                  self.mapping.set_setup_error(f"Mapping unavailable: nav_msgs not importable ({exc})")
  139                  logger.error("mapping bridge not started: %s", exc)
  140              # Graph queries run on the executor thread; the API reads a copy.
  141              self._node.create_timer(1.0, self._refresh_graph)
  142              self._executor = SingleThreadedExecutor(context=self._context)
  143              self._executor.add_node(self._node)
  144              self._thread = threading.Thread(
  145                  target=self._spin, name="ros-executor", daemon=True
  146              )
  147              self._thread.start()
  148              logger.info("ROS 2 node %s started", NODE_NAME)
  149          except Exception as exc:  # noqa: BLE001 - surface any init failure
  150              self._start_error = f"ROS 2 initialization failed: {exc}"
  151              logger.exception(self._start_error)
  152  
  153      def _spin(self) -> None:
  154          try:
  155              self._executor.spin()
  156          except Exception:  # noqa: BLE001 - executor ends on shutdown
  157              logger.exception("ROS executor stopped")
  158  
  159      def _refresh_graph(self) -> None:
  160          topics = self._settings.topics
  161          counts = {
  162              name: self._node.count_publishers(name)
  163              for name in (
  164                  topics.bridge_status,
  165                  topics.bridge_capabilities,
  166                  topics.teleop_status,
  167              )
  168          }
  169          with self._graph_lock:
  170              self._publisher_counts = counts
  171          graph = self._node.get_topic_names_and_types()
  172          # The image, camera info and IMU topics that have publishers decide what mapping can use.
  173          self.mapping.set_graph([GraphTopic(name, tuple(types), self._node.count_publishers(name))
  174                                  for name, types in graph if GRAPH_TYPES.intersection(types)])
  175          if self._camera_bridge is not None:
  176              only = set(self._settings.camera_topics) or None
  177              for spec in discover_cameras(graph, only):
  178                  if self.cameras.add(spec):
  179                      self._camera_bridge.subscribe(spec)
  180                      logger.info("camera stream %s: %s", spec.key, spec.topic)
  181          for spec in self.cameras.specs:
  182              self.cameras.set_publishers(spec.key, self._node.count_publishers(spec.topic))
  183  
  184      async def stop(self) -> None:
  185          self._action_call = None
  186          if self._teleop is not None:
  187              # Leave the teleop node in a released state when the dashboard
  188              # goes away. The ROS watchdog would stop it anyway.
  189              try:
  190                  self._teleop.publish_cmd_vel(0.0, 0.0, 0.0)
  191                  self._teleop.publish_deadman(False)
  192              except Exception:  # noqa: BLE001
  193                  logger.exception("Failed to publish release on shutdown")
  194          if self._audio_bridge is not None:
  195              try:
  196                  self._audio_bridge.shutdown()  # stop + destroy the capture session on the robot
  197              except Exception:  # noqa: BLE001
  198                  logger.exception("Failed to close the audio capture session on shutdown")
  199          if self._executor is not None:
  200              self._executor.shutdown()
  201          if self._node is not None:
  202              self._node.destroy_node()
  203          if self._context is not None and self._context.ok():
  204              self._context.shutdown()
  205          if self._thread is not None:
  206              self._thread.join(timeout=2.0)
  207  
  208      def backend_ros_link(self) -> Link:
  209          if self._start_error:
  210              return Link(state=LinkState.ERROR, detail=self._start_error)
  211          if self._context is None or not self._context.ok():
  212              return Link(state=LinkState.DISCONNECTED, detail="rclpy not running")
  213          topics = self._settings.topics
  214          with self._graph_lock:
  215              counts = dict(self._publisher_counts)
  216          if not counts:
  217              return Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
  218          bridge = counts.get(topics.bridge_status, 0) > 0
  219          teleop = counts.get(topics.teleop_status, 0) > 0
  220          if bridge and teleop:
  221              return Link(state=LinkState.CONNECTED, detail="Bridge and teleop nodes found")
  222          if bridge or teleop:
  223              missing = "teleop" if bridge else "bridge"
  224              return Link(
  225                  state=LinkState.DEGRADED,
  226                  detail=f"{missing} node not publishing",
  227              )
  228          return Link(
  229              state=LinkState.DISCONNECTED,
  230              detail="No booster_t2_ros_bridge publishers found",
  231          )
  232  
  233      def ros_robot_link(self) -> Link:
  234          """Configuration-level robot link. The live state is derived from
  235          robot topic freshness in robot_translator; this only reports errors
  236          that prevent reading the robot at all."""
  237          if self._start_error:
  238              return Link(state=LinkState.ERROR, detail=self._start_error)
  239          if self._robot_error:
  240              return Link(state=LinkState.ERROR, detail=self._robot_error)
  241          return Link(state=LinkState.UNKNOWN, detail="Waiting for robot topics")
  242  
  243      def _require_teleop(self) -> Any:
  244          if self._teleop is None:
  245              raise RuntimeError(self._start_error or "ROS 2 not running")
  246          return self._teleop
  247  
  248      def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -> None:
  249          self._require_teleop().publish_cmd_vel(vx, vy, vyaw)
  250  
  251      def publish_deadman(self, held: bool) -> None:
  252          self._require_teleop().publish_deadman(held)
  253  
  254      def publish_execute_request(self, requested: bool) -> None:
  255          self._require_teleop().publish_execute_request(requested)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Owns the rclpy context, the dashboard node and its executor thread. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | rclpy is imported lazily so the backend (and its tests) run in mock mode on | Statement / continuation | Contributes rclpy is imported lazily so the backend (and its tests) run in mock mode on to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | machines without ROS 2. In ROS mode, start the backend from a shell where | Statement / continuation | Contributes machines without ROS 2. In ROS mode, start the backend from a shell where to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``/opt/ros/humble/setup.bash`` and ``ros2_ws/install/setup.bash`` are sourced. | Statement / continuation | Contributes ``/opt/ros/humble/setup.bash`` and ``ros2_ws/install/setup.bash`` are sourced. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.status import DataSource, Link, LinkState | Python import | from app.models.status import DataSource, Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.booster_t2.adapter import BOOSTER_T2_ID | Python import | from app.robots.booster_t2.adapter import BOOSTER_T2_ID | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.booster_t2.audio import AudioStore | Python import | from app.robots.booster_t2.audio import AudioStore | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.booster_t2.cameras import CameraStore, classify_topic, discover_cameras | Python import | from app.robots.booster_t2.cameras import CameraStore, classify_topic, discover_cameras | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.booster_t2.ros.topic_cache import TopicCache | Python import | from app.robots.booster_t2.ros.topic_cache import TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.booster_t2.subtitle_log import SubtitleLog | Python import | from app.robots.booster_t2.subtitle_log import SubtitleLog | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.services.mapping_store import GRAPH_TYPES, GraphTopic, MappingStore | Python import | from app.services.mapping_store import GRAPH_TYPES, GraphTopic, MappingStore | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | logger = logging.getLogger(__name__) | Assignment / annotation | Updates logger from logging.getLogger(__name__). | Evaluated in module / file scope; state changes may affect later calls. | logger |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | NODE_NAME = "booster_t2_dashboard" | Assignment / annotation | Updates NODE_NAME from 'booster_t2_dashboard'. | Evaluated in module / file scope; state changes may affect later calls. | NODE_NAME |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | class RosManager: | Class definition | Binds RosManager with bases object. | Class body is evaluated when the definition is reached. | RosManager |
| 29 | source = DataSource.ROS | Assignment / annotation | Updates source from DataSource.ROS. | Evaluated in RosManager; state changes may affect later calls. | source |
| 30 | # Subscribes and publishes the Booster T2 bridge and robot topics only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | robot_id = BOOSTER_T2_ID | Assignment / annotation | Updates robot_id from BOOSTER_T2_ID. | Evaluated in RosManager; state changes may affect later calls. | robot_id |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def __init__(self, settings: Settings) -&gt; None: | Function definition | Binds __init__ with arguments self, settings: Settings . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 34 | self._settings = settings | Assignment / annotation | Updates self._settings from settings. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._settings |
| 35 | self.cache = TopicCache() | Assignment / annotation | Updates self.cache from TopicCache(). | Evaluated in RosManager.__init__; state changes may affect later calls. | self.cache |
| 36 | self.subtitles = SubtitleLog() | Assignment / annotation | Updates self.subtitles from SubtitleLog(). | Evaluated in RosManager.__init__; state changes may affect later calls. | self.subtitles |
| 37 | # Camera frames for the Teleop panels (read by BoosterT2Adapter.camera_streams); | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | # streams are added as their topics appear on the ROS 2 graph. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | self.cameras = CameraStore() | Assignment / annotation | Updates self.cameras from CameraStore(). | Evaluated in RosManager.__init__; state changes may affect later calls. | self.cameras |
| 40 | # The robot's microphone (Sensors page); capture sessions are opened while it is read. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | self.audio = AudioStore() | Assignment / annotation | Updates self.audio from AudioStore(). | Evaluated in RosManager.__init__; state changes may affect later calls. | self.audio |
| 42 | self._audio_bridge: Any = None | Assignment / annotation | Updates self._audio_bridge from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._audio_bridge |
| 43 | # RTAB-Map mapping (Navigation page): its outputs and the graph's camera / IMU topics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | self.mapping = MappingStore(classify=classify_topic) | Assignment / annotation | Updates self.mapping from MappingStore(classify=classify_topic). | Evaluated in RosManager.__init__; state changes may affect later calls. | self.mapping |
| 45 | self._mapping_bridge: Any = None | Assignment / annotation | Updates self._mapping_bridge from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._mapping_bridge |
| 46 | self._context: Any = None | Assignment / annotation | Updates self._context from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._context |
| 47 | self._node: Any = None | Assignment / annotation | Updates self._node from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._node |
| 48 | self._executor: Any = None | Assignment / annotation | Updates self._executor from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._executor |
| 49 | self._thread: Optional[threading.Thread] = None | Assignment / annotation | Updates self._thread from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._thread |
| 50 | self._action_call: Any = None | Assignment / annotation | Updates self._action_call from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._action_call |
| 51 | self._teleop: Any = None | Assignment / annotation | Updates self._teleop from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._teleop |
| 52 | self._status_bridge: Any = None | Assignment / annotation | Updates self._status_bridge from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._status_bridge |
| 53 | self._start_error: Optional[str] = None | Assignment / annotation | Updates self._start_error from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._start_error |
| 54 | self._robot_error: Optional[str] = None | Assignment / annotation | Updates self._robot_error from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._robot_error |
| 55 | self._robot_bridge: Any = None | Assignment / annotation | Updates self._robot_bridge from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._robot_bridge |
| 56 | self._camera_bridge: Any = None | Assignment / annotation | Updates self._camera_bridge from None. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._camera_bridge |
| 57 | self._graph_lock = threading.Lock() | Assignment / annotation | Updates self._graph_lock from threading.Lock(). | Evaluated in RosManager.__init__; state changes may affect later calls. | self._graph_lock |
| 58 | self._publisher_counts: dict[str, int] = {} | Assignment / annotation | Updates self._publisher_counts from {}. | Evaluated in RosManager.__init__; state changes may affect later calls. | self._publisher_counts |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def motion_rpc(self, api_id: int, body: str, timeout_s: float) -&gt; tuple[int, str]: | Function definition | Binds motion_rpc with arguments self, api_id: int, body: str, timeout_s: float . | Defines the callable during module or class initialization; body runs on invocation. | motion_rpc |
| 61 | from booster_t2_actions.rpc_backend import RpcServiceUnavailable | Python import | from booster_t2_actions.rpc_backend import RpcServiceUnavailable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 62 | if self._action_call is None: | Conditional | Checks self._action_call is None. | Only the matching branch executes in RosManager.motion_rpc. | Branch body |
| 63 | raise RpcServiceUnavailable("ROS motion transport is not running") | Exception | Raises RpcServiceUnavailable('ROS motion transport is not running'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 64 | # Allow for both the local ROS hop and the SDK's one-second RPC wait. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | return self._action_call(api_id, body, timeout_s + 1.0) | Return | Exits with self._action_call(api_id, body, timeout_s + 1.0). | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | async def start(self) -&gt; None: | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 68 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 69 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 70 | from rclpy.context import Context | Python import | from rclpy.context import Context | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 71 | from rclpy.executors import SingleThreadedExecutor | Python import | from rclpy.executors import SingleThreadedExecutor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | from app.robots.booster_t2.ros.status_bridge import StatusBridge | Python import | from app.robots.booster_t2.ros.status_bridge import StatusBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 74 | from app.robots.booster_t2.ros.teleop_bridge import TeleopBridge | Python import | from app.robots.booster_t2.ros.teleop_bridge import TeleopBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 75 | except ImportError as exc: | Statement / continuation | Contributes except ImportError as exc: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 76 | self._start_error = ( | Assignment / annotation | Updates self._start_error from f'rclpy unavailable ({exc}). Source /opt/ros/humble/setup.bash or set DASHBOARD_MOCK_MODE=true.'. | Evaluated in RosManager.start; state changes may affect later calls. | self._start_error |
| 77 | f"rclpy unavailable ({exc}). Source /opt/ros/humble/setup.bash " | Statement / continuation | Contributes f"rclpy unavailable ({exc}). Source /opt/ros/humble/setup.bash " to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 78 | "or set DASHBOARD_MOCK_MODE=true." | Statement / continuation | Contributes "or set DASHBOARD_MOCK_MODE=true." to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 79 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | logger.error(self._start_error) | Function or method call | Applies logger.error to self._start_error. | Runs when RosManager.start reaches the expression. | logger.error |
| 81 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 84 | self._context = Context() | Assignment / annotation | Updates self._context from Context(). | Evaluated in RosManager.start; state changes may affect later calls. | self._context |
| 85 | # Explicit, so a persisted Settings value applies and the domain shown is the one joined | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | # (ROS_DOMAIN_ID still wins: it overrides the persisted value in Settings). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | rclpy.init(context=self._context, domain_id=self._settings.ros_domain_id) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when RosManager.start reaches the expression. | rclpy.init |
| 88 | self._node = rclpy.create_node( | API call | Invokes rclpy.create_node with the resolved arguments. | NODE_NAME, namespace=self._settings.ros_namespace or None, context=self._context. Runs in RosManager.start. | rclpy.create_node |
| 89 | NODE_NAME, | Statement / continuation | Contributes NODE_NAME, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 90 | namespace=self._settings.ros_namespace or None, | Statement / continuation | Contributes namespace=self._settings.ros_namespace or None, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 91 | context=self._context, | Statement / continuation | Contributes context=self._context, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 92 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | topics = self._settings.topics | Assignment / annotation | Updates topics from self._settings.topics. | Evaluated in RosManager.start; state changes may affect later calls. | topics |
| 94 | self._status_bridge = StatusBridge(self._node, self.cache, topics) | Assignment / annotation | Updates self._status_bridge from StatusBridge(self._node, self.cache, topics). | Evaluated in RosManager.start; state changes may affect later calls. | self._status_bridge |
| 95 | self._teleop = TeleopBridge(self._node, topics) | Assignment / annotation | Updates self._teleop from TeleopBridge(self._node, topics). | Evaluated in RosManager.start; state changes may affect later calls. | self._teleop |
| 96 | from app.robots.booster_t2.actions import load_action_package | Python import | from app.robots.booster_t2.actions import load_action_package | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 97 | load_action_package() | Function or method call | Applies load_action_package to the configured arguments. | Runs when RosManager.start reaches the expression. | load_action_package |
| 98 | from booster_t2_actions.rpc_backend import rclpy_rpc_call | Python import | from booster_t2_actions.rpc_backend import rclpy_rpc_call | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 99 | self._action_call = rclpy_rpc_call(self._node, "/booster_t2/actions/rpc") | Assignment / annotation | Updates self._action_call from rclpy_rpc_call(self._node, '/booster_t2/actions/rpc'). | Evaluated in RosManager.start; state changes may affect later calls. | self._action_call |
| 100 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 101 | from app.robots.booster_t2.ros.robot_state_bridge import RobotStateBridge | Python import | from app.robots.booster_t2.ros.robot_state_bridge import RobotStateBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | self._robot_bridge = RobotStateBridge( | Assignment / annotation | Updates self._robot_bridge from RobotStateBridge(self._node, self.cache, self._settings.robot_topics, self._settings.robot_summary_hz, self.subtitles). | Evaluated in RosManager.start; state changes may affect later calls. | self._robot_bridge |
| 104 | self._node, | Statement / continuation | Contributes self._node, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 105 | self.cache, | Statement / continuation | Contributes self.cache, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 106 | self._settings.robot_topics, | Statement / continuation | Contributes self._settings.robot_topics, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 107 | self._settings.robot_summary_hz, | Statement / continuation | Contributes self._settings.robot_summary_hz, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 108 | self.subtitles, | Statement / continuation | Contributes self.subtitles, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 109 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | except ImportError as exc: | Statement / continuation | Contributes except ImportError as exc: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 111 | self._robot_error = ( | Assignment / annotation | Updates self._robot_error from f'booster_interface not available ({exc}). Build ros2_ws and source ros2_ws/install/setup.bash before starting the dashboard.'. | Evaluated in RosManager.start; state changes may affect later calls. | self._robot_error |
| 112 | f"booster_interface not available ({exc}). Build ros2_ws and source " | Statement / continuation | Contributes f"booster_interface not available ({exc}). Build ros2_ws and source " to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 113 | "ros2_ws/install/setup.bash before starting the dashboard." | Statement / continuation | Contributes "ros2_ws/install/setup.bash before starting the dashboard." to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | logger.error(self._robot_error) | Function or method call | Applies logger.error to self._robot_error. | Runs when RosManager.start reaches the expression. | logger.error |
| 116 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 117 | from app.robots.booster_t2.ros.camera_bridge import CameraBridge | Python import | from app.robots.booster_t2.ros.camera_bridge import CameraBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | self._camera_bridge = CameraBridge(self._node, self.cameras) | Assignment / annotation | Updates self._camera_bridge from CameraBridge(self._node, self.cameras). | Evaluated in RosManager.start; state changes may affect later calls. | self._camera_bridge |
| 120 | except ImportError as exc: | Statement / continuation | Contributes except ImportError as exc: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 121 | self.cameras.set_setup_error(f"Camera images unavailable: sensor_msgs not importable ({exc})") | Function or method call | Applies self.cameras.set_setup_error to f'Camera images unavailable: sensor_msgs not importable ({exc})'. | Runs when RosManager.start reaches the expression. | self.cameras.set_setup_error |
| 122 | logger.error("camera bridge not started: %s", exc) | Function or method call | Applies logger.error to 'camera bridge not started: %s', exc. | Runs when RosManager.start reaches the expression. | logger.error |
| 123 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 124 | from app.robots.booster_t2.ros.audio_bridge import AudioBridge | Python import | from app.robots.booster_t2.ros.audio_bridge import AudioBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | self._audio_bridge = AudioBridge(self._node, self.audio) | Assignment / annotation | Updates self._audio_bridge from AudioBridge(self._node, self.audio). | Evaluated in RosManager.start; state changes may affect later calls. | self._audio_bridge |
| 127 | except ImportError as exc: | Statement / continuation | Contributes except ImportError as exc: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 128 | self.audio.set_setup_error( | Function or method call | Applies self.audio.set_setup_error to f'Microphone unavailable: booster_msgs not importable ({exc}). Build ros2_ws (colcon build --packages-select booster_msgs) and source ros2_ws/in…. | Runs when RosManager.start reaches the expression. | self.audio.set_setup_error |
| 129 | f"Microphone unavailable: booster_msgs not importable ({exc}). Build ros2_ws " | Statement / continuation | Contributes f"Microphone unavailable: booster_msgs not importable ({exc}). Build ros2_ws " to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 130 | "(colcon build --packages-select booster_msgs) and source ros2_ws/install/setup.bash." | Statement / continuation | Contributes "(colcon build --packages-select booster_msgs) and source ros2_ws/install/setup.bash." to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 131 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | logger.error("audio bridge not started: %s", exc) | Function or method call | Applies logger.error to 'audio bridge not started: %s', exc. | Runs when RosManager.start reaches the expression. | logger.error |
| 133 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 134 | from app.robots.booster_t2.ros.mapping_bridge import MappingBridge | Python import | from app.robots.booster_t2.ros.mapping_bridge import MappingBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | self._mapping_bridge = MappingBridge(self._node, self.mapping) | Assignment / annotation | Updates self._mapping_bridge from MappingBridge(self._node, self.mapping). | Evaluated in RosManager.start; state changes may affect later calls. | self._mapping_bridge |
| 137 | except ImportError as exc: | Statement / continuation | Contributes except ImportError as exc: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 138 | self.mapping.set_setup_error(f"Mapping unavailable: nav_msgs not importable ({exc})") | Function or method call | Applies self.mapping.set_setup_error to f'Mapping unavailable: nav_msgs not importable ({exc})'. | Runs when RosManager.start reaches the expression. | self.mapping.set_setup_error |
| 139 | logger.error("mapping bridge not started: %s", exc) | Function or method call | Applies logger.error to 'mapping bridge not started: %s', exc. | Runs when RosManager.start reaches the expression. | logger.error |
| 140 | # Graph queries run on the executor thread; the API reads a copy. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | self._node.create_timer(1.0, self._refresh_graph) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 1.0, self._refresh_graph. Runs in RosManager.start. | self._node.create_timer |
| 142 | self._executor = SingleThreadedExecutor(context=self._context) | Assignment / annotation | Updates self._executor from SingleThreadedExecutor(context=self._context). | Evaluated in RosManager.start; state changes may affect later calls. | self._executor |
| 143 | self._executor.add_node(self._node) | API call | Invokes self._executor.add_node with the resolved arguments. | self._node. Runs in RosManager.start. | self._executor.add_node |
| 144 | self._thread = threading.Thread( | Assignment / annotation | Updates self._thread from threading.Thread(target=self._spin, name='ros-executor', daemon=True). | Evaluated in RosManager.start; state changes may affect later calls. | self._thread |
| 145 | target=self._spin, name="ros-executor", daemon=True | Statement / continuation | Contributes target=self._spin, name="ros-executor", daemon=True to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 146 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | self._thread.start() | Function or method call | Applies self._thread.start to the configured arguments. | Runs when RosManager.start reaches the expression. | self._thread.start |
| 148 | logger.info("ROS 2 node %s started", NODE_NAME) | Function or method call | Applies logger.info to 'ROS 2 node %s started', NODE_NAME. | Runs when RosManager.start reaches the expression. | logger.info |
| 149 | except Exception as exc:  # noqa: BLE001 - surface any init failure | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - surface any init failure to the surrounding expression, declaration or configuration. | Interpreted in RosManager.start; effects depend on adjacent lines. | Enclosing construct |
| 150 | self._start_error = f"ROS 2 initialization failed: {exc}" | Assignment / annotation | Updates self._start_error from f'ROS 2 initialization failed: {exc}'. | Evaluated in RosManager.start; state changes may affect later calls. | self._start_error |
| 151 | logger.exception(self._start_error) | Function or method call | Applies logger.exception to self._start_error. | Runs when RosManager.start reaches the expression. | logger.exception |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def _spin(self) -&gt; None: | Function definition | Binds _spin with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _spin |
| 154 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager._spin; effects depend on adjacent lines. | Enclosing construct |
| 155 | self._executor.spin() | API call | Invokes self._executor.spin with the resolved arguments. | self._executor.spin. Runs in RosManager._spin. | self._executor.spin |
| 156 | except Exception:  # noqa: BLE001 - executor ends on shutdown | Statement / continuation | Contributes except Exception: # noqa: BLE001 - executor ends on shutdown to the surrounding expression, declaration or configuration. | Interpreted in RosManager._spin; effects depend on adjacent lines. | Enclosing construct |
| 157 | logger.exception("ROS executor stopped") | Function or method call | Applies logger.exception to 'ROS executor stopped'. | Runs when RosManager._spin reaches the expression. | logger.exception |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | def _refresh_graph(self) -&gt; None: | Function definition | Binds _refresh_graph with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _refresh_graph |
| 160 | topics = self._settings.topics | Assignment / annotation | Updates topics from self._settings.topics. | Evaluated in RosManager._refresh_graph; state changes may affect later calls. | topics |
| 161 | counts = { | Assignment / annotation | Updates counts from {name: self._node.count_publishers(name) for name in (topics.bridge_status, topics.bridge_capabilities, topics.teleop_status)}. | Evaluated in RosManager._refresh_graph; state changes may affect later calls. | counts |
| 162 | name: self._node.count_publishers(name) | Function or method call | Applies self._node.count_publishers to name. | Runs when RosManager._refresh_graph reaches the expression. | self._node.count_publishers |
| 163 | for name in ( | Statement / continuation | Contributes for name in ( to the surrounding expression, declaration or configuration. | Interpreted in RosManager._refresh_graph; effects depend on adjacent lines. | Enclosing construct |
| 164 | topics.bridge_status, | Statement / continuation | Contributes topics.bridge_status, to the surrounding expression, declaration or configuration. | Interpreted in RosManager._refresh_graph; effects depend on adjacent lines. | Enclosing construct |
| 165 | topics.bridge_capabilities, | Statement / continuation | Contributes topics.bridge_capabilities, to the surrounding expression, declaration or configuration. | Interpreted in RosManager._refresh_graph; effects depend on adjacent lines. | Enclosing construct |
| 166 | topics.teleop_status, | Statement / continuation | Contributes topics.teleop_status, to the surrounding expression, declaration or configuration. | Interpreted in RosManager._refresh_graph; effects depend on adjacent lines. | Enclosing construct |
| 167 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | with self._graph_lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 170 | self._publisher_counts = counts | Assignment / annotation | Updates self._publisher_counts from counts. | Evaluated in RosManager._refresh_graph; state changes may affect later calls. | self._publisher_counts |
| 171 | graph = self._node.get_topic_names_and_types() | Assignment / annotation | Updates graph from self._node.get_topic_names_and_types(). | Evaluated in RosManager._refresh_graph; state changes may affect later calls. | graph |
| 172 | # The image, camera info and IMU topics that have publishers decide what mapping can use. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | self.mapping.set_graph([GraphTopic(name, tuple(types), self._node.count_publishers(name)) | Function or method call | Applies self.mapping.set_graph to [GraphTopic(name, tuple(types), self._node.count_publishers(name)) for name, types in graph if GRAPH_TYPES.intersection(types)]. | Runs when RosManager._refresh_graph reaches the expression. | self.mapping.set_graph |
| 174 | for name, types in graph if GRAPH_TYPES.intersection(types)]) | Function or method call | Applies GRAPH_TYPES.intersection to types. | Runs when RosManager._refresh_graph reaches the expression. | GRAPH_TYPES.intersection |
| 175 | if self._camera_bridge is not None: | Conditional | Checks self._camera_bridge is not None. | Only the matching branch executes in RosManager._refresh_graph. | Branch body |
| 176 | only = set(self._settings.camera_topics) or None | Assignment / annotation | Updates only from set(self._settings.camera_topics) or None. | Evaluated in RosManager._refresh_graph; state changes may affect later calls. | only |
| 177 | for spec in discover_cameras(graph, only): | Iteration | Binds spec for members of discover_cameras(graph, only). | Repeats the enclosed operations in RosManager._refresh_graph. | Loop body |
| 178 | if self.cameras.add(spec): | Conditional | Checks self.cameras.add(spec). | Only the matching branch executes in RosManager._refresh_graph. | Branch body |
| 179 | self._camera_bridge.subscribe(spec) | Function or method call | Applies self._camera_bridge.subscribe to spec. | Runs when RosManager._refresh_graph reaches the expression. | self._camera_bridge.subscribe |
| 180 | logger.info("camera stream %s: %s", spec.key, spec.topic) | Function or method call | Applies logger.info to 'camera stream %s: %s', spec.key, spec.topic. | Runs when RosManager._refresh_graph reaches the expression. | logger.info |
| 181 | for spec in self.cameras.specs: | Iteration | Binds spec for members of self.cameras.specs. | Repeats the enclosed operations in RosManager._refresh_graph. | Loop body |
| 182 | self.cameras.set_publishers(spec.key, self._node.count_publishers(spec.topic)) | Function or method call | Applies self.cameras.set_publishers to spec.key, self._node.count_publishers(spec.topic). | Runs when RosManager._refresh_graph reaches the expression. | self.cameras.set_publishers |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | async def stop(self) -&gt; None: | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 185 | self._action_call = None | Assignment / annotation | Updates self._action_call from None. | Evaluated in RosManager.stop; state changes may affect later calls. | self._action_call |
| 186 | if self._teleop is not None: | Conditional | Checks self._teleop is not None. | Only the matching branch executes in RosManager.stop. | Branch body |
| 187 | # Leave the teleop node in a released state when the dashboard | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 188 | # goes away. The ROS watchdog would stop it anyway. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 189 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 190 | self._teleop.publish_cmd_vel(0.0, 0.0, 0.0) | Function or method call | Applies self._teleop.publish_cmd_vel to 0.0, 0.0, 0.0. | Runs when RosManager.stop reaches the expression. | self._teleop.publish_cmd_vel |
| 191 | self._teleop.publish_deadman(False) | Function or method call | Applies self._teleop.publish_deadman to False. | Runs when RosManager.stop reaches the expression. | self._teleop.publish_deadman |
| 192 | except Exception:  # noqa: BLE001 | Statement / continuation | Contributes except Exception: # noqa: BLE001 to the surrounding expression, declaration or configuration. | Interpreted in RosManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 193 | logger.exception("Failed to publish release on shutdown") | Function or method call | Applies logger.exception to 'Failed to publish release on shutdown'. | Runs when RosManager.stop reaches the expression. | logger.exception |
| 194 | if self._audio_bridge is not None: | Conditional | Checks self._audio_bridge is not None. | Only the matching branch executes in RosManager.stop. | Branch body |
| 195 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RosManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 196 | self._audio_bridge.shutdown()  # stop + destroy the capture session on the robot | Function or method call | Applies self._audio_bridge.shutdown to the configured arguments. | Runs when RosManager.stop reaches the expression. | self._audio_bridge.shutdown |
| 197 | except Exception:  # noqa: BLE001 | Statement / continuation | Contributes except Exception: # noqa: BLE001 to the surrounding expression, declaration or configuration. | Interpreted in RosManager.stop; effects depend on adjacent lines. | Enclosing construct |
| 198 | logger.exception("Failed to close the audio capture session on shutdown") | Function or method call | Applies logger.exception to 'Failed to close the audio capture session on shutdown'. | Runs when RosManager.stop reaches the expression. | logger.exception |
| 199 | if self._executor is not None: | Conditional | Checks self._executor is not None. | Only the matching branch executes in RosManager.stop. | Branch body |
| 200 | self._executor.shutdown() | Function or method call | Applies self._executor.shutdown to the configured arguments. | Runs when RosManager.stop reaches the expression. | self._executor.shutdown |
| 201 | if self._node is not None: | Conditional | Checks self._node is not None. | Only the matching branch executes in RosManager.stop. | Branch body |
| 202 | self._node.destroy_node() | Function or method call | Applies self._node.destroy_node to the configured arguments. | Runs when RosManager.stop reaches the expression. | self._node.destroy_node |
| 203 | if self._context is not None and self._context.ok(): | Conditional | Checks self._context is not None and self._context.ok(). | Only the matching branch executes in RosManager.stop. | Branch body |
| 204 | self._context.shutdown() | Function or method call | Applies self._context.shutdown to the configured arguments. | Runs when RosManager.stop reaches the expression. | self._context.shutdown |
| 205 | if self._thread is not None: | Conditional | Checks self._thread is not None. | Only the matching branch executes in RosManager.stop. | Branch body |
| 206 | self._thread.join(timeout=2.0) | Function or method call | Applies self._thread.join to the configured arguments. | Runs when RosManager.stop reaches the expression. | self._thread.join |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | def backend_ros_link(self) -&gt; Link: | Function definition | Binds backend_ros_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | backend_ros_link |
| 209 | if self._start_error: | Conditional | Checks self._start_error. | Only the matching branch executes in RosManager.backend_ros_link. | Branch body |
| 210 | return Link(state=LinkState.ERROR, detail=self._start_error) | Return | Exits with Link(state=LinkState.ERROR, detail=self._start_error). | Control and any result return to the caller. | Caller |
| 211 | if self._context is None or not self._context.ok(): | Conditional | Checks self._context is None or not self._context.ok(). | Only the matching branch executes in RosManager.backend_ros_link. | Branch body |
| 212 | return Link(state=LinkState.DISCONNECTED, detail="rclpy not running") | Return | Exits with Link(state=LinkState.DISCONNECTED, detail='rclpy not running'). | Control and any result return to the caller. | Caller |
| 213 | topics = self._settings.topics | Assignment / annotation | Updates topics from self._settings.topics. | Evaluated in RosManager.backend_ros_link; state changes may affect later calls. | topics |
| 214 | with self._graph_lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 215 | counts = dict(self._publisher_counts) | Assignment / annotation | Updates counts from dict(self._publisher_counts). | Evaluated in RosManager.backend_ros_link; state changes may affect later calls. | counts |
| 216 | if not counts: | Conditional | Checks not counts. | Only the matching branch executes in RosManager.backend_ros_link. | Branch body |
| 217 | return Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph") | Return | Exits with Link(state=LinkState.UNKNOWN, detail='Discovering ROS graph'). | Control and any result return to the caller. | Caller |
| 218 | bridge = counts.get(topics.bridge_status, 0) &gt; 0 | Assignment / annotation | Updates bridge from counts.get(topics.bridge_status, 0) &gt; 0. | Evaluated in RosManager.backend_ros_link; state changes may affect later calls. | bridge |
| 219 | teleop = counts.get(topics.teleop_status, 0) &gt; 0 | Assignment / annotation | Updates teleop from counts.get(topics.teleop_status, 0) &gt; 0. | Evaluated in RosManager.backend_ros_link; state changes may affect later calls. | teleop |
| 220 | if bridge and teleop: | Conditional | Checks bridge and teleop. | Only the matching branch executes in RosManager.backend_ros_link. | Branch body |
| 221 | return Link(state=LinkState.CONNECTED, detail="Bridge and teleop nodes found") | Return | Exits with Link(state=LinkState.CONNECTED, detail='Bridge and teleop nodes found'). | Control and any result return to the caller. | Caller |
| 222 | if bridge or teleop: | Conditional | Checks bridge or teleop. | Only the matching branch executes in RosManager.backend_ros_link. | Branch body |
| 223 | missing = "teleop" if bridge else "bridge" | Assignment / annotation | Updates missing from 'teleop' if bridge else 'bridge'. | Evaluated in RosManager.backend_ros_link; state changes may affect later calls. | missing |
| 224 | return Link( | Return | Exits with Link(state=LinkState.DEGRADED, detail=f'{missing} node not publishing'). | Control and any result return to the caller. | Caller |
| 225 | state=LinkState.DEGRADED, | Statement / continuation | Contributes state=LinkState.DEGRADED, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.backend_ros_link; effects depend on adjacent lines. | Enclosing construct |
| 226 | detail=f"{missing} node not publishing", | Statement / continuation | Contributes detail=f"{missing} node not publishing", to the surrounding expression, declaration or configuration. | Interpreted in RosManager.backend_ros_link; effects depend on adjacent lines. | Enclosing construct |
| 227 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | return Link( | Return | Exits with Link(state=LinkState.DISCONNECTED, detail='No booster_t2_ros_bridge publishers found'). | Control and any result return to the caller. | Caller |
| 229 | state=LinkState.DISCONNECTED, | Statement / continuation | Contributes state=LinkState.DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in RosManager.backend_ros_link; effects depend on adjacent lines. | Enclosing construct |
| 230 | detail="No booster_t2_ros_bridge publishers found", | Statement / continuation | Contributes detail="No booster_t2_ros_bridge publishers found", to the surrounding expression, declaration or configuration. | Interpreted in RosManager.backend_ros_link; effects depend on adjacent lines. | Enclosing construct |
| 231 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | def ros_robot_link(self) -&gt; Link: | Function definition | Binds ros_robot_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | ros_robot_link |
| 234 | """Configuration-level robot link. The live state is derived from | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 235 | robot topic freshness in robot_translator; this only reports errors | Statement / continuation | Contributes robot topic freshness in robot_translator; this only reports errors to the surrounding expression, declaration or configuration. | Interpreted in RosManager.ros_robot_link; effects depend on adjacent lines. | Enclosing construct |
| 236 | that prevent reading the robot at all.""" | Statement / continuation | Contributes that prevent reading the robot at all.""" to the surrounding expression, declaration or configuration. | Interpreted in RosManager.ros_robot_link; effects depend on adjacent lines. | Enclosing construct |
| 237 | if self._start_error: | Conditional | Checks self._start_error. | Only the matching branch executes in RosManager.ros_robot_link. | Branch body |
| 238 | return Link(state=LinkState.ERROR, detail=self._start_error) | Return | Exits with Link(state=LinkState.ERROR, detail=self._start_error). | Control and any result return to the caller. | Caller |
| 239 | if self._robot_error: | Conditional | Checks self._robot_error. | Only the matching branch executes in RosManager.ros_robot_link. | Branch body |
| 240 | return Link(state=LinkState.ERROR, detail=self._robot_error) | Return | Exits with Link(state=LinkState.ERROR, detail=self._robot_error). | Control and any result return to the caller. | Caller |
| 241 | return Link(state=LinkState.UNKNOWN, detail="Waiting for robot topics") | Return | Exits with Link(state=LinkState.UNKNOWN, detail='Waiting for robot topics'). | Control and any result return to the caller. | Caller |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | def _require_teleop(self) -&gt; Any: | Function definition | Binds _require_teleop with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _require_teleop |
| 244 | if self._teleop is None: | Conditional | Checks self._teleop is None. | Only the matching branch executes in RosManager._require_teleop. | Branch body |
| 245 | raise RuntimeError(self._start_error or "ROS 2 not running") | Exception | Raises RuntimeError(self._start_error or 'ROS 2 not running'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 246 | return self._teleop | Return | Exits with self._teleop. | Control and any result return to the caller. | Caller |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -&gt; None: | Function definition | Binds publish_cmd_vel with arguments self, vx: float, vy: float, vyaw: float . | Defines the callable during module or class initialization; body runs on invocation. | publish_cmd_vel |
| 249 | self._require_teleop().publish_cmd_vel(vx, vy, vyaw) | Function or method call | Applies self._require_teleop().publish_cmd_vel to vx, vy, vyaw. | Runs when RosManager.publish_cmd_vel reaches the expression. | self._require_teleop().publish_cmd_vel |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | def publish_deadman(self, held: bool) -&gt; None: | Function definition | Binds publish_deadman with arguments self, held: bool . | Defines the callable during module or class initialization; body runs on invocation. | publish_deadman |
| 252 | self._require_teleop().publish_deadman(held) | Function or method call | Applies self._require_teleop().publish_deadman to held. | Runs when RosManager.publish_deadman reaches the expression. | self._require_teleop().publish_deadman |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | def publish_execute_request(self, requested: bool) -&gt; None: | Function definition | Binds publish_execute_request with arguments self, requested: bool . | Defines the callable during module or class initialization; body runs on invocation. | publish_execute_request |
| 255 | self._require_teleop().publish_execute_request(requested) | Function or method call | Applies self._require_teleop().publish_execute_request to requested. | Runs when RosManager.publish_execute_request reaches the expression. | self._require_teleop().publish_execute_request |

<a id="f-5755d45554d367"></a>

#### 10.310 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/status_bridge.py

- Package and format — · python · dashboard Python service. 36 lines.
- Role Subscribes to the bridge/teleop status topics and fills the TopicCache..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](#f-b98826b593a825).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](#f-1df37cda30938b).
- Definitions StatusBridge L16, __init__ L17, _make_callback L32, _callback L33.

**Original source with line numbers**

```python
    1  """Subscribes to the bridge/teleop status topics and fills the TopicCache.
    2  
    3  Callbacks only store the raw payload; translation into API models happens in
    4  ``app.robots.booster_t2.translator`` so a malformed message can never crash the
    5  executor thread.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from typing import Any
   11  
   12  from app.config.settings import TopicNames
   13  from app.robots.booster_t2.ros.topic_cache import TopicCache
   14  
   15  
   16  class StatusBridge:
   17      def __init__(self, node: Any, cache: TopicCache, topics: TopicNames) -> None:
   18          from std_msgs.msg import String  # imported lazily: ROS mode only
   19  
   20          self._cache = cache
   21          self._subscriptions = [
   22              node.create_subscription(
   23                  String, topic, self._make_callback(topic), 10
   24              )
   25              for topic in (
   26                  topics.bridge_status,
   27                  topics.bridge_capabilities,
   28                  topics.teleop_status,
   29              )
   30          ]
   31  
   32      def _make_callback(self, topic: str):
   33          def _callback(msg: Any) -> None:
   34              self._cache.put(topic, msg.data)
   35  
   36          return _callback
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Subscribes to the bridge/teleop status topics and fills the TopicCache. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Callbacks only store the raw payload; translation into API models happens in | Statement / continuation | Contributes Callbacks only store the raw payload; translation into API models happens in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``app.robots.booster_t2.translator`` so a malformed message can never crash the | Statement / continuation | Contributes ``app.robots.booster_t2.translator`` so a malformed message can never crash the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | executor thread. | Statement / continuation | Contributes executor thread. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from typing import Any | Python import | from typing import Any | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.config.settings import TopicNames | Python import | from app.config.settings import TopicNames | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.robots.booster_t2.ros.topic_cache import TopicCache | Python import | from app.robots.booster_t2.ros.topic_cache import TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class StatusBridge: | Class definition | Binds StatusBridge with bases object. | Class body is evaluated when the definition is reached. | StatusBridge |
| 17 | def __init__(self, node: Any, cache: TopicCache, topics: TopicNames) -&gt; None: | Function definition | Binds __init__ with arguments self, node: Any, cache: TopicCache, topics: TopicNames . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 18 | from std_msgs.msg import String  # imported lazily: ROS mode only | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | self._cache = cache | Assignment / annotation | Updates self._cache from cache. | Evaluated in StatusBridge.__init__; state changes may affect later calls. | self._cache |
| 21 | self._subscriptions = [ | Assignment / annotation | Updates self._subscriptions from [node.create_subscription(String, topic, self._make_callback(topic), 10) for topic in (topics.bridge_status, topics.bridge_capabilities, topics.teleop_status)]. | Evaluated in StatusBridge.__init__; state changes may affect later calls. | self._subscriptions |
| 22 | node.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | String, topic, self._make_callback(topic), 10. Runs in StatusBridge.__init__. | node.create_subscription |
| 23 | String, topic, self._make_callback(topic), 10 | Function or method call | Applies self._make_callback to topic. | Runs when StatusBridge.__init__ reaches the expression. | self._make_callback |
| 24 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | for topic in ( | Statement / continuation | Contributes for topic in ( to the surrounding expression, declaration or configuration. | Interpreted in StatusBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 26 | topics.bridge_status, | Statement / continuation | Contributes topics.bridge_status, to the surrounding expression, declaration or configuration. | Interpreted in StatusBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 27 | topics.bridge_capabilities, | Statement / continuation | Contributes topics.bridge_capabilities, to the surrounding expression, declaration or configuration. | Interpreted in StatusBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 28 | topics.teleop_status, | Statement / continuation | Contributes topics.teleop_status, to the surrounding expression, declaration or configuration. | Interpreted in StatusBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def _make_callback(self, topic: str): | Function definition | Binds _make_callback with arguments self, topic: str . | Defines the callable during module or class initialization; body runs on invocation. | _make_callback |
| 33 | def _callback(msg: Any) -&gt; None: | Function definition | Binds _callback with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | _callback |
| 34 | self._cache.put(topic, msg.data) | Function or method call | Applies self._cache.put to topic, msg.data. | Runs when StatusBridge._make_callback._callback reaches the expression. | self._cache.put |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return _callback | Return | Exits with _callback. | Control and any result return to the caller. | Caller |

<a id="f-99219b48a5c7d4"></a>

#### 10.311 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py

- Package and format — · python · dashboard Python service. 41 lines.
- Role Publishes operator requests to the existing ROS teleop topics..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](#f-1df37cda30938b).
- Definitions TeleopBridge L16, __init__ L17, publish_cmd_vel L30, publish_deadman L37, publish_execute_request L40.

**Original source with line numbers**

```python
    1  """Publishes operator requests to the existing ROS teleop topics.
    2  
    3  This is the only place the dashboard writes to ROS. It publishes the same
    4  high-level messages an operator tool would (Twist / Bool) to the Section 35
    5  teleop node, which owns validation, watchdog and dry-run enforcement.
    6  Nothing here talks to the Booster SDK or to any joint-level interface.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  from typing import Any
   12  
   13  from app.config.settings import TopicNames
   14  
   15  
   16  class TeleopBridge:
   17      def __init__(self, node: Any, topics: TopicNames) -> None:
   18          from geometry_msgs.msg import Twist
   19          from std_msgs.msg import Bool
   20  
   21          self._twist_type = Twist
   22          self._bool_type = Bool
   23          # Depth 1 for cmd_vel: a backlog of old velocity requests is useless.
   24          self._cmd_vel = node.create_publisher(Twist, topics.teleop_cmd_vel, 1)
   25          self._deadman = node.create_publisher(Bool, topics.teleop_deadman, 10)
   26          self._execute = node.create_publisher(
   27              Bool, topics.teleop_execute_enable, 10
   28          )
   29  
   30      def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -> None:
   31          msg = self._twist_type()
   32          msg.linear.x = float(vx)
   33          msg.linear.y = float(vy)
   34          msg.angular.z = float(vyaw)
   35          self._cmd_vel.publish(msg)
   36  
   37      def publish_deadman(self, held: bool) -> None:
   38          self._deadman.publish(self._bool_type(data=bool(held)))
   39  
   40      def publish_execute_request(self, requested: bool) -> None:
   41          self._execute.publish(self._bool_type(data=bool(requested)))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Publishes operator requests to the existing ROS teleop topics. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | This is the only place the dashboard writes to ROS. It publishes the same | Statement / continuation | Contributes This is the only place the dashboard writes to ROS. It publishes the same to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | high-level messages an operator tool would (Twist / Bool) to the Section 35 | Statement / continuation | Contributes high-level messages an operator tool would (Twist / Bool) to the Section 35 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | teleop node, which owns validation, watchdog and dry-run enforcement. | Statement / continuation | Contributes teleop node, which owns validation, watchdog and dry-run enforcement. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Nothing here talks to the Booster SDK or to any joint-level interface. | Statement / continuation | Contributes Nothing here talks to the Booster SDK or to any joint-level interface. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from typing import Any | Python import | from typing import Any | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.config.settings import TopicNames | Python import | from app.config.settings import TopicNames | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class TeleopBridge: | Class definition | Binds TeleopBridge with bases object. | Class body is evaluated when the definition is reached. | TeleopBridge |
| 17 | def __init__(self, node: Any, topics: TopicNames) -&gt; None: | Function definition | Binds __init__ with arguments self, node: Any, topics: TopicNames . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 18 | from geometry_msgs.msg import Twist | Python import | from geometry_msgs.msg import Twist | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from std_msgs.msg import Bool | Python import | from std_msgs.msg import Bool | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | self._twist_type = Twist | Assignment / annotation | Updates self._twist_type from Twist. | Evaluated in TeleopBridge.__init__; state changes may affect later calls. | self._twist_type |
| 22 | self._bool_type = Bool | Assignment / annotation | Updates self._bool_type from Bool. | Evaluated in TeleopBridge.__init__; state changes may affect later calls. | self._bool_type |
| 23 | # Depth 1 for cmd_vel: a backlog of old velocity requests is useless. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | self._cmd_vel = node.create_publisher(Twist, topics.teleop_cmd_vel, 1) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Twist, topics.teleop_cmd_vel, 1. Runs in TeleopBridge.__init__. | node.create_publisher |
| 25 | self._deadman = node.create_publisher(Bool, topics.teleop_deadman, 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Bool, topics.teleop_deadman, 10. Runs in TeleopBridge.__init__. | node.create_publisher |
| 26 | self._execute = node.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Bool, topics.teleop_execute_enable, 10. Runs in TeleopBridge.__init__. | node.create_publisher |
| 27 | Bool, topics.teleop_execute_enable, 10 | Statement / continuation | Contributes Bool, topics.teleop_execute_enable, 10 to the surrounding expression, declaration or configuration. | Interpreted in TeleopBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 28 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -&gt; None: | Function definition | Binds publish_cmd_vel with arguments self, vx: float, vy: float, vyaw: float . | Defines the callable during module or class initialization; body runs on invocation. | publish_cmd_vel |
| 31 | msg = self._twist_type() | Assignment / annotation | Updates msg from self._twist_type(). | Evaluated in TeleopBridge.publish_cmd_vel; state changes may affect later calls. | msg |
| 32 | msg.linear.x = float(vx) | Assignment / annotation | Updates msg.linear.x from float(vx). | Evaluated in TeleopBridge.publish_cmd_vel; state changes may affect later calls. | msg.linear.x |
| 33 | msg.linear.y = float(vy) | Assignment / annotation | Updates msg.linear.y from float(vy). | Evaluated in TeleopBridge.publish_cmd_vel; state changes may affect later calls. | msg.linear.y |
| 34 | msg.angular.z = float(vyaw) | Assignment / annotation | Updates msg.angular.z from float(vyaw). | Evaluated in TeleopBridge.publish_cmd_vel; state changes may affect later calls. | msg.angular.z |
| 35 | self._cmd_vel.publish(msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | msg. Runs in TeleopBridge.publish_cmd_vel. | self._cmd_vel.publish |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def publish_deadman(self, held: bool) -&gt; None: | Function definition | Binds publish_deadman with arguments self, held: bool . | Defines the callable during module or class initialization; body runs on invocation. | publish_deadman |
| 38 | self._deadman.publish(self._bool_type(data=bool(held))) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | self._bool_type(data=bool(held)). Runs in TeleopBridge.publish_deadman. | self._deadman.publish |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def publish_execute_request(self, requested: bool) -&gt; None: | Function definition | Binds publish_execute_request with arguments self, requested: bool . | Defines the callable during module or class initialization; body runs on invocation. | publish_execute_request |
| 41 | self._execute.publish(self._bool_type(data=bool(requested))) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | self._bool_type(data=bool(requested)). Runs in TeleopBridge.publish_execute_request. | self._execute.publish |

<a id="f-b98826b593a825"></a>

#### 10.312 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py

- Package and format — · python · dashboard Python service. 65 lines.
- Role Thread-safe cache of the latest raw message per topic..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py](part_038.md#f-c4b402bfd10788), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py](#f-e8f80e038c4c94), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/status_bridge.py](#f-5755d45554d367), [Booster_T2/dashboard/backend/app/robots/booster_t2/translator.py](#f-d55417454dfab9), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_status_derivation.py](part_049.md#f-0601d0ba98edf7), [Booster_T2/dashboard/backend/tests/test_translator.py](part_049.md#f-668bb12cd965f8).
- Definitions CachedMessage L17, TopicCache L25, __init__ L29, put L33, get L59, clear L63.

**Original source with line numbers**

```python
    1  """Thread-safe cache of the latest raw message per topic.
    2  
    3  Written from the rclpy executor thread (or the mock feed), read from the
    4  FastAPI event loop. Stores both a monotonic receive time (for age/stale
    5  computation) and a wall-clock time (for display).
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import threading
   11  import time
   12  from dataclasses import dataclass
   13  from typing import Optional
   14  
   15  
   16  @dataclass(frozen=True)
   17  class CachedMessage:
   18      raw: str
   19      received_mono: float
   20      received_wall_ms: float
   21      count: int
   22      rate_hz: Optional[float]
   23  
   24  
   25  class TopicCache:
   26      # Exponential moving average weight for the message-rate estimate.
   27      _RATE_ALPHA = 0.2
   28  
   29      def __init__(self) -> None:
   30          self._lock = threading.Lock()
   31          self._entries: dict[str, CachedMessage] = {}
   32  
   33      def put(self, topic: str, raw: str) -> None:
   34          now_mono = time.monotonic()
   35          now_wall_ms = time.time() * 1000.0
   36          with self._lock:
   37              previous = self._entries.get(topic)
   38              rate: Optional[float] = None
   39              count = 1
   40              if previous is not None:
   41                  count = previous.count + 1
   42                  dt = now_mono - previous.received_mono
   43                  if dt > 0:
   44                      instant = 1.0 / dt
   45                      rate = (
   46                          instant
   47                          if previous.rate_hz is None
   48                          else (1 - self._RATE_ALPHA) * previous.rate_hz
   49                          + self._RATE_ALPHA * instant
   50                      )
   51              self._entries[topic] = CachedMessage(
   52                  raw=raw,
   53                  received_mono=now_mono,
   54                  received_wall_ms=now_wall_ms,
   55                  count=count,
   56                  rate_hz=rate,
   57              )
   58  
   59      def get(self, topic: str) -> Optional[CachedMessage]:
   60          with self._lock:
   61              return self._entries.get(topic)
   62  
   63      def clear(self) -> None:
   64          with self._lock:
   65              self._entries.clear()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Thread-safe cache of the latest raw message per topic. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Written from the rclpy executor thread (or the mock feed), read from the | Statement / continuation | Contributes Written from the rclpy executor thread (or the mock feed), read from the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | FastAPI event loop. Stores both a monotonic receive time (for age/stale | Statement / continuation | Contributes FastAPI event loop. Stores both a monotonic receive time (for age/stale to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | computation) and a wall-clock time (for display). | Statement / continuation | Contributes computation) and a wall-clock time (for display). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 17 | class CachedMessage: | Class definition | Binds CachedMessage with bases object. | Class body is evaluated when the definition is reached. | CachedMessage |
| 18 | raw: str | Assignment / annotation | Updates raw from (annotation only). | Evaluated in CachedMessage; state changes may affect later calls. | raw |
| 19 | received_mono: float | Assignment / annotation | Updates received_mono from (annotation only). | Evaluated in CachedMessage; state changes may affect later calls. | received_mono |
| 20 | received_wall_ms: float | Assignment / annotation | Updates received_wall_ms from (annotation only). | Evaluated in CachedMessage; state changes may affect later calls. | received_wall_ms |
| 21 | count: int | Assignment / annotation | Updates count from (annotation only). | Evaluated in CachedMessage; state changes may affect later calls. | count |
| 22 | rate_hz: Optional[float] | Assignment / annotation | Updates rate_hz from (annotation only). | Evaluated in CachedMessage; state changes may affect later calls. | rate_hz |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | class TopicCache: | Class definition | Binds TopicCache with bases object. | Class body is evaluated when the definition is reached. | TopicCache |
| 26 | # Exponential moving average weight for the message-rate estimate. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | _RATE_ALPHA = 0.2 | Assignment / annotation | Updates _RATE_ALPHA from 0.2. | Evaluated in TopicCache; state changes may affect later calls. | _RATE_ALPHA |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 30 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in TopicCache.__init__; state changes may affect later calls. | self._lock |
| 31 | self._entries: dict[str, CachedMessage] = {} | Assignment / annotation | Updates self._entries from {}. | Evaluated in TopicCache.__init__; state changes may affect later calls. | self._entries |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def put(self, topic: str, raw: str) -&gt; None: | Function definition | Binds put with arguments self, topic: str, raw: str . | Defines the callable during module or class initialization; body runs on invocation. | put |
| 34 | now_mono = time.monotonic() | Assignment / annotation | Updates now_mono from time.monotonic(). | Evaluated in TopicCache.put; state changes may affect later calls. | now_mono |
| 35 | now_wall_ms = time.time() * 1000.0 | Assignment / annotation | Updates now_wall_ms from time.time() * 1000.0. | Evaluated in TopicCache.put; state changes may affect later calls. | now_wall_ms |
| 36 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 37 | previous = self._entries.get(topic) | Assignment / annotation | Updates previous from self._entries.get(topic). | Evaluated in TopicCache.put; state changes may affect later calls. | previous |
| 38 | rate: Optional[float] = None | Assignment / annotation | Updates rate from None. | Evaluated in TopicCache.put; state changes may affect later calls. | rate |
| 39 | count = 1 | Assignment / annotation | Updates count from 1. | Evaluated in TopicCache.put; state changes may affect later calls. | count |
| 40 | if previous is not None: | Conditional | Checks previous is not None. | Only the matching branch executes in TopicCache.put. | Branch body |
| 41 | count = previous.count + 1 | Assignment / annotation | Updates count from previous.count + 1. | Evaluated in TopicCache.put; state changes may affect later calls. | count |
| 42 | dt = now_mono - previous.received_mono | Assignment / annotation | Updates dt from now_mono - previous.received_mono. | Evaluated in TopicCache.put; state changes may affect later calls. | dt |
| 43 | if dt &gt; 0: | Conditional | Checks dt &gt; 0. | Only the matching branch executes in TopicCache.put. | Branch body |
| 44 | instant = 1.0 / dt | Assignment / annotation | Updates instant from 1.0 / dt. | Evaluated in TopicCache.put; state changes may affect later calls. | instant |
| 45 | rate = ( | Assignment / annotation | Updates rate from instant if previous.rate_hz is None else (1 - self._RATE_ALPHA) * previous.rate_hz + self._RATE_ALPHA * instant. | Evaluated in TopicCache.put; state changes may affect later calls. | rate |
| 46 | instant | Statement / continuation | Contributes instant to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 47 | if previous.rate_hz is None | Statement / continuation | Contributes if previous.rate_hz is None to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 48 | else (1 - self._RATE_ALPHA) * previous.rate_hz | Statement / continuation | Contributes else (1 - self._RATE_ALPHA) * previous.rate_hz to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 49 | + self._RATE_ALPHA * instant | Statement / continuation | Contributes + self._RATE_ALPHA * instant to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 50 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | self._entries[topic] = CachedMessage( | Assignment / annotation | Updates self._entries[topic] from CachedMessage(raw=raw, received_mono=now_mono, received_wall_ms=now_wall_ms, count=count, rate_hz=rate). | Evaluated in TopicCache.put; state changes may affect later calls. | self._entries[topic] |
| 52 | raw=raw, | Statement / continuation | Contributes raw=raw, to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 53 | received_mono=now_mono, | Statement / continuation | Contributes received_mono=now_mono, to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 54 | received_wall_ms=now_wall_ms, | Statement / continuation | Contributes received_wall_ms=now_wall_ms, to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 55 | count=count, | Statement / continuation | Contributes count=count, to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 56 | rate_hz=rate, | Statement / continuation | Contributes rate_hz=rate, to the surrounding expression, declaration or configuration. | Interpreted in TopicCache.put; effects depend on adjacent lines. | Enclosing construct |
| 57 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def get(self, topic: str) -&gt; Optional[CachedMessage]: | Function definition | Binds get with arguments self, topic: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 60 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 61 | return self._entries.get(topic) | Return | Exits with self._entries.get(topic). | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def clear(self) -&gt; None: | Function definition | Binds clear with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | clear |
| 64 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 65 | self._entries.clear() | Function or method call | Applies self._entries.clear to the configured arguments. | Runs when TopicCache.clear reaches the expression. | self._entries.clear |

<a id="f-37663c227f217d"></a>

#### 10.313 Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py

- Package and format — · python · dashboard Python service. 96 lines.
- Role Booster T2 robot-reported safety facts (Stage 24): observation only..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/safety.py](part_037.md#f-916c41d8ee1cb6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py](part_040.md#f-1894eefb235391).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py](part_040.md#f-1894eefb235391), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb).
- Definitions _live L27, booster_safety_facts L31, fact L37, flag L65.

**Original source with line numbers**

```python
    1  """Booster T2 robot-reported safety facts (Stage 24): observation only.
    2  
    3  Only what the Booster robot and its application already publish and the
    4  dashboard already reads (``StatusService.snapshot()``):
    5  
    6      fall state           /fall_down (robot)                               event topic
    7      robot mode           /robot_states (robot)
    8      teleop core          /booster_t2/teleop/status (Booster teleop core): stop required,
    9                           watchdog, limits, deadman, dry-run only
   10      application / bridge /booster_t2/bridge/status: application state, execution enabled
   11  
   12  No emergency-stop or joint-limit state exists in this project's interfaces, so
   13  none is reported. Missing or stale reports are UNKNOWN. Mock-feed facts are
   14  marked simulated.
   15  """
   16  
   17  from __future__ import annotations
   18  
   19  from typing import Optional
   20  
   21  from app.models.safety import FactSource, FactStatus, SafetyFact, unknown_fact
   22  from app.models.status import ApplicationState, DashboardSnapshot, DataSource, Freshness
   23  
   24  _FALL = {"IS_READY": FactStatus.OK, "IS_FALLING": FactStatus.FAULT, "HAS_FALLEN": FactStatus.FAULT}
   25  
   26  
   27  def _live(f: Freshness) -> bool:
   28      return f.received and not f.stale
   29  
   30  
   31  def booster_safety_facts(snap: Optional[DashboardSnapshot]) -> list[SafetyFact]:
   32      if snap is None:
   33          return [unknown_fact("robot_safety_state", "Robot-reported safety state", "Booster T2 feed not attached in this backend")]
   34      sim = snap.source == DataSource.MOCK
   35      prefix = "Simulated (mock feed): " if sim else ""
   36  
   37      def fact(key: str, label: str, status: FactStatus, value: Optional[str], detail: str, freshness: Optional[Freshness] = None) -> SafetyFact:
   38          return SafetyFact(key=key, label=label, source=FactSource.ROBOT, status=status, value=value,
   39                            detail=prefix + detail, freshness=freshness, simulated=sim)
   40  
   41      rs = snap.robot_state
   42      topics = {t.key: t for t in rs.topics}
   43      facts: list[SafetyFact] = []
   44  
   45      fall = topics["fall_down"]
   46      if fall.freshness.received and rs.fall_state:
   47          facts.append(fact("fall_state", "Fall state", _FALL.get(rs.fall_state, FactStatus.WARNING), rs.fall_state,
   48                            f"Robot fall detector ({fall.topic})", fall.freshness))
   49          if rs.recovery_available is not None:
   50              facts.append(fact("recovery_available", "Recovery available", FactStatus.INFO,
   51                                "yes" if rs.recovery_available else "no", f"Robot fall detector ({fall.topic})"))
   52      else:
   53          facts.append(unknown_fact("fall_state", "Fall state", f"No report on {fall.topic}"))
   54  
   55      states = topics["robot_states"]
   56      if _live(states.freshness) and rs.mode:
   57          facts.append(fact("robot_mode", "Robot mode", FactStatus.INFO, rs.mode, f"Robot state ({states.topic})", states.freshness))
   58      else:
   59          facts.append(unknown_fact("robot_mode", "Robot mode", f"No current report on {states.topic}"))
   60  
   61      teleop = snap.teleop
   62      if _live(teleop.freshness):
   63          core = "Booster teleop core status"
   64  
   65          def flag(key: str, label: str, value: Optional[bool], good: bool, detail: str) -> SafetyFact:
   66              if value is None:
   67                  return unknown_fact(key, label, f"{core}: not reported")
   68              return fact(key, label, FactStatus.OK if value == good else FactStatus.WARNING, "yes" if value else "no", detail, teleop.freshness)
   69  
   70          facts += [
   71              flag("teleop_stop_required", "Teleop stop required", teleop.stop_required, False,
   72                   f"{core}: {teleop.reason}" if teleop.reason else core),
   73              flag("teleop_watchdog", "Teleop command watchdog", teleop.watchdog_ok, True, f"{core}: command freshness watchdog"),
   74              flag("teleop_limits", "Teleop velocity limits", teleop.limits_ok, True, f"{core}: command within limits"),
   75          ]
   76          if teleop.deadman is not None:
   77              facts.append(fact("teleop_deadman", "Deadman held", FactStatus.INFO, "yes" if teleop.deadman else "no", core, teleop.freshness))
   78          if teleop.dry_run_only is not None:
   79              facts.append(fact("teleop_dry_run_only", "Teleop core dry run only", FactStatus.INFO,
   80                                "yes" if teleop.dry_run_only else "no", f"{core}: commands are evaluated, not executed, while yes"))
   81      else:
   82          facts.append(unknown_fact("teleop_core", "Teleop core status", "No current teleop core status"))
   83  
   84      bridge = snap.bridge
   85      if _live(bridge.freshness) and bridge.application_state != ApplicationState.UNKNOWN:
   86          app_status = {ApplicationState.ERROR: FactStatus.FAULT, ApplicationState.SHUTDOWN: FactStatus.WARNING}.get(
   87              bridge.application_state, FactStatus.INFO
   88          )
   89          facts.append(fact("application_state", "Application state", app_status, bridge.application_state.value,
   90                            "Booster application state machine (bridge status)", bridge.freshness))
   91          if bridge.execution_enabled is not None:
   92              facts.append(fact("bridge_execution_enabled", "Bridge execution enabled", FactStatus.INFO,
   93                                "yes" if bridge.execution_enabled else "no", "Booster bridge status (reported, not decided here)"))
   94      else:
   95          facts.append(unknown_fact("application_state", "Application state", "No current bridge status"))
   96      return facts
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 robot-reported safety facts (Stage 24): observation only. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Only what the Booster robot and its application already publish and the | Statement / continuation | Contributes Only what the Booster robot and its application already publish and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | dashboard already reads (``StatusService.snapshot()``): | Statement / continuation | Contributes dashboard already reads (``StatusService.snapshot()``): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | fall state           /fall_down (robot)                               event topic | Statement / continuation | Contributes fall state /fall_down (robot) event topic to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | robot mode           /robot_states (robot) | Statement / continuation | Contributes robot mode /robot_states (robot) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | teleop core          /booster_t2/teleop/status (Booster teleop core): stop required, | Statement / continuation | Contributes teleop core /booster_t2/teleop/status (Booster teleop core): stop required, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | watchdog, limits, deadman, dry-run only | Statement / continuation | Contributes watchdog, limits, deadman, dry-run only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | application / bridge /booster_t2/bridge/status: application state, execution enabled | Statement / continuation | Contributes application / bridge /booster_t2/bridge/status: application state, execution enabled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | No emergency-stop or joint-limit state exists in this project's interfaces, so | Statement / continuation | Contributes No emergency-stop or joint-limit state exists in this project's interfaces, so to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | none is reported. Missing or stale reports are UNKNOWN. Mock-feed facts are | Statement / continuation | Contributes none is reported. Missing or stale reports are UNKNOWN. Mock-feed facts are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | marked simulated. | Statement / continuation | Contributes marked simulated. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from app.models.safety import FactSource, FactStatus, SafetyFact, unknown_fact | Python import | from app.models.safety import FactSource, FactStatus, SafetyFact, unknown_fact | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.status import ApplicationState, DashboardSnapshot, DataSource, Freshness | Python import | from app.models.status import ApplicationState, DashboardSnapshot, DataSource, Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | _FALL = {"IS_READY": FactStatus.OK, "IS_FALLING": FactStatus.FAULT, "HAS_FALLEN": FactStatus.FAULT} | Assignment / annotation | Updates _FALL from {'IS_READY': FactStatus.OK, 'IS_FALLING': FactStatus.FAULT, 'HAS_FALLEN': FactStatus.FAULT}. | Evaluated in module / file scope; state changes may affect later calls. | _FALL |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def _live(f: Freshness) -&gt; bool: | Function definition | Binds _live with arguments f: Freshness . | Defines the callable during module or class initialization; body runs on invocation. | _live |
| 28 | return f.received and not f.stale | Return | Exits with f.received and (not f.stale). | Control and any result return to the caller. | Caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | def booster_safety_facts(snap: Optional[DashboardSnapshot]) -&gt; list[SafetyFact]: | Function definition | Binds booster_safety_facts with arguments snap: Optional[DashboardSnapshot] . | Defines the callable during module or class initialization; body runs on invocation. | booster_safety_facts |
| 32 | if snap is None: | Conditional | Checks snap is None. | Only the matching branch executes in booster_safety_facts. | Branch body |
| 33 | return [unknown_fact("robot_safety_state", "Robot-reported safety state", "Booster T2 feed not attached in this backend")] | Return | Exits with [unknown_fact('robot_safety_state', 'Robot-reported safety state', 'Booster T2 feed not attached in this backend')]. | Control and any result return to the caller. | Caller |
| 34 | sim = snap.source == DataSource.MOCK | Assignment / annotation | Updates sim from snap.source == DataSource.MOCK. | Evaluated in booster_safety_facts; state changes may affect later calls. | sim |
| 35 | prefix = "Simulated (mock feed): " if sim else "" | Assignment / annotation | Updates prefix from 'Simulated (mock feed): ' if sim else ''. | Evaluated in booster_safety_facts; state changes may affect later calls. | prefix |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def fact(key: str, label: str, status: FactStatus, value: Optional[str], detail: str, freshness: Optional[Freshness] = None) -&gt; SafetyFact: | Function definition | Binds fact with arguments key: str, label: str, status: FactStatus, value: Optional[str], detail: str, freshness: Optional[Freshness]=None . | Defines the callable during module or class initialization; body runs on invocation. | fact |
| 38 | return SafetyFact(key=key, label=label, source=FactSource.ROBOT, status=status, value=value, | Return | Exits with SafetyFact(key=key, label=label, source=FactSource.ROBOT, status=status, value=value, detail=prefix + detail, freshness=freshness, simulated=sim). | Control and any result return to the caller. | Caller |
| 39 | detail=prefix + detail, freshness=freshness, simulated=sim) | Statement / continuation | Contributes detail=prefix + detail, freshness=freshness, simulated=sim) to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts.fact; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | rs = snap.robot_state | Assignment / annotation | Updates rs from snap.robot_state. | Evaluated in booster_safety_facts; state changes may affect later calls. | rs |
| 42 | topics = {t.key: t for t in rs.topics} | Assignment / annotation | Updates topics from {t.key: t for t in rs.topics}. | Evaluated in booster_safety_facts; state changes may affect later calls. | topics |
| 43 | facts: list[SafetyFact] = [] | Assignment / annotation | Updates facts from []. | Evaluated in booster_safety_facts; state changes may affect later calls. | facts |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | fall = topics["fall_down"] | Assignment / annotation | Updates fall from topics['fall_down']. | Evaluated in booster_safety_facts; state changes may affect later calls. | fall |
| 46 | if fall.freshness.received and rs.fall_state: | Conditional | Checks fall.freshness.received and rs.fall_state. | Only the matching branch executes in booster_safety_facts. | Branch body |
| 47 | facts.append(fact("fall_state", "Fall state", _FALL.get(rs.fall_state, FactStatus.WARNING), rs.fall_state, | Function or method call | Applies facts.append to fact('fall_state', 'Fall state', _FALL.get(rs.fall_state, FactStatus.WARNING), rs.fall_state, f'Robot fall detector ({fall.topic})', fall.freshn…. | Runs when booster_safety_facts reaches the expression. | facts.append |
| 48 | f"Robot fall detector ({fall.topic})", fall.freshness)) | Statement / continuation | Contributes f"Robot fall detector ({fall.topic})", fall.freshness)) to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 49 | if rs.recovery_available is not None: | Conditional | Checks rs.recovery_available is not None. | Only the matching branch executes in booster_safety_facts. | Branch body |
| 50 | facts.append(fact("recovery_available", "Recovery available", FactStatus.INFO, | Function or method call | Applies facts.append to fact('recovery_available', 'Recovery available', FactStatus.INFO, 'yes' if rs.recovery_available else 'no', f'Robot fall detector ({fall.topic})…. | Runs when booster_safety_facts reaches the expression. | facts.append |
| 51 | "yes" if rs.recovery_available else "no", f"Robot fall detector ({fall.topic})")) | Statement / continuation | Contributes "yes" if rs.recovery_available else "no", f"Robot fall detector ({fall.topic})")) to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 52 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 53 | facts.append(unknown_fact("fall_state", "Fall state", f"No report on {fall.topic}")) | Function or method call | Applies facts.append to unknown_fact('fall_state', 'Fall state', f'No report on {fall.topic}'). | Runs when booster_safety_facts reaches the expression. | facts.append |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | states = topics["robot_states"] | Assignment / annotation | Updates states from topics['robot_states']. | Evaluated in booster_safety_facts; state changes may affect later calls. | states |
| 56 | if _live(states.freshness) and rs.mode: | Conditional | Checks _live(states.freshness) and rs.mode. | Only the matching branch executes in booster_safety_facts. | Branch body |
| 57 | facts.append(fact("robot_mode", "Robot mode", FactStatus.INFO, rs.mode, f"Robot state ({states.topic})", states.freshness)) | Function or method call | Applies facts.append to fact('robot_mode', 'Robot mode', FactStatus.INFO, rs.mode, f'Robot state ({states.topic})', states.freshness). | Runs when booster_safety_facts reaches the expression. | facts.append |
| 58 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 59 | facts.append(unknown_fact("robot_mode", "Robot mode", f"No current report on {states.topic}")) | Function or method call | Applies facts.append to unknown_fact('robot_mode', 'Robot mode', f'No current report on {states.topic}'). | Runs when booster_safety_facts reaches the expression. | facts.append |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | teleop = snap.teleop | Assignment / annotation | Updates teleop from snap.teleop. | Evaluated in booster_safety_facts; state changes may affect later calls. | teleop |
| 62 | if _live(teleop.freshness): | Conditional | Checks _live(teleop.freshness). | Only the matching branch executes in booster_safety_facts. | Branch body |
| 63 | core = "Booster teleop core status" | Assignment / annotation | Updates core from 'Booster teleop core status'. | Evaluated in booster_safety_facts; state changes may affect later calls. | core |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | def flag(key: str, label: str, value: Optional[bool], good: bool, detail: str) -&gt; SafetyFact: | Function definition | Binds flag with arguments key: str, label: str, value: Optional[bool], good: bool, detail: str . | Defines the callable during module or class initialization; body runs on invocation. | flag |
| 66 | if value is None: | Conditional | Checks value is None. | Only the matching branch executes in booster_safety_facts.flag. | Branch body |
| 67 | return unknown_fact(key, label, f"{core}: not reported") | Return | Exits with unknown_fact(key, label, f'{core}: not reported'). | Control and any result return to the caller. | Caller |
| 68 | return fact(key, label, FactStatus.OK if value == good else FactStatus.WARNING, "yes" if value else "no", detail, teleop.freshness) | Return | Exits with fact(key, label, FactStatus.OK if value == good else FactStatus.WARNING, 'yes' if value else 'no', detail, teleop.freshness). | Control and any result return to the caller. | Caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | facts += [ | Assignment / annotation | Updates facts from [flag('teleop_stop_required', 'Teleop stop required', teleop.stop_required, False, f'{core}: {teleop.reason}' if teleop.reason else core), flag('teleop_watchdo…. | Evaluated in booster_safety_facts; state changes may affect later calls. | facts |
| 71 | flag("teleop_stop_required", "Teleop stop required", teleop.stop_required, False, | Function or method call | Applies flag to 'teleop_stop_required', 'Teleop stop required', teleop.stop_required, False, f'{core}: {teleop.reason}' if teleop.reason else core. | Runs when booster_safety_facts reaches the expression. | flag |
| 72 | f"{core}: {teleop.reason}" if teleop.reason else core), | Statement / continuation | Contributes f"{core}: {teleop.reason}" if teleop.reason else core), to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 73 | flag("teleop_watchdog", "Teleop command watchdog", teleop.watchdog_ok, True, f"{core}: command freshness watchdog"), | Function or method call | Applies flag to 'teleop_watchdog', 'Teleop command watchdog', teleop.watchdog_ok, True, f'{core}: command freshness watchdog'. | Runs when booster_safety_facts reaches the expression. | flag |
| 74 | flag("teleop_limits", "Teleop velocity limits", teleop.limits_ok, True, f"{core}: command within limits"), | Function or method call | Applies flag to 'teleop_limits', 'Teleop velocity limits', teleop.limits_ok, True, f'{core}: command within limits'. | Runs when booster_safety_facts reaches the expression. | flag |
| 75 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | if teleop.deadman is not None: | Conditional | Checks teleop.deadman is not None. | Only the matching branch executes in booster_safety_facts. | Branch body |
| 77 | facts.append(fact("teleop_deadman", "Deadman held", FactStatus.INFO, "yes" if teleop.deadman else "no", core, teleop.freshness)) | Function or method call | Applies facts.append to fact('teleop_deadman', 'Deadman held', FactStatus.INFO, 'yes' if teleop.deadman else 'no', core, teleop.freshness). | Runs when booster_safety_facts reaches the expression. | facts.append |
| 78 | if teleop.dry_run_only is not None: | Conditional | Checks teleop.dry_run_only is not None. | Only the matching branch executes in booster_safety_facts. | Branch body |
| 79 | facts.append(fact("teleop_dry_run_only", "Teleop core dry run only", FactStatus.INFO, | Function or method call | Applies facts.append to fact('teleop_dry_run_only', 'Teleop core dry run only', FactStatus.INFO, 'yes' if teleop.dry_run_only else 'no', f'{core}: commands are evaluate…. | Runs when booster_safety_facts reaches the expression. | facts.append |
| 80 | "yes" if teleop.dry_run_only else "no", f"{core}: commands are evaluated, not executed, while yes")) | Statement / continuation | Contributes "yes" if teleop.dry_run_only else "no", f"{core}: commands are evaluated, not executed, while yes")) to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 81 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 82 | facts.append(unknown_fact("teleop_core", "Teleop core status", "No current teleop core status")) | Function or method call | Applies facts.append to unknown_fact('teleop_core', 'Teleop core status', 'No current teleop core status'). | Runs when booster_safety_facts reaches the expression. | facts.append |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | bridge = snap.bridge | Assignment / annotation | Updates bridge from snap.bridge. | Evaluated in booster_safety_facts; state changes may affect later calls. | bridge |
| 85 | if _live(bridge.freshness) and bridge.application_state != ApplicationState.UNKNOWN: | Conditional | Checks _live(bridge.freshness) and bridge.application_state != ApplicationState.UNKNOWN. | Only the matching branch executes in booster_safety_facts. | Branch body |
| 86 | app_status = {ApplicationState.ERROR: FactStatus.FAULT, ApplicationState.SHUTDOWN: FactStatus.WARNING}.get( | Assignment / annotation | Updates app_status from {ApplicationState.ERROR: FactStatus.FAULT, ApplicationState.SHUTDOWN: FactStatus.WARNING}.get(bridge.application_state, FactStatus.INFO). | Evaluated in booster_safety_facts; state changes may affect later calls. | app_status |
| 87 | bridge.application_state, FactStatus.INFO | Statement / continuation | Contributes bridge.application_state, FactStatus.INFO to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 88 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | facts.append(fact("application_state", "Application state", app_status, bridge.application_state.value, | Function or method call | Applies facts.append to fact('application_state', 'Application state', app_status, bridge.application_state.value, 'Booster application state machine (bridge status)', …. | Runs when booster_safety_facts reaches the expression. | facts.append |
| 90 | "Booster application state machine (bridge status)", bridge.freshness)) | Statement / continuation | Contributes "Booster application state machine (bridge status)", bridge.freshness)) to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 91 | if bridge.execution_enabled is not None: | Conditional | Checks bridge.execution_enabled is not None. | Only the matching branch executes in booster_safety_facts. | Branch body |
| 92 | facts.append(fact("bridge_execution_enabled", "Bridge execution enabled", FactStatus.INFO, | Function or method call | Applies facts.append to fact('bridge_execution_enabled', 'Bridge execution enabled', FactStatus.INFO, 'yes' if bridge.execution_enabled else 'no', 'Booster bridge statu…. | Runs when booster_safety_facts reaches the expression. | facts.append |
| 93 | "yes" if bridge.execution_enabled else "no", "Booster bridge status (reported, not decided here)")) | Statement / continuation | Contributes "yes" if bridge.execution_enabled else "no", "Booster bridge status (reported, not decided here)")) to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 94 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in booster_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 95 | facts.append(unknown_fact("application_state", "Application state", "No current bridge status")) | Function or method call | Applies facts.append to unknown_fact('application_state', 'Application state', 'No current bridge status'). | Runs when booster_safety_facts reaches the expression. | facts.append |
| 96 | return facts | Return | Exits with facts. | Control and any result return to the caller. | Caller |

<a id="f-a1665fa4cc1ec5"></a>

#### 10.314 Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py

- Package and format — · python · dashboard Python service. 278 lines.
- Role Booster T2 sensors in the common model (Stage 23)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](part_037.md#f-2c0b4738934fe0), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions _body_group L81, _reason L85, _joint L95, _temperatures L108, _devices L125, _not_attached L135, booster_sensor_snapshot L149, _source L269, from_topic L165.

**Original source with line numbers**

```python
    1  """Booster T2 sensors in the common model (Stage 23).
    2  
    3  Translates what ``StatusService.snapshot()`` already reads from the robot's
    4  ROS 2 topics (``robot_translator``: /low_state, /odometer, /fall_down and the
    5  battery republished by booster_t2_actions_node, with their Stage 11
    6  freshness) into the robot-neutral ``SensorSnapshot``; cameras, depth and the
    7  microphone come from the streams the adapter already relays (Teleop,
    8  Perception). No second stale calculation, no value invented: groups the
    9  Booster interfaces do not carry are NOT_REPORTED with the reason. Compute is
   10  filled in by the sensor service with the dashboard computer's own load.
   11  
   12  Booster-only detail stays Booster's: the T2 joint layout and body groups,
   13  per-joint lost-packet counters (joint ``extensions``), the motor summary
   14  (``extensions["booster_t2"]``) and the fall detector (``robot_specific``).
   15  """
   16  
   17  from __future__ import annotations
   18  
   19  from typing import Optional
   20  
   21  from app.models.audio import AudioStatus
   22  from app.models.cameras import CameraList
   23  from app.models.robots import CapabilitySupport
   24  from app.models.sensors import (
   25      BatteryValues,
   26      ImuValues,
   27      JointReading,
   28      JointValues,
   29      NetworkValues,
   30      OdometryValues,
   31      Orientation,
   32      RobotSensor,
   33      SensorGroup,
   34      SensorOrigin,
   35      SensorSnapshot,
   36      SensorSource,
   37      SensorState,
   38      TemperatureReading,
   39      TemperatureValues,
   40      Vector3,
   41  )
   42  from app.models.status import DashboardSnapshot, DataSource, Freshness, JointState, RobotTopicStatus, SubsystemState
   43  from app.robots.sensors import audio_group, camera_groups, component, group, not_reported, number, snapshot, state_from
   44  
   45  BOOSTER_T2_ID = "booster_t2"
   46  
   47  # Body parts by index in the SDK T2 layout (JointIndexWith7DofArm); only used when that layout is recognised.
   48  T2_BODY_GROUPS: tuple[tuple[str, int, int], ...] = (
   49      ("Head", 0, 1),
   50      ("Left Arm", 2, 8),
   51      ("Right Arm", 9, 15),
   52      ("Waist", 16, 16),
   53      ("Left Leg", 17, 22),
   54      ("Right Leg", 23, 28),
   55  )
   56  
   57  NOT_REPORTED = {
   58      "compute": "the Booster SDK publishes no CPU / GPU load or temperature",
   59      "contact": "No foot-contact or force / torque topic in the Booster SDK or ROS 2 interface",
   60      "lidar": "No LiDAR configured (optional equipment)",
   61  }
   62  # Streams the adapter relays itself; read when it passes them in.
   63  NOT_READ = {
   64      "cameras": "Camera streams were not read for this snapshot",
   65      "depth": "Camera streams were not read for this snapshot",
   66      "audio": "The microphone status was not read for this snapshot",
   67  }
   68  BATTERY_HELP = "start booster_t2_actions_node (it republishes the SDK's rt/battery_state)"
   69  CAMERAS = ("Head stereo camera", "Waist stereo camera")
   70  
   71  # Booster's network subsystem health (derive_health) -> sensor state.
   72  _NETWORK = {
   73      SubsystemState.OK: SensorState.LIVE,
   74      SubsystemState.MOCK: SensorState.LIVE,
   75      SubsystemState.DEGRADED: SensorState.LIVE,
   76      SubsystemState.STALE: SensorState.STALE,
   77      SubsystemState.ERROR: SensorState.ERROR,
   78  }
   79  
   80  
   81  def _body_group(index: int) -> Optional[str]:
   82      return next((name for name, first, last in T2_BODY_GROUPS if first <= index <= last), None)
   83  
   84  
   85  def _reason(state: SensorState, topic: RobotTopicStatus) -> str:
   86      if state == SensorState.ERROR:
   87          return f"{topic.topic}: {topic.error}"
   88      if state == SensorState.NO_DATA:
   89          return f"No data on {topic.topic}"
   90      if state == SensorState.STALE:
   91          return f"{topic.topic}: last update {topic.freshness.age_ms} ms ago (stale after {topic.freshness.stale_after_ms} ms)"
   92      return ""
   93  
   94  
   95  def _joint(j: JointState, named: bool) -> JointReading:
   96      return JointReading(
   97          name=j.name if j.name else f"joint {j.index}",
   98          index=j.index,
   99          group=_body_group(j.index) if named else None,
  100          position=number(j.q),
  101          velocity=number(j.dq),
  102          effort=number(j.tau),
  103          temperature_c=number(j.temp_c),
  104          extensions={"lost": j.lost} if j.lost is not None else {},
  105      )
  106  
  107  
  108  def _temperatures(joints: list[JointReading]) -> Optional[TemperatureValues]:
  109      readings = [
  110          TemperatureReading(name=j.name, celsius=j.temperature_c, kind="motor", group=j.group)
  111          for j in joints
  112          if j.temperature_c is not None
  113      ]
  114      if not readings:
  115          return None
  116      hottest = max(readings, key=lambda r: r.celsius)
  117      return TemperatureValues(
  118          readings=readings,
  119          max_c=hottest.celsius,
  120          mean_c=round(sum(r.celsius for r in readings) / len(readings), 2),
  121          hottest=hottest.name,
  122      )
  123  
  124  
  125  def _devices(cameras: Optional[CameraList], audio: Optional[AudioStatus], origin: SensorOrigin) -> dict[str, SensorGroup]:
  126      out = {key: group(key, SensorState.UNAVAILABLE, reason=reason, devices=CAMERAS if key == "cameras" else ())
  127             for key, reason in NOT_READ.items()}
  128      if cameras is not None:
  129          out.update(camera_groups(cameras, origin, hardware=CAMERAS))
  130      if audio is not None:
  131          out["audio"] = audio_group(audio, origin)
  132      return out
  133  
  134  
  135  def _not_attached(capability: CapabilitySupport) -> SensorSnapshot:
  136      why = "Booster T2 feed not attached in this backend: no robot topics are read"
  137      unavailable = {key: group(key, SensorState.UNAVAILABLE, reason=why, devices=CAMERAS if key == "cameras" else ())
  138                     for key in ("joints", "imu", "temperatures", "network", "odometry", "battery", "cameras", "depth", "audio")}
  139      return snapshot(
  140          BOOSTER_T2_ID,
  141          capability,
  142          SensorOrigin.NONE,
  143          {**unavailable, **{key: not_reported(key, reason, CAMERAS if key == "cameras" else ()) for key, reason in NOT_REPORTED.items()}},
  144          detail=why,
  145          robot_specific=[RobotSensor(key="fall_detection", label="Fall detection", state=SensorState.UNAVAILABLE, detail=why)],
  146      )
  147  
  148  
  149  def booster_sensor_snapshot(snap: Optional[DashboardSnapshot], capability: CapabilitySupport,
  150                              cameras: Optional[CameraList] = None, audio: Optional[AudioStatus] = None) -> SensorSnapshot:
  151      """The common sensor snapshot from Booster's own snapshot; None = no feed attached.
  152  
  153      ``cameras`` / ``audio`` are the adapter's own camera list and microphone status (not monitored).
  154      """
  155      if snap is None:
  156          return _not_attached(capability)
  157      if snap.robot_id != BOOSTER_T2_ID:
  158          raise ValueError(f"Booster sensor mapping got a snapshot of {snap.robot_id}")
  159      origin = SensorOrigin.MOCK if snap.source == DataSource.MOCK else SensorOrigin.ROBOT
  160      rs = snap.robot_state
  161      topics = {t.key: t for t in rs.topics}
  162      low = topics["low_state"]
  163      low_state = state_from(low.freshness, low.error)
  164  
  165      def from_topic(key: str, topic: RobotTopicStatus, values, empty: str) -> SensorGroup:  # type: ignore[no-untyped-def]
  166          state = state_from(topic.freshness, topic.error)
  167          reason = _reason(state, topic)
  168          if state in (SensorState.LIVE, SensorState.STALE) and values is None:
  169              state, reason = SensorState.NO_DATA, empty
  170          return group(key, state, values=values, freshness=topic.freshness, source=topic.topic, origin=origin, reason=reason)
  171  
  172      named = rs.joint_layout is not None
  173      joints = [_joint(j, named) for j in rs.joints]
  174      joint_values = (
  175          JointValues(joints=joints, layout=rs.joint_layout, expected_count=len(joints) if named else None) if joints else None
  176      )
  177  
  178      imu = rs.imu
  179      imu_values = (
  180          ImuValues(
  181              orientation=Orientation(roll=number(imu.roll), pitch=number(imu.pitch), yaw=number(imu.yaw)),
  182              angular_velocity=Vector3(x=component(imu.gyro, 0), y=component(imu.gyro, 1), z=component(imu.gyro, 2), unit="rad/s")
  183              if imu.gyro else None,
  184              linear_acceleration=Vector3(x=component(imu.acc, 0), y=component(imu.acc, 1), z=component(imu.acc, 2), unit="m/s²")
  185              if imu.acc else None,
  186              frame="body",
  187          )
  188          if imu is not None
  189          else None
  190      )
  191  
  192      odo = rs.odometry
  193      odo_topic = topics["odometer"]
  194      odometry_values = OdometryValues(x=number(odo.x), y=number(odo.y), yaw=number(odo.theta), frame="odom") if odo is not None else None
  195  
  196      network = next((h for h in snap.health if h.key == "network"), None)
  197      net_state = _NETWORK.get(network.state, SensorState.NO_DATA) if network is not None else SensorState.NO_DATA
  198      network_group = group(
  199          "network",
  200          net_state,
  201          values=NetworkValues(
  202              transport="mock feed" if origin == SensorOrigin.MOCK else "ROS 2 / DDS",
  203              link=rs.link.state.value,
  204              detail=network.detail if network is not None else rs.link.detail,
  205          ),
  206          freshness=low.freshness,
  207          source="robot DDS traffic",
  208          origin=origin,
  209          reason="" if net_state == SensorState.LIVE else (network.detail if network is not None else "No network health"),
  210      )
  211  
  212      battery_topic = topics.get("battery")
  213      bat = rs.battery
  214      battery_values = (
  215          BatteryValues(percent=number(bat.percent), voltage_v=number(bat.voltage_v), current_a=number(bat.current_a),
  216                        temperature_c=number(bat.temperature_c), charging=bat.charging)
  217          if bat is not None else None
  218      )
  219      if battery_topic is not None:
  220          battery_group = from_topic("battery", battery_topic, battery_values, f"{battery_topic.topic} carries no battery values")
  221          if battery_group.state == SensorState.NO_DATA and origin == SensorOrigin.ROBOT:
  222              battery_group = battery_group.model_copy(update={"reason": f"{battery_group.reason}: {BATTERY_HELP}"})
  223      else:
  224          battery_group = group("battery", SensorState.UNAVAILABLE, reason="The battery topic is not read by this feed")
  225  
  226      fall = topics["fall_down"]
  227      fall_state = state_from(fall.freshness, fall.error)
  228      if fall_state in (SensorState.LIVE, SensorState.STALE) and rs.fall_state is None:
  229          fall_state = SensorState.NO_DATA
  230      recovery = {True: "recovery available", False: "no recovery available"}.get(rs.recovery_available, "")  # type: ignore[arg-type]
  231  
  232      return snapshot(
  233          BOOSTER_T2_ID,
  234          capability,
  235          origin,
  236          {
  237              "joints": from_topic("joints", low, joint_values, f"{low.topic} carries no joints"),
  238              "imu": from_topic("imu", low, imu_values, f"{low.topic} carries no IMU"),
  239              "temperatures": from_topic("temperatures", low, _temperatures(joints), f"{low.topic} carries no motor temperatures"),
  240              "odometry": from_topic("odometry", odo_topic, odometry_values, f"{odo_topic.topic} carries no pose"),
  241              "network": network_group,
  242              "battery": battery_group,
  243              **_devices(cameras, audio, origin),
  244              **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()},
  245          },
  246          detail="Mock feed: simulated robot topics" if origin == SensorOrigin.MOCK else f"Booster T2 ROS 2 topics ({low_state.value.lower()})",
  247          robot_specific=[
  248              RobotSensor(
  249                  key="fall_detection",
  250                  label="Fall detection",
  251                  state=fall_state,
  252                  value=rs.fall_state if fall_state in (SensorState.LIVE, SensorState.STALE) else None,
  253                  detail=recovery if fall_state in (SensorState.LIVE, SensorState.STALE) else _reason(fall_state, fall),
  254                  freshness=fall.freshness,
  255                  source=fall.topic,
  256                  origin=origin,
  257              )
  258          ],
  259          sources=[_source(t) for t in rs.topics],
  260          extensions={
  261              BOOSTER_T2_ID: {
  262                  "joint_layout": rs.joint_layout,
  263                  "motors": rs.motors.model_dump(mode="json") if rs.motors is not None else None,
  264              }
  265          },
  266      )
  267  
  268  
  269  def _source(topic: RobotTopicStatus) -> SensorSource:
  270      fresh: Freshness = topic.freshness
  271      return SensorSource(
  272          key=topic.key,
  273          name=topic.topic,
  274          state=state_from(fresh, topic.error),
  275          rate_hz=topic.rate_hz,
  276          freshness=fresh,
  277          error=topic.error,
  278      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 sensors in the common model (Stage 23). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Translates what ``StatusService.snapshot()`` already reads from the robot's | Statement / continuation | Contributes Translates what ``StatusService.snapshot()`` already reads from the robot's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ROS 2 topics (``robot_translator``: /low_state, /odometer, /fall_down and the | Statement / continuation | Contributes ROS 2 topics (``robot_translator``: /low_state, /odometer, /fall_down and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | battery republished by booster_t2_actions_node, with their Stage 11 | Statement / continuation | Contributes battery republished by booster_t2_actions_node, with their Stage 11 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | freshness) into the robot-neutral ``SensorSnapshot``; cameras, depth and the | Statement / continuation | Contributes freshness) into the robot-neutral ``SensorSnapshot``; cameras, depth and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | microphone come from the streams the adapter already relays (Teleop, | Statement / continuation | Contributes microphone come from the streams the adapter already relays (Teleop, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | Perception). No second stale calculation, no value invented: groups the | Statement / continuation | Contributes Perception). No second stale calculation, no value invented: groups the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | Booster interfaces do not carry are NOT_REPORTED with the reason. Compute is | Statement / continuation | Contributes Booster interfaces do not carry are NOT_REPORTED with the reason. Compute is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | filled in by the sensor service with the dashboard computer's own load. | Statement / continuation | Contributes filled in by the sensor service with the dashboard computer's own load. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | Booster-only detail stays Booster's: the T2 joint layout and body groups, | Statement / continuation | Contributes Booster-only detail stays Booster's: the T2 joint layout and body groups, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | per-joint lost-packet counters (joint ``extensions``), the motor summary | Statement / continuation | Contributes per-joint lost-packet counters (joint ``extensions``), the motor summary to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | (``extensions["booster_t2"]``) and the fall detector (``robot_specific``). | Statement / continuation | Contributes (``extensions["booster_t2"]``) and the fall detector (``robot_specific``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from app.models.audio import AudioStatus | Python import | from app.models.audio import AudioStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.cameras import CameraList | Python import | from app.models.cameras import CameraList | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.models.robots import CapabilitySupport | Python import | from app.models.robots import CapabilitySupport | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.sensors import ( | Python import | from app.models.sensors import BatteryValues, ImuValues, JointReading, JointValues, NetworkValues, OdometryValues, Orientation, RobotSensor, SensorGroup, SensorOrigin, Sensor… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | BatteryValues, | Statement / continuation | Contributes BatteryValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ImuValues, | Statement / continuation | Contributes ImuValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | JointReading, | Statement / continuation | Contributes JointReading, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | JointValues, | Statement / continuation | Contributes JointValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | NetworkValues, | Statement / continuation | Contributes NetworkValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | OdometryValues, | Statement / continuation | Contributes OdometryValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | Orientation, | Statement / continuation | Contributes Orientation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | RobotSensor, | Statement / continuation | Contributes RobotSensor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | SensorGroup, | Statement / continuation | Contributes SensorGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | SensorOrigin, | Statement / continuation | Contributes SensorOrigin, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | SensorSnapshot, | Statement / continuation | Contributes SensorSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | SensorSource, | Statement / continuation | Contributes SensorSource, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | SensorState, | Statement / continuation | Contributes SensorState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | TemperatureReading, | Statement / continuation | Contributes TemperatureReading, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | TemperatureValues, | Statement / continuation | Contributes TemperatureValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | Vector3, | Statement / continuation | Contributes Vector3, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | from app.models.status import DashboardSnapshot, DataSource, Freshness, JointState, RobotTopicStatus, SubsystemState | Python import | from app.models.status import DashboardSnapshot, DataSource, Freshness, JointState, RobotTopicStatus, SubsystemState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 | from app.robots.sensors import audio_group, camera_groups, component, group, not_reported, number, snapshot, state_from | Python import | from app.robots.sensors import audio_group, camera_groups, component, group, not_reported, number, snapshot, state_from | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | BOOSTER_T2_ID = "booster_t2" | Assignment / annotation | Updates BOOSTER_T2_ID from 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_T2_ID |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | # Body parts by index in the SDK T2 layout (JointIndexWith7DofArm); only used when that layout is recognised. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | T2_BODY_GROUPS: tuple[tuple[str, int, int], ...] = ( | Assignment / annotation | Updates T2_BODY_GROUPS from (('Head', 0, 1), ('Left Arm', 2, 8), ('Right Arm', 9, 15), ('Waist', 16, 16), ('Left Leg', 17, 22), ('Right Leg', 23, 28)). | Evaluated in module / file scope; state changes may affect later calls. | T2_BODY_GROUPS |
| 49 | ("Head", 0, 1), | Statement / continuation | Contributes ("Head", 0, 1), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | ("Left Arm", 2, 8), | Statement / continuation | Contributes ("Left Arm", 2, 8), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | ("Right Arm", 9, 15), | Statement / continuation | Contributes ("Right Arm", 9, 15), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ("Waist", 16, 16), | Statement / continuation | Contributes ("Waist", 16, 16), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | ("Left Leg", 17, 22), | Statement / continuation | Contributes ("Left Leg", 17, 22), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | ("Right Leg", 23, 28), | Statement / continuation | Contributes ("Right Leg", 23, 28), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | NOT_REPORTED = { | Assignment / annotation | Updates NOT_REPORTED from {'compute': 'the Booster SDK publishes no CPU / GPU load or temperature', 'contact': 'No foot-contact or force / torque topic in the Booster SDK or ROS 2 inter…. | Evaluated in module / file scope; state changes may affect later calls. | NOT_REPORTED |
| 58 | "compute": "the Booster SDK publishes no CPU / GPU load or temperature", | Statement / continuation | Contributes "compute": "the Booster SDK publishes no CPU / GPU load or temperature", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | "contact": "No foot-contact or force / torque topic in the Booster SDK or ROS 2 interface", | Statement / continuation | Contributes "contact": "No foot-contact or force / torque topic in the Booster SDK or ROS 2 interface", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | "lidar": "No LiDAR configured (optional equipment)", | Statement / continuation | Contributes "lidar": "No LiDAR configured (optional equipment)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | # Streams the adapter relays itself; read when it passes them in. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | NOT_READ = { | Assignment / annotation | Updates NOT_READ from {'cameras': 'Camera streams were not read for this snapshot', 'depth': 'Camera streams were not read for this snapshot', 'audio': 'The microphone status was no…. | Evaluated in module / file scope; state changes may affect later calls. | NOT_READ |
| 64 | "cameras": "Camera streams were not read for this snapshot", | Statement / continuation | Contributes "cameras": "Camera streams were not read for this snapshot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "depth": "Camera streams were not read for this snapshot", | Statement / continuation | Contributes "depth": "Camera streams were not read for this snapshot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "audio": "The microphone status was not read for this snapshot", | Statement / continuation | Contributes "audio": "The microphone status was not read for this snapshot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | BATTERY_HELP = "start booster_t2_actions_node (it republishes the SDK's rt/battery_state)" | Assignment / annotation | Updates BATTERY_HELP from "start booster_t2_actions_node (it republishes the SDK's rt/battery_state)". | Evaluated in module / file scope; state changes may affect later calls. | BATTERY_HELP |
| 69 | CAMERAS = ("Head stereo camera", "Waist stereo camera") | Assignment / annotation | Updates CAMERAS from ('Head stereo camera', 'Waist stereo camera'). | Evaluated in module / file scope; state changes may affect later calls. | CAMERAS |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # Booster's network subsystem health (derive_health) -&gt; sensor state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | _NETWORK = { | Assignment / annotation | Updates _NETWORK from {SubsystemState.OK: SensorState.LIVE, SubsystemState.MOCK: SensorState.LIVE, SubsystemState.DEGRADED: SensorState.LIVE, SubsystemState.STALE: SensorState.STALE…. | Evaluated in module / file scope; state changes may affect later calls. | _NETWORK |
| 73 | SubsystemState.OK: SensorState.LIVE, | Statement / continuation | Contributes SubsystemState.OK: SensorState.LIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | SubsystemState.MOCK: SensorState.LIVE, | Statement / continuation | Contributes SubsystemState.MOCK: SensorState.LIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | SubsystemState.DEGRADED: SensorState.LIVE, | Statement / continuation | Contributes SubsystemState.DEGRADED: SensorState.LIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | SubsystemState.STALE: SensorState.STALE, | Statement / continuation | Contributes SubsystemState.STALE: SensorState.STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | SubsystemState.ERROR: SensorState.ERROR, | Statement / continuation | Contributes SubsystemState.ERROR: SensorState.ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def _body_group(index: int) -&gt; Optional[str]: | Function definition | Binds _body_group with arguments index: int . | Defines the callable during module or class initialization; body runs on invocation. | _body_group |
| 82 | return next((name for name, first, last in T2_BODY_GROUPS if first &lt;= index &lt;= last), None) | Return | Exits with next((name for name, first, last in T2_BODY_GROUPS if first &lt;= index &lt;= last), None). | Control and any result return to the caller. | Caller |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def _reason(state: SensorState, topic: RobotTopicStatus) -&gt; str: | Function definition | Binds _reason with arguments state: SensorState, topic: RobotTopicStatus . | Defines the callable during module or class initialization; body runs on invocation. | _reason |
| 86 | if state == SensorState.ERROR: | Conditional | Checks state == SensorState.ERROR. | Only the matching branch executes in _reason. | Branch body |
| 87 | return f"{topic.topic}: {topic.error}" | Return | Exits with f'{topic.topic}: {topic.error}'. | Control and any result return to the caller. | Caller |
| 88 | if state == SensorState.NO_DATA: | Conditional | Checks state == SensorState.NO_DATA. | Only the matching branch executes in _reason. | Branch body |
| 89 | return f"No data on {topic.topic}" | Return | Exits with f'No data on {topic.topic}'. | Control and any result return to the caller. | Caller |
| 90 | if state == SensorState.STALE: | Conditional | Checks state == SensorState.STALE. | Only the matching branch executes in _reason. | Branch body |
| 91 | return f"{topic.topic}: last update {topic.freshness.age_ms} ms ago (stale after {topic.freshness.stale_after_ms} ms)" | Return | Exits with f'{topic.topic}: last update {topic.freshness.age_ms} ms ago (stale after {topic.freshness.stale_after_ms} ms)'. | Control and any result return to the caller. | Caller |
| 92 | return "" | Return | Exits with ''. | Control and any result return to the caller. | Caller |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def _joint(j: JointState, named: bool) -&gt; JointReading: | Function definition | Binds _joint with arguments j: JointState, named: bool . | Defines the callable during module or class initialization; body runs on invocation. | _joint |
| 96 | return JointReading( | Return | Exits with JointReading(name=j.name if j.name else f'joint {j.index}', index=j.index, group=_body_group(j.index) if named else None, position=number(j.q), …. | Control and any result return to the caller. | Caller |
| 97 | name=j.name if j.name else f"joint {j.index}", | Statement / continuation | Contributes name=j.name if j.name else f"joint {j.index}", to the surrounding expression, declaration or configuration. | Interpreted in _joint; effects depend on adjacent lines. | Enclosing construct |
| 98 | index=j.index, | Statement / continuation | Contributes index=j.index, to the surrounding expression, declaration or configuration. | Interpreted in _joint; effects depend on adjacent lines. | Enclosing construct |
| 99 | group=_body_group(j.index) if named else None, | Function or method call | Applies _body_group to j.index. | Runs when _joint reaches the expression. | _body_group |
| 100 | position=number(j.q), | Function or method call | Applies number to j.q. | Runs when _joint reaches the expression. | number |
| 101 | velocity=number(j.dq), | Function or method call | Applies number to j.dq. | Runs when _joint reaches the expression. | number |
| 102 | effort=number(j.tau), | Function or method call | Applies number to j.tau. | Runs when _joint reaches the expression. | number |
| 103 | temperature_c=number(j.temp_c), | Function or method call | Applies number to j.temp_c. | Runs when _joint reaches the expression. | number |
| 104 | extensions={"lost": j.lost} if j.lost is not None else {}, | Statement / continuation | Contributes extensions={"lost": j.lost} if j.lost is not None else {}, to the surrounding expression, declaration or configuration. | Interpreted in _joint; effects depend on adjacent lines. | Enclosing construct |
| 105 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def _temperatures(joints: list[JointReading]) -&gt; Optional[TemperatureValues]: | Function definition | Binds _temperatures with arguments joints: list[JointReading] . | Defines the callable during module or class initialization; body runs on invocation. | _temperatures |
| 109 | readings = [ | Assignment / annotation | Updates readings from [TemperatureReading(name=j.name, celsius=j.temperature_c, kind='motor', group=j.group) for j in joints if j.temperature_c is not None]. | Evaluated in _temperatures; state changes may affect later calls. | readings |
| 110 | TemperatureReading(name=j.name, celsius=j.temperature_c, kind="motor", group=j.group) | Function or method call | Applies TemperatureReading to the configured arguments. | Runs when _temperatures reaches the expression. | TemperatureReading |
| 111 | for j in joints | Statement / continuation | Contributes for j in joints to the surrounding expression, declaration or configuration. | Interpreted in _temperatures; effects depend on adjacent lines. | Enclosing construct |
| 112 | if j.temperature_c is not None | Statement / continuation | Contributes if j.temperature_c is not None to the surrounding expression, declaration or configuration. | Interpreted in _temperatures; effects depend on adjacent lines. | Enclosing construct |
| 113 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | if not readings: | Conditional | Checks not readings. | Only the matching branch executes in _temperatures. | Branch body |
| 115 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 116 | hottest = max(readings, key=lambda r: r.celsius) | Assignment / annotation | Updates hottest from max(readings, key=lambda r: r.celsius). | Evaluated in _temperatures; state changes may affect later calls. | hottest |
| 117 | return TemperatureValues( | Return | Exits with TemperatureValues(readings=readings, max_c=hottest.celsius, mean_c=round(sum((r.celsius for r in readings)) / len(readings), 2), hottest=hottest…. | Control and any result return to the caller. | Caller |
| 118 | readings=readings, | Statement / continuation | Contributes readings=readings, to the surrounding expression, declaration or configuration. | Interpreted in _temperatures; effects depend on adjacent lines. | Enclosing construct |
| 119 | max_c=hottest.celsius, | Statement / continuation | Contributes max_c=hottest.celsius, to the surrounding expression, declaration or configuration. | Interpreted in _temperatures; effects depend on adjacent lines. | Enclosing construct |
| 120 | mean_c=round(sum(r.celsius for r in readings) / len(readings), 2), | Function or method call | Applies round to sum((r.celsius for r in readings)) / len(readings), 2. | Runs when _temperatures reaches the expression. | round |
| 121 | hottest=hottest.name, | Statement / continuation | Contributes hottest=hottest.name, to the surrounding expression, declaration or configuration. | Interpreted in _temperatures; effects depend on adjacent lines. | Enclosing construct |
| 122 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | def _devices(cameras: Optional[CameraList], audio: Optional[AudioStatus], origin: SensorOrigin) -&gt; dict[str, SensorGroup]: | Function definition | Binds _devices with arguments cameras: Optional[CameraList], audio: Optional[AudioStatus], origin: SensorOrigin . | Defines the callable during module or class initialization; body runs on invocation. | _devices |
| 126 | out = {key: group(key, SensorState.UNAVAILABLE, reason=reason, devices=CAMERAS if key == "cameras" else ()) | Assignment / annotation | Updates out from {key: group(key, SensorState.UNAVAILABLE, reason=reason, devices=CAMERAS if key == 'cameras' else ()) for key, reason in NOT_READ.items()}. | Evaluated in _devices; state changes may affect later calls. | out |
| 127 | for key, reason in NOT_READ.items()} | Function or method call | Applies NOT_READ.items to the configured arguments. | Runs when _devices reaches the expression. | NOT_READ.items |
| 128 | if cameras is not None: | Conditional | Checks cameras is not None. | Only the matching branch executes in _devices. | Branch body |
| 129 | out.update(camera_groups(cameras, origin, hardware=CAMERAS)) | Function or method call | Applies out.update to camera_groups(cameras, origin, hardware=CAMERAS). | Runs when _devices reaches the expression. | out.update |
| 130 | if audio is not None: | Conditional | Checks audio is not None. | Only the matching branch executes in _devices. | Branch body |
| 131 | out["audio"] = audio_group(audio, origin) | Assignment / annotation | Updates out['audio'] from audio_group(audio, origin). | Evaluated in _devices; state changes may affect later calls. | out['audio'] |
| 132 | return out | Return | Exits with out. | Control and any result return to the caller. | Caller |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | def _not_attached(capability: CapabilitySupport) -&gt; SensorSnapshot: | Function definition | Binds _not_attached with arguments capability: CapabilitySupport . | Defines the callable during module or class initialization; body runs on invocation. | _not_attached |
| 136 | why = "Booster T2 feed not attached in this backend: no robot topics are read" | Assignment / annotation | Updates why from 'Booster T2 feed not attached in this backend: no robot topics are read'. | Evaluated in _not_attached; state changes may affect later calls. | why |
| 137 | unavailable = {key: group(key, SensorState.UNAVAILABLE, reason=why, devices=CAMERAS if key == "cameras" else ()) | Assignment / annotation | Updates unavailable from {key: group(key, SensorState.UNAVAILABLE, reason=why, devices=CAMERAS if key == 'cameras' else ()) for key in ('joints', 'imu', 'temperatures', 'network', 'odo…. | Evaluated in _not_attached; state changes may affect later calls. | unavailable |
| 138 | for key in ("joints", "imu", "temperatures", "network", "odometry", "battery", "cameras", "depth", "audio")} | Statement / continuation | Contributes for key in ("joints", "imu", "temperatures", "network", "odometry", "battery", "cameras", "depth", "audio")} to the surrounding expression, declaration or configuration. | Interpreted in _not_attached; effects depend on adjacent lines. | Enclosing construct |
| 139 | return snapshot( | Return | Exits with snapshot(BOOSTER_T2_ID, capability, SensorOrigin.NONE, {**unavailable, **{key: not_reported(key, reason, CAMERAS if key == 'cameras' else ()) fo…. | Control and any result return to the caller. | Caller |
| 140 | BOOSTER_T2_ID, | Statement / continuation | Contributes BOOSTER_T2_ID, to the surrounding expression, declaration or configuration. | Interpreted in _not_attached; effects depend on adjacent lines. | Enclosing construct |
| 141 | capability, | Statement / continuation | Contributes capability, to the surrounding expression, declaration or configuration. | Interpreted in _not_attached; effects depend on adjacent lines. | Enclosing construct |
| 142 | SensorOrigin.NONE, | Statement / continuation | Contributes SensorOrigin.NONE, to the surrounding expression, declaration or configuration. | Interpreted in _not_attached; effects depend on adjacent lines. | Enclosing construct |
| 143 | {**unavailable, **{key: not_reported(key, reason, CAMERAS if key == "cameras" else ()) for key, reason in NOT_REPORTED.items()}}, | Function or method call | Applies not_reported to key, reason, CAMERAS if key == 'cameras' else (). | Runs when _not_attached reaches the expression. | not_reported |
| 144 | detail=why, | Statement / continuation | Contributes detail=why, to the surrounding expression, declaration or configuration. | Interpreted in _not_attached; effects depend on adjacent lines. | Enclosing construct |
| 145 | robot_specific=[RobotSensor(key="fall_detection", label="Fall detection", state=SensorState.UNAVAILABLE, detail=why)], | Function or method call | Applies RobotSensor to the configured arguments. | Runs when _not_attached reaches the expression. | RobotSensor |
| 146 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | def booster_sensor_snapshot(snap: Optional[DashboardSnapshot], capability: CapabilitySupport, | Function definition | Binds booster_sensor_snapshot with arguments snap: Optional[DashboardSnapshot], capability: CapabilitySupport, cameras: Optional[CameraList]=None, audio: Optional[AudioStatus… . | Defines the callable during module or class initialization; body runs on invocation. | booster_sensor_snapshot |
| 150 | cameras: Optional[CameraList] = None, audio: Optional[AudioStatus] = None) -&gt; SensorSnapshot: | Statement / continuation | Contributes cameras: Optional[CameraList] = None, audio: Optional[AudioStatus] = None) -&gt; SensorSnapshot: to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 151 | """The common sensor snapshot from Booster's own snapshot; None = no feed attached. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | ``cameras`` / ``audio`` are the adapter's own camera list and microphone status (not monitored). | Statement / continuation | Contributes ``cameras`` / ``audio`` are the adapter's own camera list and microphone status (not monitored). to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 154 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 155 | if snap is None: | Conditional | Checks snap is None. | Only the matching branch executes in booster_sensor_snapshot. | Branch body |
| 156 | return _not_attached(capability) | Return | Exits with _not_attached(capability). | Control and any result return to the caller. | Caller |
| 157 | if snap.robot_id != BOOSTER_T2_ID: | Conditional | Checks snap.robot_id != BOOSTER_T2_ID. | Only the matching branch executes in booster_sensor_snapshot. | Branch body |
| 158 | raise ValueError(f"Booster sensor mapping got a snapshot of {snap.robot_id}") | Exception | Raises ValueError(f'Booster sensor mapping got a snapshot of {snap.robot_id}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 159 | origin = SensorOrigin.MOCK if snap.source == DataSource.MOCK else SensorOrigin.ROBOT | Assignment / annotation | Updates origin from SensorOrigin.MOCK if snap.source == DataSource.MOCK else SensorOrigin.ROBOT. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | origin |
| 160 | rs = snap.robot_state | Assignment / annotation | Updates rs from snap.robot_state. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | rs |
| 161 | topics = {t.key: t for t in rs.topics} | Assignment / annotation | Updates topics from {t.key: t for t in rs.topics}. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | topics |
| 162 | low = topics["low_state"] | Assignment / annotation | Updates low from topics['low_state']. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | low |
| 163 | low_state = state_from(low.freshness, low.error) | Assignment / annotation | Updates low_state from state_from(low.freshness, low.error). | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | low_state |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | def from_topic(key: str, topic: RobotTopicStatus, values, empty: str) -&gt; SensorGroup:  # type: ignore[no-untyped-def] | Function definition | Binds from_topic with arguments key: str, topic: RobotTopicStatus, values, empty: str . | Defines the callable during module or class initialization; body runs on invocation. | from_topic |
| 166 | state = state_from(topic.freshness, topic.error) | Assignment / annotation | Updates state from state_from(topic.freshness, topic.error). | Evaluated in booster_sensor_snapshot.from_topic; state changes may affect later calls. | state |
| 167 | reason = _reason(state, topic) | Assignment / annotation | Updates reason from _reason(state, topic). | Evaluated in booster_sensor_snapshot.from_topic; state changes may affect later calls. | reason |
| 168 | if state in (SensorState.LIVE, SensorState.STALE) and values is None: | Conditional | Checks state in (SensorState.LIVE, SensorState.STALE) and values is None. | Only the matching branch executes in booster_sensor_snapshot.from_topic. | Branch body |
| 169 | state, reason = SensorState.NO_DATA, empty | Assignment / annotation | Updates (state, reason) from (SensorState.NO_DATA, empty). | Evaluated in booster_sensor_snapshot.from_topic; state changes may affect later calls. | (state, reason) |
| 170 | return group(key, state, values=values, freshness=topic.freshness, source=topic.topic, origin=origin, reason=reason) | Return | Exits with group(key, state, values=values, freshness=topic.freshness, source=topic.topic, origin=origin, reason=reason). | Control and any result return to the caller. | Caller |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | named = rs.joint_layout is not None | Assignment / annotation | Updates named from rs.joint_layout is not None. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | named |
| 173 | joints = [_joint(j, named) for j in rs.joints] | Assignment / annotation | Updates joints from [_joint(j, named) for j in rs.joints]. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | joints |
| 174 | joint_values = ( | Assignment / annotation | Updates joint_values from JointValues(joints=joints, layout=rs.joint_layout, expected_count=len(joints) if named else None) if joints else None. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | joint_values |
| 175 | JointValues(joints=joints, layout=rs.joint_layout, expected_count=len(joints) if named else None) if joints else None | Function or method call | Applies JointValues to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | JointValues |
| 176 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | imu = rs.imu | Assignment / annotation | Updates imu from rs.imu. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | imu |
| 179 | imu_values = ( | Assignment / annotation | Updates imu_values from ImuValues(orientation=Orientation(roll=number(imu.roll), pitch=number(imu.pitch), yaw=number(imu.yaw)), angular_velocity=Vector3(x=component(imu.gyro, 0), y=co…. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | imu_values |
| 180 | ImuValues( | Function or method call | Applies ImuValues to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | ImuValues |
| 181 | orientation=Orientation(roll=number(imu.roll), pitch=number(imu.pitch), yaw=number(imu.yaw)), | Function or method call | Applies Orientation to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | Orientation |
| 182 | angular_velocity=Vector3(x=component(imu.gyro, 0), y=component(imu.gyro, 1), z=component(imu.gyro, 2), unit="rad/s") | Function or method call | Applies Vector3 to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | Vector3 |
| 183 | if imu.gyro else None, | Statement / continuation | Contributes if imu.gyro else None, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 184 | linear_acceleration=Vector3(x=component(imu.acc, 0), y=component(imu.acc, 1), z=component(imu.acc, 2), unit="m/s²") | Function or method call | Applies Vector3 to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | Vector3 |
| 185 | if imu.acc else None, | Statement / continuation | Contributes if imu.acc else None, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 186 | frame="body", | Statement / continuation | Contributes frame="body", to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 187 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | if imu is not None | Statement / continuation | Contributes if imu is not None to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 189 | else None | Statement / continuation | Contributes else None to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 190 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | odo = rs.odometry | Assignment / annotation | Updates odo from rs.odometry. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | odo |
| 193 | odo_topic = topics["odometer"] | Assignment / annotation | Updates odo_topic from topics['odometer']. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | odo_topic |
| 194 | odometry_values = OdometryValues(x=number(odo.x), y=number(odo.y), yaw=number(odo.theta), frame="odom") if odo is not None else None | Assignment / annotation | Updates odometry_values from OdometryValues(x=number(odo.x), y=number(odo.y), yaw=number(odo.theta), frame='odom') if odo is not None else None. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | odometry_values |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | network = next((h for h in snap.health if h.key == "network"), None) | Assignment / annotation | Updates network from next((h for h in snap.health if h.key == 'network'), None). | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | network |
| 197 | net_state = _NETWORK.get(network.state, SensorState.NO_DATA) if network is not None else SensorState.NO_DATA | Assignment / annotation | Updates net_state from _NETWORK.get(network.state, SensorState.NO_DATA) if network is not None else SensorState.NO_DATA. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | net_state |
| 198 | network_group = group( | Assignment / annotation | Updates network_group from group('network', net_state, values=NetworkValues(transport='mock feed' if origin == SensorOrigin.MOCK else 'ROS 2 / DDS', link=rs.link.state.value, detail=netw…. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | network_group |
| 199 | "network", | Statement / continuation | Contributes "network", to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 200 | net_state, | Statement / continuation | Contributes net_state, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 201 | values=NetworkValues( | Function or method call | Applies NetworkValues to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | NetworkValues |
| 202 | transport="mock feed" if origin == SensorOrigin.MOCK else "ROS 2 / DDS", | Statement / continuation | Contributes transport="mock feed" if origin == SensorOrigin.MOCK else "ROS 2 / DDS", to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 203 | link=rs.link.state.value, | Statement / continuation | Contributes link=rs.link.state.value, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 204 | detail=network.detail if network is not None else rs.link.detail, | Statement / continuation | Contributes detail=network.detail if network is not None else rs.link.detail, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 205 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | freshness=low.freshness, | Statement / continuation | Contributes freshness=low.freshness, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 207 | source="robot DDS traffic", | Statement / continuation | Contributes source="robot DDS traffic", to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 208 | origin=origin, | Statement / continuation | Contributes origin=origin, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 209 | reason="" if net_state == SensorState.LIVE else (network.detail if network is not None else "No network health"), | Statement / continuation | Contributes reason="" if net_state == SensorState.LIVE else (network.detail if network is not None else "No network health"), to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 210 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | battery_topic = topics.get("battery") | Assignment / annotation | Updates battery_topic from topics.get('battery'). | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | battery_topic |
| 213 | bat = rs.battery | Assignment / annotation | Updates bat from rs.battery. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | bat |
| 214 | battery_values = ( | Assignment / annotation | Updates battery_values from BatteryValues(percent=number(bat.percent), voltage_v=number(bat.voltage_v), current_a=number(bat.current_a), temperature_c=number(bat.temperature_c), charging=…. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | battery_values |
| 215 | BatteryValues(percent=number(bat.percent), voltage_v=number(bat.voltage_v), current_a=number(bat.current_a), | Function or method call | Applies BatteryValues to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | BatteryValues |
| 216 | temperature_c=number(bat.temperature_c), charging=bat.charging) | Function or method call | Applies number to bat.temperature_c. | Runs when booster_sensor_snapshot reaches the expression. | number |
| 217 | if bat is not None else None | Statement / continuation | Contributes if bat is not None else None to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 218 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | if battery_topic is not None: | Conditional | Checks battery_topic is not None. | Only the matching branch executes in booster_sensor_snapshot. | Branch body |
| 220 | battery_group = from_topic("battery", battery_topic, battery_values, f"{battery_topic.topic} carries no battery values") | Assignment / annotation | Updates battery_group from from_topic('battery', battery_topic, battery_values, f'{battery_topic.topic} carries no battery values'). | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | battery_group |
| 221 | if battery_group.state == SensorState.NO_DATA and origin == SensorOrigin.ROBOT: | Conditional | Checks battery_group.state == SensorState.NO_DATA and origin == SensorOrigin.ROBOT. | Only the matching branch executes in booster_sensor_snapshot. | Branch body |
| 222 | battery_group = battery_group.model_copy(update={"reason": f"{battery_group.reason}: {BATTERY_HELP}"}) | Assignment / annotation | Updates battery_group from battery_group.model_copy(update={'reason': f'{battery_group.reason}: {BATTERY_HELP}'}). | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | battery_group |
| 223 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 224 | battery_group = group("battery", SensorState.UNAVAILABLE, reason="The battery topic is not read by this feed") | Assignment / annotation | Updates battery_group from group('battery', SensorState.UNAVAILABLE, reason='The battery topic is not read by this feed'). | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | battery_group |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | fall = topics["fall_down"] | Assignment / annotation | Updates fall from topics['fall_down']. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | fall |
| 227 | fall_state = state_from(fall.freshness, fall.error) | Assignment / annotation | Updates fall_state from state_from(fall.freshness, fall.error). | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | fall_state |
| 228 | if fall_state in (SensorState.LIVE, SensorState.STALE) and rs.fall_state is None: | Conditional | Checks fall_state in (SensorState.LIVE, SensorState.STALE) and rs.fall_state is None. | Only the matching branch executes in booster_sensor_snapshot. | Branch body |
| 229 | fall_state = SensorState.NO_DATA | Assignment / annotation | Updates fall_state from SensorState.NO_DATA. | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | fall_state |
| 230 | recovery = {True: "recovery available", False: "no recovery available"}.get(rs.recovery_available, "")  # type: ignore[arg-type] | Assignment / annotation | Updates recovery from {True: 'recovery available', False: 'no recovery available'}.get(rs.recovery_available, ''). | Evaluated in booster_sensor_snapshot; state changes may affect later calls. | recovery |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | return snapshot( | Return | Exits with snapshot(BOOSTER_T2_ID, capability, origin, {'joints': from_topic('joints', low, joint_values, f'{low.topic} carries no joints'), 'imu': from_to…. | Control and any result return to the caller. | Caller |
| 233 | BOOSTER_T2_ID, | Statement / continuation | Contributes BOOSTER_T2_ID, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 234 | capability, | Statement / continuation | Contributes capability, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 235 | origin, | Statement / continuation | Contributes origin, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 236 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | "joints": from_topic("joints", low, joint_values, f"{low.topic} carries no joints"), | Function or method call | Applies from_topic to 'joints', low, joint_values, f'{low.topic} carries no joints'. | Runs when booster_sensor_snapshot reaches the expression. | from_topic |
| 238 | "imu": from_topic("imu", low, imu_values, f"{low.topic} carries no IMU"), | Function or method call | Applies from_topic to 'imu', low, imu_values, f'{low.topic} carries no IMU'. | Runs when booster_sensor_snapshot reaches the expression. | from_topic |
| 239 | "temperatures": from_topic("temperatures", low, _temperatures(joints), f"{low.topic} carries no motor temperatures"), | Function or method call | Applies from_topic to 'temperatures', low, _temperatures(joints), f'{low.topic} carries no motor temperatures'. | Runs when booster_sensor_snapshot reaches the expression. | from_topic |
| 240 | "odometry": from_topic("odometry", odo_topic, odometry_values, f"{odo_topic.topic} carries no pose"), | Function or method call | Applies from_topic to 'odometry', odo_topic, odometry_values, f'{odo_topic.topic} carries no pose'. | Runs when booster_sensor_snapshot reaches the expression. | from_topic |
| 241 | "network": network_group, | Statement / continuation | Contributes "network": network_group, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 242 | "battery": battery_group, | Statement / continuation | Contributes "battery": battery_group, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 243 | **_devices(cameras, audio, origin), | Function or method call | Applies _devices to cameras, audio, origin. | Runs when booster_sensor_snapshot reaches the expression. | _devices |
| 244 | **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()}, | Function or method call | Applies not_reported to key, reason. | Runs when booster_sensor_snapshot reaches the expression. | not_reported |
| 245 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 | detail="Mock feed: simulated robot topics" if origin == SensorOrigin.MOCK else f"Booster T2 ROS 2 topics ({low_state.value.lower()})", | Function or method call | Applies low_state.value.lower to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | low_state.value.lower |
| 247 | robot_specific=[ | Statement / continuation | Contributes robot_specific=[ to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 248 | RobotSensor( | Function or method call | Applies RobotSensor to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | RobotSensor |
| 249 | key="fall_detection", | Statement / continuation | Contributes key="fall_detection", to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 250 | label="Fall detection", | Statement / continuation | Contributes label="Fall detection", to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 251 | state=fall_state, | Statement / continuation | Contributes state=fall_state, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 252 | value=rs.fall_state if fall_state in (SensorState.LIVE, SensorState.STALE) else None, | Statement / continuation | Contributes value=rs.fall_state if fall_state in (SensorState.LIVE, SensorState.STALE) else None, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 253 | detail=recovery if fall_state in (SensorState.LIVE, SensorState.STALE) else _reason(fall_state, fall), | Function or method call | Applies _reason to fall_state, fall. | Runs when booster_sensor_snapshot reaches the expression. | _reason |
| 254 | freshness=fall.freshness, | Statement / continuation | Contributes freshness=fall.freshness, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 255 | source=fall.topic, | Statement / continuation | Contributes source=fall.topic, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 256 | origin=origin, | Statement / continuation | Contributes origin=origin, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 257 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | sources=[_source(t) for t in rs.topics], | Function or method call | Applies _source to t. | Runs when booster_sensor_snapshot reaches the expression. | _source |
| 260 | extensions={ | Statement / continuation | Contributes extensions={ to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 261 | BOOSTER_T2_ID: { | Statement / continuation | Contributes BOOSTER_T2_ID: { to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 262 | "joint_layout": rs.joint_layout, | Statement / continuation | Contributes "joint_layout": rs.joint_layout, to the surrounding expression, declaration or configuration. | Interpreted in booster_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 263 | "motors": rs.motors.model_dump(mode="json") if rs.motors is not None else None, | Function or method call | Applies rs.motors.model_dump to the configured arguments. | Runs when booster_sensor_snapshot reaches the expression. | rs.motors.model_dump |
| 264 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | def _source(topic: RobotTopicStatus) -&gt; SensorSource: | Function definition | Binds _source with arguments topic: RobotTopicStatus . | Defines the callable during module or class initialization; body runs on invocation. | _source |
| 270 | fresh: Freshness = topic.freshness | Assignment / annotation | Updates fresh from topic.freshness. | Evaluated in _source; state changes may affect later calls. | fresh |
| 271 | return SensorSource( | Return | Exits with SensorSource(key=topic.key, name=topic.topic, state=state_from(fresh, topic.error), rate_hz=topic.rate_hz, freshness=fresh, error=topic.error). | Control and any result return to the caller. | Caller |
| 272 | key=topic.key, | Statement / continuation | Contributes key=topic.key, to the surrounding expression, declaration or configuration. | Interpreted in _source; effects depend on adjacent lines. | Enclosing construct |
| 273 | name=topic.topic, | Statement / continuation | Contributes name=topic.topic, to the surrounding expression, declaration or configuration. | Interpreted in _source; effects depend on adjacent lines. | Enclosing construct |
| 274 | state=state_from(fresh, topic.error), | Function or method call | Applies state_from to fresh, topic.error. | Runs when _source reaches the expression. | state_from |
| 275 | rate_hz=topic.rate_hz, | Statement / continuation | Contributes rate_hz=topic.rate_hz, to the surrounding expression, declaration or configuration. | Interpreted in _source; effects depend on adjacent lines. | Enclosing construct |
| 276 | freshness=fresh, | Statement / continuation | Contributes freshness=fresh, to the surrounding expression, declaration or configuration. | Interpreted in _source; effects depend on adjacent lines. | Enclosing construct |
| 277 | error=topic.error, | Statement / continuation | Contributes error=topic.error, to the surrounding expression, declaration or configuration. | Interpreted in _source; effects depend on adjacent lines. | Enclosing construct |
| 278 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6af06d793df7de"></a>

#### 10.315 Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py

- Package and format — · python · dashboard Python service. 358 lines.
- Role Builds the DashboardSnapshot from the active telemetry feed..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/ai.py](part_035.md#f-d3f68ac7172edc), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/ai.py](part_036.md#f-4aee6b9d0e4589), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py](part_038.md#f-c4b402bfd10788), [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/translator.py](#f-d55417454dfab9), [Booster_T2/dashboard/backend/app/robots/identity.py](#f-89fd41027f1ac1).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_command_policy.py](part_045.md#f-452104616232c8), [Booster_T2/dashboard/backend/tests/test_robot_identity.py](part_048.md#f-ec6fc19ba8f277), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_status_derivation.py](part_049.md#f-0601d0ba98edf7).
- Definitions derive_execution L56, _topic_health L80, _robot_topic L92, derive_health L96, derive_alerts L184, StatusService L260, __init__ L261, robot_id L269, source L274, uptime_s L279, ai_state L282, snapshot L301.

**Original source with line numbers**

```python
    1  """Builds the DashboardSnapshot from the active telemetry feed.
    2  
    3  Everything shown on the dashboard is derived here from translated topic data
    4  plus link state. The derivations only *describe* what the core reports; the
    5  dashboard never decides that motion is authorized.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import time
   11  from dataclasses import asdict
   12  from typing import Optional
   13  
   14  from app import __version__
   15  from app.config.settings import Settings
   16  from app.models.ai import AiState, SubtitleEntryModel
   17  from app.models.robots import RobotId
   18  from app.models.status import (
   19      Alert,
   20      ApplicationState,
   21      BackendInfo,
   22      BridgeStatus,
   23      Connections,
   24      DashboardSnapshot,
   25      DataSource,
   26      ExecutionState,
   27      Link,
   28      LinkState,
   29      LocomotionLimitsModel,
   30      RobotLiveState,
   31      RobotStatus,
   32      Severity,
   33      SubsystemState,
   34      SystemHealth,
   35      TeleopState,
   36      TeleopStatus,
   37  )
   38  from app.robots.identity import source_robot_id
   39  from app.robots.booster_t2.feed import TelemetryFeed
   40  from app.robots.booster_t2.robot_translator import translate_robot_state
   41  from app.robots.booster_t2.translator import (
   42      translate_bridge_status,
   43      translate_capabilities,
   44      translate_teleop_status,
   45  )
   46  
   47  # Teleop reasons that indicate a rejected or interrupted operator command.
   48  WARN_TELEOP_REASONS = {
   49      "WATCHDOG_TIMEOUT",
   50      "COMPONENT_LIMIT_REJECTED",
   51      "NON_FINITE_COMMAND",
   52      "DEADMAN_NOT_HELD",
   53  }
   54  
   55  
   56  def derive_execution(bridge: BridgeStatus, teleop: TeleopStatus) -> ExecutionState:
   57      """Physical execution as reported by the core.
   58  
   59      EXECUTING is only reported when the bridge says execution is enabled AND
   60      the teleop core says it is not dry-run, both from fresh data.
   61      """
   62      if bridge.error and bridge.execution_enabled is None:
   63          return ExecutionState.ERROR
   64      if not bridge.freshness.received:
   65          return ExecutionState.UNAVAILABLE
   66      if bridge.freshness.stale:
   67          return ExecutionState.STALE
   68      teleop_live = teleop.freshness.received and not teleop.freshness.stale
   69      if (
   70          bridge.execution_enabled is True
   71          and teleop_live
   72          and teleop.dry_run_only is False
   73      ):
   74          return ExecutionState.EXECUTING
   75      if teleop_live and teleop.execute_requested:
   76          return ExecutionState.EXEC_REQUESTED
   77      return ExecutionState.DRY_RUN
   78  
   79  
   80  def _topic_health(
   81      label: str, received: bool, stale: bool, error: Optional[str]
   82  ) -> tuple[SubsystemState, str]:
   83      if error:
   84          return SubsystemState.ERROR, f"{label}: {error}"
   85      if not received:
   86          return SubsystemState.OFFLINE, f"{label}: no data"
   87      if stale:
   88          return SubsystemState.STALE, f"{label}: stale"
   89      return SubsystemState.OK, ""
   90  
   91  
   92  def _robot_topic(robot: RobotLiveState, key: str):
   93      return next(t for t in robot.topics if t.key == key)
   94  
   95  
   96  def derive_health(
   97      source: DataSource,
   98      backend_ros: Link,
   99      ros_robot: Link,
  100      bridge: BridgeStatus,
  101      teleop: TeleopStatus,
  102      robot: RobotLiveState,
  103  ) -> list[SystemHealth]:
  104      mock = source == DataSource.MOCK
  105  
  106      # ROS health combines graph link + topic freshness.
  107      if mock:
  108          ros_state, ros_detail = SubsystemState.MOCK, "Simulated topics"
  109      elif backend_ros.state in (LinkState.ERROR, LinkState.DISCONNECTED):
  110          ros_state = (
  111              SubsystemState.ERROR
  112              if backend_ros.state == LinkState.ERROR
  113              else SubsystemState.OFFLINE
  114          )
  115          ros_detail = backend_ros.detail
  116      else:
  117          problems = [
  118              _topic_health("bridge", bridge.freshness.received, bridge.freshness.stale, bridge.error),
  119              _topic_health("teleop", teleop.freshness.received, teleop.freshness.stale, teleop.error),
  120          ]
  121          worst = [p for p in problems if p[0] != SubsystemState.OK]
  122          if not worst:
  123              ros_state, ros_detail = SubsystemState.OK, "All status topics fresh"
  124          else:
  125              states = {p[0] for p in worst}
  126              ros_state = (
  127                  SubsystemState.ERROR
  128                  if SubsystemState.ERROR in states
  129                  else SubsystemState.DEGRADED
  130              )
  131              ros_detail = "; ".join(p[1] for p in worst)
  132  
  133      low = _robot_topic(robot, "low_state")
  134      low_live = low.freshness.received and not low.freshness.stale
  135      if mock:
  136          robot_state, robot_detail = SubsystemState.MOCK, "Simulated robot topics"
  137      elif robot.fall_state in ("IS_FALLING", "HAS_FALLEN"):
  138          robot_state, robot_detail = SubsystemState.ERROR, f"Fall state {robot.fall_state}"
  139      elif ros_robot.state == LinkState.CONNECTED:
  140          robot_state, robot_detail = SubsystemState.OK, ros_robot.detail
  141      elif ros_robot.state == LinkState.DEGRADED:
  142          robot_state, robot_detail = SubsystemState.DEGRADED, ros_robot.detail
  143      elif ros_robot.state == LinkState.ERROR:
  144          robot_state, robot_detail = SubsystemState.ERROR, ros_robot.detail
  145      else:
  146          robot_state, robot_detail = SubsystemState.OFFLINE, ros_robot.detail
  147  
  148      # Network: whether robot DDS traffic reaches this workstation at all.
  149      if mock:
  150          net_state, net_detail = SubsystemState.MOCK, "Simulated"
  151      elif ros_robot.state in (LinkState.CONNECTED, LinkState.DEGRADED):
  152          net_state, net_detail = SubsystemState.OK, "Robot DDS traffic received"
  153      elif low.freshness.received:
  154          net_state, net_detail = SubsystemState.STALE, ros_robot.detail
  155      else:
  156          net_state, net_detail = SubsystemState.OFFLINE, "No robot DDS traffic on this network"
  157  
  158      # Sensors: IMU + joint telemetry carried by /low_state.
  159      if low.error:
  160          sens_state, sens_detail = SubsystemState.ERROR, low.error
  161      elif mock:
  162          sens_state, sens_detail = SubsystemState.MOCK, "Simulated IMU and joints"
  163      elif low_live:
  164          count = robot.motors.count if robot.motors else 0
  165          sens_state, sens_detail = SubsystemState.OK, f"IMU + {count} joints via {low.topic}"
  166      elif low.freshness.received:
  167          sens_state, sens_detail = SubsystemState.STALE, f"{low.topic} stale"
  168      else:
  169          sens_state, sens_detail = SubsystemState.OFFLINE, f"No {low.topic}"
  170  
  171      not_configured = "Not integrated yet"
  172      return [
  173          SystemHealth(key="robot", label="Robot", state=robot_state, detail=robot_detail),
  174          SystemHealth(key="ros", label="ROS 2", state=ros_state, detail=ros_detail),
  175          SystemHealth(key="backend", label="Backend", state=SubsystemState.OK, detail="Serving API"),
  176          SystemHealth(key="network", label="Network", state=net_state, detail=net_detail),
  177          SystemHealth(key="sensors", label="Sensors", state=sens_state, detail=sens_detail),
  178          SystemHealth(key="perception", label="Perception", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
  179          SystemHealth(key="navigation", label="Navigation", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
  180          SystemHealth(key="ai", label="AI", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
  181      ]
  182  
  183  
  184  def derive_alerts(
  185      source: DataSource,
  186      backend_ros: Link,
  187      bridge: BridgeStatus,
  188      teleop: TeleopStatus,
  189      robot: RobotLiveState,
  190  ) -> list[Alert]:
  191      alerts: list[Alert] = []
  192      if source == DataSource.MOCK:
  193          alerts.append(
  194              Alert(severity=Severity.INFO, subsystem="dashboard",
  195                    message="Mock mode: all robot data is simulated")
  196          )
  197      if backend_ros.state == LinkState.ERROR:
  198          alerts.append(Alert(severity=Severity.ERROR, subsystem="ros", message=backend_ros.detail))
  199      elif backend_ros.state in (LinkState.DISCONNECTED, LinkState.DEGRADED):
  200          alerts.append(Alert(severity=Severity.WARN, subsystem="ros", message=backend_ros.detail))
  201  
  202      for name, fresh, error in (
  203          ("bridge status", bridge.freshness, bridge.error),
  204          ("teleop status", teleop.freshness, teleop.error),
  205      ):
  206          if error:
  207              alerts.append(Alert(severity=Severity.ERROR, subsystem="ros", message=f"{name}: {error}"))
  208          elif not fresh.received:
  209              alerts.append(Alert(severity=Severity.WARN, subsystem="ros", message=f"No {name} received"))
  210          elif fresh.stale:
  211              alerts.append(
  212                  Alert(severity=Severity.WARN, subsystem="ros",
  213                        message=f"{name} stale ({fresh.age_ms} ms old)")
  214              )
  215  
  216      if bridge.freshness.received and not bridge.freshness.stale:
  217          if bridge.application_state == ApplicationState.ERROR:
  218              alerts.append(Alert(severity=Severity.ERROR, subsystem="application",
  219                                  message="Application state machine in ERROR"))
  220          elif bridge.application_state == ApplicationState.SHUTDOWN:
  221              alerts.append(Alert(severity=Severity.WARN, subsystem="application",
  222                                  message="Application state machine in SHUTDOWN"))
  223  
  224      # A watchdog timeout only matters while the operator holds the deadman
  225      # (commands stopped arriving mid-operation). With the deadman released it
  226      # is the expected idle state, e.g. after STOP or a dashboard restart.
  227      benign_timeout = teleop.reason == "WATCHDOG_TIMEOUT" and teleop.deadman is False
  228      if (
  229          teleop.state == TeleopState.STOP_REQUIRED
  230          and teleop.reason in WARN_TELEOP_REASONS
  231          and not benign_timeout
  232      ):
  233          alerts.append(Alert(severity=Severity.WARN, subsystem="teleop",
  234                              message=f"Stop required: {teleop.reason}"))
  235      if teleop.reason and teleop.reason.startswith("WRAPPER_REJECTED"):
  236          alerts.append(Alert(severity=Severity.WARN, subsystem="teleop", message=teleop.reason))
  237  
  238      # Robot topics (observation only; the robot's own controllers handle safety).
  239      if robot.link.state == LinkState.ERROR:
  240          alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message=robot.link.detail))
  241      elif source == DataSource.ROS and robot.link.state in (LinkState.DISCONNECTED, LinkState.DEGRADED):
  242          alerts.append(Alert(severity=Severity.WARN, subsystem="robot", message=robot.link.detail))
  243      for topic in robot.topics:
  244          if topic.error:
  245              alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message=f"{topic.topic}: {topic.error}"))
  246      if robot.fall_state == "HAS_FALLEN":
  247          alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message="Robot reports HAS_FALLEN"))
  248      elif robot.fall_state == "IS_FALLING":
  249          alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message="Robot reports IS_FALLING"))
  250      return alerts
  251  
  252  
  253  # Why the AI page is read-only for Booster (moved from api/ai.py in Stage 08).
  254  AI_CONTROL_DETAIL = (
  255      "The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. "
  256      "The ROS bridge exposes no interface for it, so the dashboard only reads its subtitles."
  257  )
  258  
  259  
  260  class StatusService:
  261      def __init__(self, settings: Settings, feed: TelemetryFeed) -> None:
  262          self._settings = settings
  263          self._feed = feed
  264          # Fails at startup if the feed cannot say which robot it serves.
  265          self._robot_id = source_robot_id(feed, "telemetry feed")
  266          self._started_mono = time.monotonic()
  267  
  268      @property
  269      def robot_id(self) -> RobotId:
  270          """The robot whose data this service reports (from the feed)."""
  271          return self._robot_id
  272  
  273      @property
  274      def source(self) -> DataSource:
  275          """Data source of the feed (MOCK or ROS)."""
  276          return self._feed.source
  277  
  278      @property
  279      def uptime_s(self) -> float:
  280          return time.monotonic() - self._started_mono
  281  
  282      def ai_state(self, limit: int = 100) -> AiState:
  283          """The robot's AI conversation from its subtitle topic (read-only)."""
  284          subtitles = self._feed.subtitles
  285          messages, age = subtitles.stats()
  286          entries = [
  287              SubtitleEntryModel(**{k: v for k, v in asdict(e).items() if k != "user_id"})
  288              for e in subtitles.entries(limit)
  289          ]
  290          return AiState(
  291              # The subtitles come from the feed's robot (source identity).
  292              robot_id=self._robot_id,
  293              source=self._feed.source,
  294              subtitle_topic=self._settings.robot_topics.ai_subtitle,
  295              messages=messages,
  296              last_message_age_s=round(age, 2) if age is not None else None,
  297              entries=entries,
  298              control_detail=AI_CONTROL_DETAIL,
  299          )
  300  
  301      def snapshot(self) -> DashboardSnapshot:
  302          s = self._settings
  303          now = time.monotonic()
  304          cache = self._feed.cache
  305          bridge = translate_bridge_status(cache.get(s.topics.bridge_status), s.bridge_stale_ms, now)
  306          teleop = translate_teleop_status(cache.get(s.topics.teleop_status), s.teleop_stale_ms, now)
  307          capabilities = translate_capabilities(
  308              cache.get(s.topics.bridge_capabilities), teleop, s.capabilities_stale_ms, now
  309          )
  310          backend_ros = self._feed.backend_ros_link()
  311          source = self._feed.source
  312          robot_live = translate_robot_state(cache, s, self._feed.ros_robot_link(), source, now)
  313          ros_robot = robot_live.link
  314  
  315          # The robot's SDK publishes its state on DDS; receiving it is the
  316          # evidence that the SDK side is up.
  317          if source == DataSource.MOCK:
  318              sdk, sdk_detail = SubsystemState.MOCK, "Booster SDK not used in mock mode"
  319          elif ros_robot.state in (LinkState.CONNECTED, LinkState.DEGRADED):
  320              sdk, sdk_detail = SubsystemState.OK, "Robot SDK publishing state on DDS"
  321          elif ros_robot.state == LinkState.ERROR:
  322              sdk, sdk_detail = SubsystemState.ERROR, ros_robot.detail
  323          else:
  324              sdk, sdk_detail = SubsystemState.UNKNOWN, "No robot state received"
  325  
  326          states_topic = _robot_topic(robot_live, "robot_states")
  327          mode_live = states_topic.freshness.received and not states_topic.freshness.stale
  328  
  329          robot = RobotStatus(
  330              link=ros_robot,
  331              sdk=sdk,
  332              sdk_detail=sdk_detail,
  333              application_state=(
  334                  bridge.application_state
  335                  if bridge.freshness.received and not bridge.freshness.stale
  336                  else ApplicationState.UNKNOWN
  337              ),
  338              robot_mode=robot_live.mode if mode_live else None,
  339              execution=derive_execution(bridge, teleop),
  340              uptime_s=None,
  341          )
  342          return DashboardSnapshot(
  343              robot_id=self._robot_id,
  344              source=source,
  345              server_time=time.time() * 1000.0,
  346              backend=BackendInfo(version=__version__, uptime_s=round(self.uptime_s, 1), mode=source),
  347              connections=Connections(backend_ros=backend_ros, ros_robot=ros_robot),
  348              robot=robot,
  349              bridge=bridge,
  350              teleop=teleop,
  351              robot_state=robot_live,
  352              capabilities=capabilities,
  353              health=derive_health(source, backend_ros, ros_robot, bridge, teleop, robot_live),
  354              alerts=derive_alerts(source, backend_ros, bridge, teleop, robot_live),
  355              limits=LocomotionLimitsModel(
  356                  vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max
  357              ),
  358          )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Builds the DashboardSnapshot from the active telemetry feed. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Everything shown on the dashboard is derived here from translated topic data | Statement / continuation | Contributes Everything shown on the dashboard is derived here from translated topic data to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | plus link state. The derivations only *describe* what the core reports; the | Statement / continuation | Contributes plus link state. The derivations only *describe* what the core reports; the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | dashboard never decides that motion is authorized. | Statement / continuation | Contributes dashboard never decides that motion is authorized. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from dataclasses import asdict | Python import | from dataclasses import asdict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from app import __version__ | Python import | from app import __version__ | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.ai import AiState, SubtitleEntryModel | Python import | from app.models.ai import AiState, SubtitleEntryModel | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.status import ( | Python import | from app.models.status import Alert, ApplicationState, BackendInfo, BridgeStatus, Connections, DashboardSnapshot, DataSource, ExecutionState, Link, LinkState, LocomotionLimit… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | Alert, | Statement / continuation | Contributes Alert, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ApplicationState, | Statement / continuation | Contributes ApplicationState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | BackendInfo, | Statement / continuation | Contributes BackendInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | BridgeStatus, | Statement / continuation | Contributes BridgeStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | Connections, | Statement / continuation | Contributes Connections, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | DashboardSnapshot, | Statement / continuation | Contributes DashboardSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | DataSource, | Statement / continuation | Contributes DataSource, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ExecutionState, | Statement / continuation | Contributes ExecutionState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | Link, | Statement / continuation | Contributes Link, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | LinkState, | Statement / continuation | Contributes LinkState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | LocomotionLimitsModel, | Statement / continuation | Contributes LocomotionLimitsModel, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | RobotLiveState, | Statement / continuation | Contributes RobotLiveState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | RobotStatus, | Statement / continuation | Contributes RobotStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | Severity, | Statement / continuation | Contributes Severity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | SubsystemState, | Statement / continuation | Contributes SubsystemState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | SystemHealth, | Statement / continuation | Contributes SystemHealth, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | TeleopState, | Statement / continuation | Contributes TeleopState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | TeleopStatus, | Statement / continuation | Contributes TeleopStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | from app.robots.identity import source_robot_id | Python import | from app.robots.identity import source_robot_id | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from app.robots.booster_t2.feed import TelemetryFeed | Python import | from app.robots.booster_t2.feed import TelemetryFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from app.robots.booster_t2.robot_translator import translate_robot_state | Python import | from app.robots.booster_t2.robot_translator import translate_robot_state | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from app.robots.booster_t2.translator import ( | Python import | from app.robots.booster_t2.translator import translate_bridge_status, translate_capabilities, translate_teleop_status | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | translate_bridge_status, | Statement / continuation | Contributes translate_bridge_status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | translate_capabilities, | Statement / continuation | Contributes translate_capabilities, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | translate_teleop_status, | Statement / continuation | Contributes translate_teleop_status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | # Teleop reasons that indicate a rejected or interrupted operator command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | WARN_TELEOP_REASONS = { | Assignment / annotation | Updates WARN_TELEOP_REASONS from {'WATCHDOG_TIMEOUT', 'COMPONENT_LIMIT_REJECTED', 'NON_FINITE_COMMAND', 'DEADMAN_NOT_HELD'}. | Evaluated in module / file scope; state changes may affect later calls. | WARN_TELEOP_REASONS |
| 49 | "WATCHDOG_TIMEOUT", | Statement / continuation | Contributes "WATCHDOG_TIMEOUT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | "COMPONENT_LIMIT_REJECTED", | Statement / continuation | Contributes "COMPONENT_LIMIT_REJECTED", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "NON_FINITE_COMMAND", | Statement / continuation | Contributes "NON_FINITE_COMMAND", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "DEADMAN_NOT_HELD", | Statement / continuation | Contributes "DEADMAN_NOT_HELD", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | def derive_execution(bridge: BridgeStatus, teleop: TeleopStatus) -&gt; ExecutionState: | Function definition | Binds derive_execution with arguments bridge: BridgeStatus, teleop: TeleopStatus . | Defines the callable during module or class initialization; body runs on invocation. | derive_execution |
| 57 | """Physical execution as reported by the core. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | EXECUTING is only reported when the bridge says execution is enabled AND | Statement / continuation | Contributes EXECUTING is only reported when the bridge says execution is enabled AND to the surrounding expression, declaration or configuration. | Interpreted in derive_execution; effects depend on adjacent lines. | Enclosing construct |
| 60 | the teleop core says it is not dry-run, both from fresh data. | Statement / continuation | Contributes the teleop core says it is not dry-run, both from fresh data. to the surrounding expression, declaration or configuration. | Interpreted in derive_execution; effects depend on adjacent lines. | Enclosing construct |
| 61 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in derive_execution; effects depend on adjacent lines. | Enclosing construct |
| 62 | if bridge.error and bridge.execution_enabled is None: | Conditional | Checks bridge.error and bridge.execution_enabled is None. | Only the matching branch executes in derive_execution. | Branch body |
| 63 | return ExecutionState.ERROR | Return | Exits with ExecutionState.ERROR. | Control and any result return to the caller. | Caller |
| 64 | if not bridge.freshness.received: | Conditional | Checks not bridge.freshness.received. | Only the matching branch executes in derive_execution. | Branch body |
| 65 | return ExecutionState.UNAVAILABLE | Return | Exits with ExecutionState.UNAVAILABLE. | Control and any result return to the caller. | Caller |
| 66 | if bridge.freshness.stale: | Conditional | Checks bridge.freshness.stale. | Only the matching branch executes in derive_execution. | Branch body |
| 67 | return ExecutionState.STALE | Return | Exits with ExecutionState.STALE. | Control and any result return to the caller. | Caller |
| 68 | teleop_live = teleop.freshness.received and not teleop.freshness.stale | Assignment / annotation | Updates teleop_live from teleop.freshness.received and (not teleop.freshness.stale). | Evaluated in derive_execution; state changes may affect later calls. | teleop_live |
| 69 | if ( | Conditional | Checks bridge.execution_enabled is True and teleop_live and (teleop.dry_run_only is False). | Only the matching branch executes in derive_execution. | Branch body |
| 70 | bridge.execution_enabled is True | Statement / continuation | Contributes bridge.execution_enabled is True to the surrounding expression, declaration or configuration. | Interpreted in derive_execution; effects depend on adjacent lines. | Enclosing construct |
| 71 | and teleop_live | Statement / continuation | Contributes and teleop_live to the surrounding expression, declaration or configuration. | Interpreted in derive_execution; effects depend on adjacent lines. | Enclosing construct |
| 72 | and teleop.dry_run_only is False | Statement / continuation | Contributes and teleop.dry_run_only is False to the surrounding expression, declaration or configuration. | Interpreted in derive_execution; effects depend on adjacent lines. | Enclosing construct |
| 73 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in derive_execution; effects depend on adjacent lines. | Enclosing construct |
| 74 | return ExecutionState.EXECUTING | Return | Exits with ExecutionState.EXECUTING. | Control and any result return to the caller. | Caller |
| 75 | if teleop_live and teleop.execute_requested: | Conditional | Checks teleop_live and teleop.execute_requested. | Only the matching branch executes in derive_execution. | Branch body |
| 76 | return ExecutionState.EXEC_REQUESTED | Return | Exits with ExecutionState.EXEC_REQUESTED. | Control and any result return to the caller. | Caller |
| 77 | return ExecutionState.DRY_RUN | Return | Exits with ExecutionState.DRY_RUN. | Control and any result return to the caller. | Caller |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def _topic_health( | Function definition | Binds _topic_health with arguments label: str, received: bool, stale: bool, error: Optional[str] . | Defines the callable during module or class initialization; body runs on invocation. | _topic_health |
| 81 | label: str, received: bool, stale: bool, error: Optional[str] | Statement / continuation | Contributes label: str, received: bool, stale: bool, error: Optional[str] to the surrounding expression, declaration or configuration. | Interpreted in _topic_health; effects depend on adjacent lines. | Enclosing construct |
| 82 | ) -&gt; tuple[SubsystemState, str]: | Statement / continuation | Contributes ) -&gt; tuple[SubsystemState, str]: to the surrounding expression, declaration or configuration. | Interpreted in _topic_health; effects depend on adjacent lines. | Enclosing construct |
| 83 | if error: | Conditional | Checks error. | Only the matching branch executes in _topic_health. | Branch body |
| 84 | return SubsystemState.ERROR, f"{label}: {error}" | Return | Exits with (SubsystemState.ERROR, f'{label}: {error}'). | Control and any result return to the caller. | Caller |
| 85 | if not received: | Conditional | Checks not received. | Only the matching branch executes in _topic_health. | Branch body |
| 86 | return SubsystemState.OFFLINE, f"{label}: no data" | Return | Exits with (SubsystemState.OFFLINE, f'{label}: no data'). | Control and any result return to the caller. | Caller |
| 87 | if stale: | Conditional | Checks stale. | Only the matching branch executes in _topic_health. | Branch body |
| 88 | return SubsystemState.STALE, f"{label}: stale" | Return | Exits with (SubsystemState.STALE, f'{label}: stale'). | Control and any result return to the caller. | Caller |
| 89 | return SubsystemState.OK, "" | Return | Exits with (SubsystemState.OK, ''). | Control and any result return to the caller. | Caller |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def _robot_topic(robot: RobotLiveState, key: str): | Function definition | Binds _robot_topic with arguments robot: RobotLiveState, key: str . | Defines the callable during module or class initialization; body runs on invocation. | _robot_topic |
| 93 | return next(t for t in robot.topics if t.key == key) | Return | Exits with next((t for t in robot.topics if t.key == key)). | Control and any result return to the caller. | Caller |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def derive_health( | Function definition | Binds derive_health with arguments source: DataSource, backend_ros: Link, ros_robot: Link, bridge: BridgeStatus, teleop: TeleopStatus, robot: RobotLiveState . | Defines the callable during module or class initialization; body runs on invocation. | derive_health |
| 97 | source: DataSource, | Statement / continuation | Contributes source: DataSource, to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 98 | backend_ros: Link, | Statement / continuation | Contributes backend_ros: Link, to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 99 | ros_robot: Link, | Statement / continuation | Contributes ros_robot: Link, to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 100 | bridge: BridgeStatus, | Statement / continuation | Contributes bridge: BridgeStatus, to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 101 | teleop: TeleopStatus, | Statement / continuation | Contributes teleop: TeleopStatus, to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 102 | robot: RobotLiveState, | Statement / continuation | Contributes robot: RobotLiveState, to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 103 | ) -&gt; list[SystemHealth]: | Statement / continuation | Contributes ) -&gt; list[SystemHealth]: to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 104 | mock = source == DataSource.MOCK | Assignment / annotation | Updates mock from source == DataSource.MOCK. | Evaluated in derive_health; state changes may affect later calls. | mock |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | # ROS health combines graph link + topic freshness. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | if mock: | Conditional | Checks mock. | Only the matching branch executes in derive_health. | Branch body |
| 108 | ros_state, ros_detail = SubsystemState.MOCK, "Simulated topics" | Assignment / annotation | Updates (ros_state, ros_detail) from (SubsystemState.MOCK, 'Simulated topics'). | Evaluated in derive_health; state changes may affect later calls. | (ros_state, ros_detail) |
| 109 | elif backend_ros.state in (LinkState.ERROR, LinkState.DISCONNECTED): | Conditional | Checks backend_ros.state in (LinkState.ERROR, LinkState.DISCONNECTED). | Only the matching branch executes in derive_health. | Branch body |
| 110 | ros_state = ( | Assignment / annotation | Updates ros_state from SubsystemState.ERROR if backend_ros.state == LinkState.ERROR else SubsystemState.OFFLINE. | Evaluated in derive_health; state changes may affect later calls. | ros_state |
| 111 | SubsystemState.ERROR | Statement / continuation | Contributes SubsystemState.ERROR to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 112 | if backend_ros.state == LinkState.ERROR | Statement / continuation | Contributes if backend_ros.state == LinkState.ERROR to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 113 | else SubsystemState.OFFLINE | Statement / continuation | Contributes else SubsystemState.OFFLINE to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | ros_detail = backend_ros.detail | Assignment / annotation | Updates ros_detail from backend_ros.detail. | Evaluated in derive_health; state changes may affect later calls. | ros_detail |
| 116 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 117 | problems = [ | Assignment / annotation | Updates problems from [_topic_health('bridge', bridge.freshness.received, bridge.freshness.stale, bridge.error), _topic_health('teleop', teleop.freshness.received, teleop.freshness.…. | Evaluated in derive_health; state changes may affect later calls. | problems |
| 118 | _topic_health("bridge", bridge.freshness.received, bridge.freshness.stale, bridge.error), | Function or method call | Applies _topic_health to 'bridge', bridge.freshness.received, bridge.freshness.stale, bridge.error. | Runs when derive_health reaches the expression. | _topic_health |
| 119 | _topic_health("teleop", teleop.freshness.received, teleop.freshness.stale, teleop.error), | Function or method call | Applies _topic_health to 'teleop', teleop.freshness.received, teleop.freshness.stale, teleop.error. | Runs when derive_health reaches the expression. | _topic_health |
| 120 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | worst = [p for p in problems if p[0] != SubsystemState.OK] | Assignment / annotation | Updates worst from [p for p in problems if p[0] != SubsystemState.OK]. | Evaluated in derive_health; state changes may affect later calls. | worst |
| 122 | if not worst: | Conditional | Checks not worst. | Only the matching branch executes in derive_health. | Branch body |
| 123 | ros_state, ros_detail = SubsystemState.OK, "All status topics fresh" | Assignment / annotation | Updates (ros_state, ros_detail) from (SubsystemState.OK, 'All status topics fresh'). | Evaluated in derive_health; state changes may affect later calls. | (ros_state, ros_detail) |
| 124 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 125 | states = {p[0] for p in worst} | Assignment / annotation | Updates states from {p[0] for p in worst}. | Evaluated in derive_health; state changes may affect later calls. | states |
| 126 | ros_state = ( | Assignment / annotation | Updates ros_state from SubsystemState.ERROR if SubsystemState.ERROR in states else SubsystemState.DEGRADED. | Evaluated in derive_health; state changes may affect later calls. | ros_state |
| 127 | SubsystemState.ERROR | Statement / continuation | Contributes SubsystemState.ERROR to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 128 | if SubsystemState.ERROR in states | Statement / continuation | Contributes if SubsystemState.ERROR in states to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 129 | else SubsystemState.DEGRADED | Statement / continuation | Contributes else SubsystemState.DEGRADED to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 130 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | ros_detail = "; ".join(p[1] for p in worst) | Assignment / annotation | Updates ros_detail from '; '.join((p[1] for p in worst)). | Evaluated in derive_health; state changes may affect later calls. | ros_detail |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | low = _robot_topic(robot, "low_state") | Assignment / annotation | Updates low from _robot_topic(robot, 'low_state'). | Evaluated in derive_health; state changes may affect later calls. | low |
| 134 | low_live = low.freshness.received and not low.freshness.stale | Assignment / annotation | Updates low_live from low.freshness.received and (not low.freshness.stale). | Evaluated in derive_health; state changes may affect later calls. | low_live |
| 135 | if mock: | Conditional | Checks mock. | Only the matching branch executes in derive_health. | Branch body |
| 136 | robot_state, robot_detail = SubsystemState.MOCK, "Simulated robot topics" | Assignment / annotation | Updates (robot_state, robot_detail) from (SubsystemState.MOCK, 'Simulated robot topics'). | Evaluated in derive_health; state changes may affect later calls. | (robot_state, robot_detail) |
| 137 | elif robot.fall_state in ("IS_FALLING", "HAS_FALLEN"): | Conditional | Checks robot.fall_state in ('IS_FALLING', 'HAS_FALLEN'). | Only the matching branch executes in derive_health. | Branch body |
| 138 | robot_state, robot_detail = SubsystemState.ERROR, f"Fall state {robot.fall_state}" | Assignment / annotation | Updates (robot_state, robot_detail) from (SubsystemState.ERROR, f'Fall state {robot.fall_state}'). | Evaluated in derive_health; state changes may affect later calls. | (robot_state, robot_detail) |
| 139 | elif ros_robot.state == LinkState.CONNECTED: | Conditional | Checks ros_robot.state == LinkState.CONNECTED. | Only the matching branch executes in derive_health. | Branch body |
| 140 | robot_state, robot_detail = SubsystemState.OK, ros_robot.detail | Assignment / annotation | Updates (robot_state, robot_detail) from (SubsystemState.OK, ros_robot.detail). | Evaluated in derive_health; state changes may affect later calls. | (robot_state, robot_detail) |
| 141 | elif ros_robot.state == LinkState.DEGRADED: | Conditional | Checks ros_robot.state == LinkState.DEGRADED. | Only the matching branch executes in derive_health. | Branch body |
| 142 | robot_state, robot_detail = SubsystemState.DEGRADED, ros_robot.detail | Assignment / annotation | Updates (robot_state, robot_detail) from (SubsystemState.DEGRADED, ros_robot.detail). | Evaluated in derive_health; state changes may affect later calls. | (robot_state, robot_detail) |
| 143 | elif ros_robot.state == LinkState.ERROR: | Conditional | Checks ros_robot.state == LinkState.ERROR. | Only the matching branch executes in derive_health. | Branch body |
| 144 | robot_state, robot_detail = SubsystemState.ERROR, ros_robot.detail | Assignment / annotation | Updates (robot_state, robot_detail) from (SubsystemState.ERROR, ros_robot.detail). | Evaluated in derive_health; state changes may affect later calls. | (robot_state, robot_detail) |
| 145 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 146 | robot_state, robot_detail = SubsystemState.OFFLINE, ros_robot.detail | Assignment / annotation | Updates (robot_state, robot_detail) from (SubsystemState.OFFLINE, ros_robot.detail). | Evaluated in derive_health; state changes may affect later calls. | (robot_state, robot_detail) |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | # Network: whether robot DDS traffic reaches this workstation at all. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | if mock: | Conditional | Checks mock. | Only the matching branch executes in derive_health. | Branch body |
| 150 | net_state, net_detail = SubsystemState.MOCK, "Simulated" | Assignment / annotation | Updates (net_state, net_detail) from (SubsystemState.MOCK, 'Simulated'). | Evaluated in derive_health; state changes may affect later calls. | (net_state, net_detail) |
| 151 | elif ros_robot.state in (LinkState.CONNECTED, LinkState.DEGRADED): | Conditional | Checks ros_robot.state in (LinkState.CONNECTED, LinkState.DEGRADED). | Only the matching branch executes in derive_health. | Branch body |
| 152 | net_state, net_detail = SubsystemState.OK, "Robot DDS traffic received" | Assignment / annotation | Updates (net_state, net_detail) from (SubsystemState.OK, 'Robot DDS traffic received'). | Evaluated in derive_health; state changes may affect later calls. | (net_state, net_detail) |
| 153 | elif low.freshness.received: | Conditional | Checks low.freshness.received. | Only the matching branch executes in derive_health. | Branch body |
| 154 | net_state, net_detail = SubsystemState.STALE, ros_robot.detail | Assignment / annotation | Updates (net_state, net_detail) from (SubsystemState.STALE, ros_robot.detail). | Evaluated in derive_health; state changes may affect later calls. | (net_state, net_detail) |
| 155 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 156 | net_state, net_detail = SubsystemState.OFFLINE, "No robot DDS traffic on this network" | Assignment / annotation | Updates (net_state, net_detail) from (SubsystemState.OFFLINE, 'No robot DDS traffic on this network'). | Evaluated in derive_health; state changes may affect later calls. | (net_state, net_detail) |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | # Sensors: IMU + joint telemetry carried by /low_state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | if low.error: | Conditional | Checks low.error. | Only the matching branch executes in derive_health. | Branch body |
| 160 | sens_state, sens_detail = SubsystemState.ERROR, low.error | Assignment / annotation | Updates (sens_state, sens_detail) from (SubsystemState.ERROR, low.error). | Evaluated in derive_health; state changes may affect later calls. | (sens_state, sens_detail) |
| 161 | elif mock: | Conditional | Checks mock. | Only the matching branch executes in derive_health. | Branch body |
| 162 | sens_state, sens_detail = SubsystemState.MOCK, "Simulated IMU and joints" | Assignment / annotation | Updates (sens_state, sens_detail) from (SubsystemState.MOCK, 'Simulated IMU and joints'). | Evaluated in derive_health; state changes may affect later calls. | (sens_state, sens_detail) |
| 163 | elif low_live: | Conditional | Checks low_live. | Only the matching branch executes in derive_health. | Branch body |
| 164 | count = robot.motors.count if robot.motors else 0 | Assignment / annotation | Updates count from robot.motors.count if robot.motors else 0. | Evaluated in derive_health; state changes may affect later calls. | count |
| 165 | sens_state, sens_detail = SubsystemState.OK, f"IMU + {count} joints via {low.topic}" | Assignment / annotation | Updates (sens_state, sens_detail) from (SubsystemState.OK, f'IMU + {count} joints via {low.topic}'). | Evaluated in derive_health; state changes may affect later calls. | (sens_state, sens_detail) |
| 166 | elif low.freshness.received: | Conditional | Checks low.freshness.received. | Only the matching branch executes in derive_health. | Branch body |
| 167 | sens_state, sens_detail = SubsystemState.STALE, f"{low.topic} stale" | Assignment / annotation | Updates (sens_state, sens_detail) from (SubsystemState.STALE, f'{low.topic} stale'). | Evaluated in derive_health; state changes may affect later calls. | (sens_state, sens_detail) |
| 168 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in derive_health; effects depend on adjacent lines. | Enclosing construct |
| 169 | sens_state, sens_detail = SubsystemState.OFFLINE, f"No {low.topic}" | Assignment / annotation | Updates (sens_state, sens_detail) from (SubsystemState.OFFLINE, f'No {low.topic}'). | Evaluated in derive_health; state changes may affect later calls. | (sens_state, sens_detail) |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | not_configured = "Not integrated yet" | Assignment / annotation | Updates not_configured from 'Not integrated yet'. | Evaluated in derive_health; state changes may affect later calls. | not_configured |
| 172 | return [ | Return | Exits with [SystemHealth(key='robot', label='Robot', state=robot_state, detail=robot_detail), SystemHealth(key='ros', label='ROS 2', state=ros_state, detai…. | Control and any result return to the caller. | Caller |
| 173 | SystemHealth(key="robot", label="Robot", state=robot_state, detail=robot_detail), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when derive_health reaches the expression. | SystemHealth |
| 174 | SystemHealth(key="ros", label="ROS 2", state=ros_state, detail=ros_detail), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when derive_health reaches the expression. | SystemHealth |
| 175 | SystemHealth(key="backend", label="Backend", state=SubsystemState.OK, detail="Serving API"), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when derive_health reaches the expression. | SystemHealth |
| 176 | SystemHealth(key="network", label="Network", state=net_state, detail=net_detail), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when derive_health reaches the expression. | SystemHealth |
| 177 | SystemHealth(key="sensors", label="Sensors", state=sens_state, detail=sens_detail), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when derive_health reaches the expression. | SystemHealth |
| 178 | SystemHealth(key="perception", label="Perception", state=SubsystemState.NOT_CONFIGURED, detail=not_configured), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when derive_health reaches the expression. | SystemHealth |
| 179 | SystemHealth(key="navigation", label="Navigation", state=SubsystemState.NOT_CONFIGURED, detail=not_configured), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when derive_health reaches the expression. | SystemHealth |
| 180 | SystemHealth(key="ai", label="AI", state=SubsystemState.NOT_CONFIGURED, detail=not_configured), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when derive_health reaches the expression. | SystemHealth |
| 181 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | def derive_alerts( | Function definition | Binds derive_alerts with arguments source: DataSource, backend_ros: Link, bridge: BridgeStatus, teleop: TeleopStatus, robot: RobotLiveState . | Defines the callable during module or class initialization; body runs on invocation. | derive_alerts |
| 185 | source: DataSource, | Statement / continuation | Contributes source: DataSource, to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 186 | backend_ros: Link, | Statement / continuation | Contributes backend_ros: Link, to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 187 | bridge: BridgeStatus, | Statement / continuation | Contributes bridge: BridgeStatus, to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 188 | teleop: TeleopStatus, | Statement / continuation | Contributes teleop: TeleopStatus, to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 189 | robot: RobotLiveState, | Statement / continuation | Contributes robot: RobotLiveState, to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 190 | ) -&gt; list[Alert]: | Statement / continuation | Contributes ) -&gt; list[Alert]: to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 191 | alerts: list[Alert] = [] | Assignment / annotation | Updates alerts from []. | Evaluated in derive_alerts; state changes may affect later calls. | alerts |
| 192 | if source == DataSource.MOCK: | Conditional | Checks source == DataSource.MOCK. | Only the matching branch executes in derive_alerts. | Branch body |
| 193 | alerts.append( | Function or method call | Applies alerts.append to Alert(severity=Severity.INFO, subsystem='dashboard', message='Mock mode: all robot data is simulated'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 194 | Alert(severity=Severity.INFO, subsystem="dashboard", | Function or method call | Applies Alert to the configured arguments. | Runs when derive_alerts reaches the expression. | Alert |
| 195 | message="Mock mode: all robot data is simulated") | Statement / continuation | Contributes message="Mock mode: all robot data is simulated") to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 196 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | if backend_ros.state == LinkState.ERROR: | Conditional | Checks backend_ros.state == LinkState.ERROR. | Only the matching branch executes in derive_alerts. | Branch body |
| 198 | alerts.append(Alert(severity=Severity.ERROR, subsystem="ros", message=backend_ros.detail)) | Function or method call | Applies alerts.append to Alert(severity=Severity.ERROR, subsystem='ros', message=backend_ros.detail). | Runs when derive_alerts reaches the expression. | alerts.append |
| 199 | elif backend_ros.state in (LinkState.DISCONNECTED, LinkState.DEGRADED): | Conditional | Checks backend_ros.state in (LinkState.DISCONNECTED, LinkState.DEGRADED). | Only the matching branch executes in derive_alerts. | Branch body |
| 200 | alerts.append(Alert(severity=Severity.WARN, subsystem="ros", message=backend_ros.detail)) | Function or method call | Applies alerts.append to Alert(severity=Severity.WARN, subsystem='ros', message=backend_ros.detail). | Runs when derive_alerts reaches the expression. | alerts.append |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | for name, fresh, error in ( | Iteration | Binds (name, fresh, error) for members of (('bridge status', bridge.freshness, bridge.error), ('teleop status', teleop.freshness, teleop.error)). | Repeats the enclosed operations in derive_alerts. | Loop body |
| 203 | ("bridge status", bridge.freshness, bridge.error), | Statement / continuation | Contributes ("bridge status", bridge.freshness, bridge.error), to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 204 | ("teleop status", teleop.freshness, teleop.error), | Statement / continuation | Contributes ("teleop status", teleop.freshness, teleop.error), to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 205 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 206 | if error: | Conditional | Checks error. | Only the matching branch executes in derive_alerts. | Branch body |
| 207 | alerts.append(Alert(severity=Severity.ERROR, subsystem="ros", message=f"{name}: {error}")) | Function or method call | Applies alerts.append to Alert(severity=Severity.ERROR, subsystem='ros', message=f'{name}: {error}'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 208 | elif not fresh.received: | Conditional | Checks not fresh.received. | Only the matching branch executes in derive_alerts. | Branch body |
| 209 | alerts.append(Alert(severity=Severity.WARN, subsystem="ros", message=f"No {name} received")) | Function or method call | Applies alerts.append to Alert(severity=Severity.WARN, subsystem='ros', message=f'No {name} received'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 210 | elif fresh.stale: | Conditional | Checks fresh.stale. | Only the matching branch executes in derive_alerts. | Branch body |
| 211 | alerts.append( | Function or method call | Applies alerts.append to Alert(severity=Severity.WARN, subsystem='ros', message=f'{name} stale ({fresh.age_ms} ms old)'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 212 | Alert(severity=Severity.WARN, subsystem="ros", | Function or method call | Applies Alert to the configured arguments. | Runs when derive_alerts reaches the expression. | Alert |
| 213 | message=f"{name} stale ({fresh.age_ms} ms old)") | Statement / continuation | Contributes message=f"{name} stale ({fresh.age_ms} ms old)") to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 214 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | if bridge.freshness.received and not bridge.freshness.stale: | Conditional | Checks bridge.freshness.received and (not bridge.freshness.stale). | Only the matching branch executes in derive_alerts. | Branch body |
| 217 | if bridge.application_state == ApplicationState.ERROR: | Conditional | Checks bridge.application_state == ApplicationState.ERROR. | Only the matching branch executes in derive_alerts. | Branch body |
| 218 | alerts.append(Alert(severity=Severity.ERROR, subsystem="application", | Function or method call | Applies alerts.append to Alert(severity=Severity.ERROR, subsystem='application', message='Application state machine in ERROR'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 219 | message="Application state machine in ERROR")) | Statement / continuation | Contributes message="Application state machine in ERROR")) to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 220 | elif bridge.application_state == ApplicationState.SHUTDOWN: | Conditional | Checks bridge.application_state == ApplicationState.SHUTDOWN. | Only the matching branch executes in derive_alerts. | Branch body |
| 221 | alerts.append(Alert(severity=Severity.WARN, subsystem="application", | Function or method call | Applies alerts.append to Alert(severity=Severity.WARN, subsystem='application', message='Application state machine in SHUTDOWN'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 222 | message="Application state machine in SHUTDOWN")) | Statement / continuation | Contributes message="Application state machine in SHUTDOWN")) to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | # A watchdog timeout only matters while the operator holds the deadman | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 225 | # (commands stopped arriving mid-operation). With the deadman released it | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 226 | # is the expected idle state, e.g. after STOP or a dashboard restart. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | benign_timeout = teleop.reason == "WATCHDOG_TIMEOUT" and teleop.deadman is False | Assignment / annotation | Updates benign_timeout from teleop.reason == 'WATCHDOG_TIMEOUT' and teleop.deadman is False. | Evaluated in derive_alerts; state changes may affect later calls. | benign_timeout |
| 228 | if ( | Conditional | Checks teleop.state == TeleopState.STOP_REQUIRED and teleop.reason in WARN_TELEOP_REASONS and (not benign_timeout). | Only the matching branch executes in derive_alerts. | Branch body |
| 229 | teleop.state == TeleopState.STOP_REQUIRED | Statement / continuation | Contributes teleop.state == TeleopState.STOP_REQUIRED to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 230 | and teleop.reason in WARN_TELEOP_REASONS | Statement / continuation | Contributes and teleop.reason in WARN_TELEOP_REASONS to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 231 | and not benign_timeout | Statement / continuation | Contributes and not benign_timeout to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 232 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 233 | alerts.append(Alert(severity=Severity.WARN, subsystem="teleop", | Function or method call | Applies alerts.append to Alert(severity=Severity.WARN, subsystem='teleop', message=f'Stop required: {teleop.reason}'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 234 | message=f"Stop required: {teleop.reason}")) | Statement / continuation | Contributes message=f"Stop required: {teleop.reason}")) to the surrounding expression, declaration or configuration. | Interpreted in derive_alerts; effects depend on adjacent lines. | Enclosing construct |
| 235 | if teleop.reason and teleop.reason.startswith("WRAPPER_REJECTED"): | Conditional | Checks teleop.reason and teleop.reason.startswith('WRAPPER_REJECTED'). | Only the matching branch executes in derive_alerts. | Branch body |
| 236 | alerts.append(Alert(severity=Severity.WARN, subsystem="teleop", message=teleop.reason)) | Function or method call | Applies alerts.append to Alert(severity=Severity.WARN, subsystem='teleop', message=teleop.reason). | Runs when derive_alerts reaches the expression. | alerts.append |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | # Robot topics (observation only; the robot's own controllers handle safety). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 239 | if robot.link.state == LinkState.ERROR: | Conditional | Checks robot.link.state == LinkState.ERROR. | Only the matching branch executes in derive_alerts. | Branch body |
| 240 | alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message=robot.link.detail)) | Function or method call | Applies alerts.append to Alert(severity=Severity.ERROR, subsystem='robot', message=robot.link.detail). | Runs when derive_alerts reaches the expression. | alerts.append |
| 241 | elif source == DataSource.ROS and robot.link.state in (LinkState.DISCONNECTED, LinkState.DEGRADED): | Conditional | Checks source == DataSource.ROS and robot.link.state in (LinkState.DISCONNECTED, LinkState.DEGRADED). | Only the matching branch executes in derive_alerts. | Branch body |
| 242 | alerts.append(Alert(severity=Severity.WARN, subsystem="robot", message=robot.link.detail)) | Function or method call | Applies alerts.append to Alert(severity=Severity.WARN, subsystem='robot', message=robot.link.detail). | Runs when derive_alerts reaches the expression. | alerts.append |
| 243 | for topic in robot.topics: | Iteration | Binds topic for members of robot.topics. | Repeats the enclosed operations in derive_alerts. | Loop body |
| 244 | if topic.error: | Conditional | Checks topic.error. | Only the matching branch executes in derive_alerts. | Branch body |
| 245 | alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message=f"{topic.topic}: {topic.error}")) | Function or method call | Applies alerts.append to Alert(severity=Severity.ERROR, subsystem='robot', message=f'{topic.topic}: {topic.error}'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 246 | if robot.fall_state == "HAS_FALLEN": | Conditional | Checks robot.fall_state == 'HAS_FALLEN'. | Only the matching branch executes in derive_alerts. | Branch body |
| 247 | alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message="Robot reports HAS_FALLEN")) | Function or method call | Applies alerts.append to Alert(severity=Severity.ERROR, subsystem='robot', message='Robot reports HAS_FALLEN'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 248 | elif robot.fall_state == "IS_FALLING": | Conditional | Checks robot.fall_state == 'IS_FALLING'. | Only the matching branch executes in derive_alerts. | Branch body |
| 249 | alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message="Robot reports IS_FALLING")) | Function or method call | Applies alerts.append to Alert(severity=Severity.ERROR, subsystem='robot', message='Robot reports IS_FALLING'). | Runs when derive_alerts reaches the expression. | alerts.append |
| 250 | return alerts | Return | Exits with alerts. | Control and any result return to the caller. | Caller |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | # Why the AI page is read-only for Booster (moved from api/ai.py in Stage 08). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | AI_CONTROL_DETAIL = ( | Assignment / annotation | Updates AI_CONTROL_DETAIL from 'The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. The ROS bridge exposes no interface for it, so the dashboard only read…. | Evaluated in module / file scope; state changes may affect later calls. | AI_CONTROL_DETAIL |
| 255 | "The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. " | Statement / continuation | Contributes "The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | "The ROS bridge exposes no interface for it, so the dashboard only reads its subtitles." | Statement / continuation | Contributes "The ROS bridge exposes no interface for it, so the dashboard only reads its subtitles." to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | class StatusService: | Class definition | Binds StatusService with bases object. | Class body is evaluated when the definition is reached. | StatusService |
| 261 | def __init__(self, settings: Settings, feed: TelemetryFeed) -&gt; None: | Function definition | Binds __init__ with arguments self, settings: Settings, feed: TelemetryFeed . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 262 | self._settings = settings | Assignment / annotation | Updates self._settings from settings. | Evaluated in StatusService.__init__; state changes may affect later calls. | self._settings |
| 263 | self._feed = feed | Assignment / annotation | Updates self._feed from feed. | Evaluated in StatusService.__init__; state changes may affect later calls. | self._feed |
| 264 | # Fails at startup if the feed cannot say which robot it serves. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 265 | self._robot_id = source_robot_id(feed, "telemetry feed") | Assignment / annotation | Updates self._robot_id from source_robot_id(feed, 'telemetry feed'). | Evaluated in StatusService.__init__; state changes may affect later calls. | self._robot_id |
| 266 | self._started_mono = time.monotonic() | Assignment / annotation | Updates self._started_mono from time.monotonic(). | Evaluated in StatusService.__init__; state changes may affect later calls. | self._started_mono |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in StatusService; effects depend on adjacent lines. | Enclosing construct |
| 269 | def robot_id(self) -&gt; RobotId: | Function definition | Binds robot_id with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | robot_id |
| 270 | """The robot whose data this service reports (from the feed).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 271 | return self._robot_id | Return | Exits with self._robot_id. | Control and any result return to the caller. | Caller |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in StatusService; effects depend on adjacent lines. | Enclosing construct |
| 274 | def source(self) -&gt; DataSource: | Function definition | Binds source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | source |
| 275 | """Data source of the feed (MOCK or ROS).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 276 | return self._feed.source | Return | Exits with self._feed.source. | Control and any result return to the caller. | Caller |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in StatusService; effects depend on adjacent lines. | Enclosing construct |
| 279 | def uptime_s(self) -&gt; float: | Function definition | Binds uptime_s with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | uptime_s |
| 280 | return time.monotonic() - self._started_mono | Return | Exits with time.monotonic() - self._started_mono. | Control and any result return to the caller. | Caller |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | def ai_state(self, limit: int = 100) -&gt; AiState: | Function definition | Binds ai_state with arguments self, limit: int=100 . | Defines the callable during module or class initialization; body runs on invocation. | ai_state |
| 283 | """The robot's AI conversation from its subtitle topic (read-only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 284 | subtitles = self._feed.subtitles | Assignment / annotation | Updates subtitles from self._feed.subtitles. | Evaluated in StatusService.ai_state; state changes may affect later calls. | subtitles |
| 285 | messages, age = subtitles.stats() | Assignment / annotation | Updates (messages, age) from subtitles.stats(). | Evaluated in StatusService.ai_state; state changes may affect later calls. | (messages, age) |
| 286 | entries = [ | Assignment / annotation | Updates entries from [SubtitleEntryModel(**{k: v for k, v in asdict(e).items() if k != 'user_id'}) for e in subtitles.entries(limit)]. | Evaluated in StatusService.ai_state; state changes may affect later calls. | entries |
| 287 | SubtitleEntryModel(**{k: v for k, v in asdict(e).items() if k != "user_id"}) | Function or method call | Applies SubtitleEntryModel to the configured arguments. | Runs when StatusService.ai_state reaches the expression. | SubtitleEntryModel |
| 288 | for e in subtitles.entries(limit) | Function or method call | Applies subtitles.entries to limit. | Runs when StatusService.ai_state reaches the expression. | subtitles.entries |
| 289 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | return AiState( | Return | Exits with AiState(robot_id=self._robot_id, source=self._feed.source, subtitle_topic=self._settings.robot_topics.ai_subtitle, messages=messages, last_messa…. | Control and any result return to the caller. | Caller |
| 291 | # The subtitles come from the feed's robot (source identity). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 292 | robot_id=self._robot_id, | Statement / continuation | Contributes robot_id=self._robot_id, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.ai_state; effects depend on adjacent lines. | Enclosing construct |
| 293 | source=self._feed.source, | Statement / continuation | Contributes source=self._feed.source, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.ai_state; effects depend on adjacent lines. | Enclosing construct |
| 294 | subtitle_topic=self._settings.robot_topics.ai_subtitle, | Statement / continuation | Contributes subtitle_topic=self._settings.robot_topics.ai_subtitle, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.ai_state; effects depend on adjacent lines. | Enclosing construct |
| 295 | messages=messages, | Statement / continuation | Contributes messages=messages, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.ai_state; effects depend on adjacent lines. | Enclosing construct |
| 296 | last_message_age_s=round(age, 2) if age is not None else None, | Function or method call | Applies round to age, 2. | Runs when StatusService.ai_state reaches the expression. | round |
| 297 | entries=entries, | Statement / continuation | Contributes entries=entries, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.ai_state; effects depend on adjacent lines. | Enclosing construct |
| 298 | control_detail=AI_CONTROL_DETAIL, | Statement / continuation | Contributes control_detail=AI_CONTROL_DETAIL, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.ai_state; effects depend on adjacent lines. | Enclosing construct |
| 299 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | def snapshot(self) -&gt; DashboardSnapshot: | Function definition | Binds snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 302 | s = self._settings | Assignment / annotation | Updates s from self._settings. | Evaluated in StatusService.snapshot; state changes may affect later calls. | s |
| 303 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in StatusService.snapshot; state changes may affect later calls. | now |
| 304 | cache = self._feed.cache | Assignment / annotation | Updates cache from self._feed.cache. | Evaluated in StatusService.snapshot; state changes may affect later calls. | cache |
| 305 | bridge = translate_bridge_status(cache.get(s.topics.bridge_status), s.bridge_stale_ms, now) | Assignment / annotation | Updates bridge from translate_bridge_status(cache.get(s.topics.bridge_status), s.bridge_stale_ms, now). | Evaluated in StatusService.snapshot; state changes may affect later calls. | bridge |
| 306 | teleop = translate_teleop_status(cache.get(s.topics.teleop_status), s.teleop_stale_ms, now) | Assignment / annotation | Updates teleop from translate_teleop_status(cache.get(s.topics.teleop_status), s.teleop_stale_ms, now). | Evaluated in StatusService.snapshot; state changes may affect later calls. | teleop |
| 307 | capabilities = translate_capabilities( | Assignment / annotation | Updates capabilities from translate_capabilities(cache.get(s.topics.bridge_capabilities), teleop, s.capabilities_stale_ms, now). | Evaluated in StatusService.snapshot; state changes may affect later calls. | capabilities |
| 308 | cache.get(s.topics.bridge_capabilities), teleop, s.capabilities_stale_ms, now | Function or method call | Applies cache.get to s.topics.bridge_capabilities. | Runs when StatusService.snapshot reaches the expression. | cache.get |
| 309 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 310 | backend_ros = self._feed.backend_ros_link() | Assignment / annotation | Updates backend_ros from self._feed.backend_ros_link(). | Evaluated in StatusService.snapshot; state changes may affect later calls. | backend_ros |
| 311 | source = self._feed.source | Assignment / annotation | Updates source from self._feed.source. | Evaluated in StatusService.snapshot; state changes may affect later calls. | source |
| 312 | robot_live = translate_robot_state(cache, s, self._feed.ros_robot_link(), source, now) | Assignment / annotation | Updates robot_live from translate_robot_state(cache, s, self._feed.ros_robot_link(), source, now). | Evaluated in StatusService.snapshot; state changes may affect later calls. | robot_live |
| 313 | ros_robot = robot_live.link | Assignment / annotation | Updates ros_robot from robot_live.link. | Evaluated in StatusService.snapshot; state changes may affect later calls. | ros_robot |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | # The robot's SDK publishes its state on DDS; receiving it is the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 316 | # evidence that the SDK side is up. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 317 | if source == DataSource.MOCK: | Conditional | Checks source == DataSource.MOCK. | Only the matching branch executes in StatusService.snapshot. | Branch body |
| 318 | sdk, sdk_detail = SubsystemState.MOCK, "Booster SDK not used in mock mode" | Assignment / annotation | Updates (sdk, sdk_detail) from (SubsystemState.MOCK, 'Booster SDK not used in mock mode'). | Evaluated in StatusService.snapshot; state changes may affect later calls. | (sdk, sdk_detail) |
| 319 | elif ros_robot.state in (LinkState.CONNECTED, LinkState.DEGRADED): | Conditional | Checks ros_robot.state in (LinkState.CONNECTED, LinkState.DEGRADED). | Only the matching branch executes in StatusService.snapshot. | Branch body |
| 320 | sdk, sdk_detail = SubsystemState.OK, "Robot SDK publishing state on DDS" | Assignment / annotation | Updates (sdk, sdk_detail) from (SubsystemState.OK, 'Robot SDK publishing state on DDS'). | Evaluated in StatusService.snapshot; state changes may affect later calls. | (sdk, sdk_detail) |
| 321 | elif ros_robot.state == LinkState.ERROR: | Conditional | Checks ros_robot.state == LinkState.ERROR. | Only the matching branch executes in StatusService.snapshot. | Branch body |
| 322 | sdk, sdk_detail = SubsystemState.ERROR, ros_robot.detail | Assignment / annotation | Updates (sdk, sdk_detail) from (SubsystemState.ERROR, ros_robot.detail). | Evaluated in StatusService.snapshot; state changes may affect later calls. | (sdk, sdk_detail) |
| 323 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 324 | sdk, sdk_detail = SubsystemState.UNKNOWN, "No robot state received" | Assignment / annotation | Updates (sdk, sdk_detail) from (SubsystemState.UNKNOWN, 'No robot state received'). | Evaluated in StatusService.snapshot; state changes may affect later calls. | (sdk, sdk_detail) |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | states_topic = _robot_topic(robot_live, "robot_states") | Assignment / annotation | Updates states_topic from _robot_topic(robot_live, 'robot_states'). | Evaluated in StatusService.snapshot; state changes may affect later calls. | states_topic |
| 327 | mode_live = states_topic.freshness.received and not states_topic.freshness.stale | Assignment / annotation | Updates mode_live from states_topic.freshness.received and (not states_topic.freshness.stale). | Evaluated in StatusService.snapshot; state changes may affect later calls. | mode_live |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | robot = RobotStatus( | Assignment / annotation | Updates robot from RobotStatus(link=ros_robot, sdk=sdk, sdk_detail=sdk_detail, application_state=bridge.application_state if bridge.freshness.received and (not bridge.freshness.s…. | Evaluated in StatusService.snapshot; state changes may affect later calls. | robot |
| 330 | link=ros_robot, | Statement / continuation | Contributes link=ros_robot, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 331 | sdk=sdk, | Statement / continuation | Contributes sdk=sdk, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 332 | sdk_detail=sdk_detail, | Statement / continuation | Contributes sdk_detail=sdk_detail, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 333 | application_state=( | Statement / continuation | Contributes application_state=( to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 334 | bridge.application_state | Statement / continuation | Contributes bridge.application_state to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 335 | if bridge.freshness.received and not bridge.freshness.stale | Statement / continuation | Contributes if bridge.freshness.received and not bridge.freshness.stale to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 336 | else ApplicationState.UNKNOWN | Statement / continuation | Contributes else ApplicationState.UNKNOWN to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 337 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 338 | robot_mode=robot_live.mode if mode_live else None, | Statement / continuation | Contributes robot_mode=robot_live.mode if mode_live else None, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 339 | execution=derive_execution(bridge, teleop), | Function or method call | Applies derive_execution to bridge, teleop. | Runs when StatusService.snapshot reaches the expression. | derive_execution |
| 340 | uptime_s=None, | Statement / continuation | Contributes uptime_s=None, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 341 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 342 | return DashboardSnapshot( | Return | Exits with DashboardSnapshot(robot_id=self._robot_id, source=source, server_time=time.time() * 1000.0, backend=BackendInfo(version=__version__, uptime_s=ro…. | Control and any result return to the caller. | Caller |
| 343 | robot_id=self._robot_id, | Statement / continuation | Contributes robot_id=self._robot_id, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 344 | source=source, | Statement / continuation | Contributes source=source, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 345 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when StatusService.snapshot reaches the expression. | time.time |
| 346 | backend=BackendInfo(version=__version__, uptime_s=round(self.uptime_s, 1), mode=source), | Function or method call | Applies BackendInfo to the configured arguments. | Runs when StatusService.snapshot reaches the expression. | BackendInfo |
| 347 | connections=Connections(backend_ros=backend_ros, ros_robot=ros_robot), | Function or method call | Applies Connections to the configured arguments. | Runs when StatusService.snapshot reaches the expression. | Connections |
| 348 | robot=robot, | Statement / continuation | Contributes robot=robot, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 349 | bridge=bridge, | Statement / continuation | Contributes bridge=bridge, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 350 | teleop=teleop, | Statement / continuation | Contributes teleop=teleop, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 351 | robot_state=robot_live, | Statement / continuation | Contributes robot_state=robot_live, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 352 | capabilities=capabilities, | Statement / continuation | Contributes capabilities=capabilities, to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 353 | health=derive_health(source, backend_ros, ros_robot, bridge, teleop, robot_live), | Function or method call | Applies derive_health to source, backend_ros, ros_robot, bridge, teleop, robot_live. | Runs when StatusService.snapshot reaches the expression. | derive_health |
| 354 | alerts=derive_alerts(source, backend_ros, bridge, teleop, robot_live), | Function or method call | Applies derive_alerts to source, backend_ros, bridge, teleop, robot_live. | Runs when StatusService.snapshot reaches the expression. | derive_alerts |
| 355 | limits=LocomotionLimitsModel( | Function or method call | Applies LocomotionLimitsModel to the configured arguments. | Runs when StatusService.snapshot reaches the expression. | LocomotionLimitsModel |
| 356 | vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max | Statement / continuation | Contributes vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max to the surrounding expression, declaration or configuration. | Interpreted in StatusService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 357 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 358 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-4e5df9dffb2237"></a>

#### 10.316 Booster_T2/dashboard/backend/app/robots/booster_t2/subtitle_log.py

- Package and format — · python · dashboard Python service. 91 lines.
- Role Conversation log built from the robot's AI subtitle stream (read-only)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py](part_038.md#f-c4b402bfd10788), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py](#f-e8f80e038c4c94), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](#f-1df37cda30938b), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_ai.py](part_044.md#f-d113d26d59aac0).
- Definitions SubtitleEntry L25, SubtitleLog L37, __init__ L38, add L45, entries L83, stats L87.

**Original source with line numbers**

```python
    1  """Conversation log built from the robot's AI subtitle stream (read-only).
    2  
    3  The Booster AI service publishes rt/ai_subtitle (booster_interface/Subtitle)
    4  while it runs: recognized human speech (ASR) and the robot's own replies,
    5  with ``user_id == "BoosterRobot"`` marking robot text. Text arrives in
    6  chunks; a chunk that is not yet ``definite`` is refined by the next chunk
    7  from the same speaker in the same round, so it replaces the open entry
    8  instead of adding a new line.
    9  
   10  Thread-safe: the ROS executor thread appends, the API thread reads.
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  import threading
   16  import time
   17  from collections import deque
   18  from dataclasses import dataclass, replace
   19  from typing import Any, Optional
   20  
   21  ROBOT_USER_ID = "BoosterRobot"
   22  
   23  
   24  @dataclass(frozen=True)
   25  class SubtitleEntry:
   26      seq: int
   27      text: str
   28      from_robot: bool
   29      user_id: str
   30      language: str
   31      round_id: int
   32      definite: bool
   33      first_wall_ms: float
   34      last_wall_ms: float
   35  
   36  
   37  class SubtitleLog:
   38      def __init__(self, capacity: int = 200) -> None:
   39          self._lock = threading.Lock()
   40          self._entries: deque[SubtitleEntry] = deque(maxlen=capacity)
   41          self._seq = 0
   42          self._messages = 0
   43          self._last_mono: Optional[float] = None
   44  
   45      def add(self, data: dict[str, Any], wall_ms: Optional[float] = None) -> None:
   46          text = str(data.get("text") or "").strip()
   47          if not text:
   48              return
   49          wall = wall_ms if wall_ms is not None else time.time() * 1000.0
   50          user = str(data.get("user_id") or "")
   51          round_id = int(data.get("round_id") or 0)
   52          definite = bool(data.get("definite"))
   53          with self._lock:
   54              self._messages += 1
   55              self._last_mono = time.monotonic()
   56              open_entry = next(
   57                  (
   58                      e
   59                      for e in reversed(self._entries)
   60                      if e.user_id == user and e.round_id == round_id and not e.definite
   61                  ),
   62                  None,
   63              )
   64              if open_entry is not None:
   65                  idx = self._entries.index(open_entry)
   66                  self._entries[idx] = replace(open_entry, text=text, definite=definite, last_wall_ms=wall)
   67                  return
   68              self._seq += 1
   69              self._entries.append(
   70                  SubtitleEntry(
   71                      seq=self._seq,
   72                      text=text,
   73                      from_robot=user == ROBOT_USER_ID,
   74                      user_id=user,
   75                      language=str(data.get("language") or ""),
   76                      round_id=round_id,
   77                      definite=definite,
   78                      first_wall_ms=wall,
   79                      last_wall_ms=wall,
   80                  )
   81              )
   82  
   83      def entries(self, limit: int = 100) -> list[SubtitleEntry]:
   84          with self._lock:
   85              return list(self._entries)[-limit:]
   86  
   87      def stats(self) -> tuple[int, Optional[float]]:
   88          """(messages received, seconds since the last one or None)."""
   89          with self._lock:
   90              age = None if self._last_mono is None else time.monotonic() - self._last_mono
   91              return self._messages, age
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Conversation log built from the robot's AI subtitle stream (read-only). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The Booster AI service publishes rt/ai_subtitle (booster_interface/Subtitle) | Statement / continuation | Contributes The Booster AI service publishes rt/ai_subtitle (booster_interface/Subtitle) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | while it runs: recognized human speech (ASR) and the robot's own replies, | Statement / continuation | Contributes while it runs: recognized human speech (ASR) and the robot's own replies, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | with ``user_id == "BoosterRobot"`` marking robot text. Text arrives in | Statement / continuation | Contributes with ``user_id == "BoosterRobot"`` marking robot text. Text arrives in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | chunks; a chunk that is not yet ``definite`` is refined by the next chunk | Statement / continuation | Contributes chunks; a chunk that is not yet ``definite`` is refined by the next chunk to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | from the same speaker in the same round, so it replaces the open entry | Statement / continuation | Contributes from the same speaker in the same round, so it replaces the open entry to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | instead of adding a new line. | Statement / continuation | Contributes instead of adding a new line. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | Thread-safe: the ROS executor thread appends, the API thread reads. | Statement / continuation | Contributes Thread-safe: the ROS executor thread appends, the API thread reads. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from dataclasses import dataclass, replace | Python import | from dataclasses import dataclass, replace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | ROBOT_USER_ID = "BoosterRobot" | Assignment / annotation | Updates ROBOT_USER_ID from 'BoosterRobot'. | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_USER_ID |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 25 | class SubtitleEntry: | Class definition | Binds SubtitleEntry with bases object. | Class body is evaluated when the definition is reached. | SubtitleEntry |
| 26 | seq: int | Assignment / annotation | Updates seq from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | seq |
| 27 | text: str | Assignment / annotation | Updates text from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | text |
| 28 | from_robot: bool | Assignment / annotation | Updates from_robot from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | from_robot |
| 29 | user_id: str | Assignment / annotation | Updates user_id from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | user_id |
| 30 | language: str | Assignment / annotation | Updates language from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | language |
| 31 | round_id: int | Assignment / annotation | Updates round_id from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | round_id |
| 32 | definite: bool | Assignment / annotation | Updates definite from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | definite |
| 33 | first_wall_ms: float | Assignment / annotation | Updates first_wall_ms from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | first_wall_ms |
| 34 | last_wall_ms: float | Assignment / annotation | Updates last_wall_ms from (annotation only). | Evaluated in SubtitleEntry; state changes may affect later calls. | last_wall_ms |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | class SubtitleLog: | Class definition | Binds SubtitleLog with bases object. | Class body is evaluated when the definition is reached. | SubtitleLog |
| 38 | def __init__(self, capacity: int = 200) -&gt; None: | Function definition | Binds __init__ with arguments self, capacity: int=200 . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 39 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in SubtitleLog.__init__; state changes may affect later calls. | self._lock |
| 40 | self._entries: deque[SubtitleEntry] = deque(maxlen=capacity) | Assignment / annotation | Updates self._entries from deque(maxlen=capacity). | Evaluated in SubtitleLog.__init__; state changes may affect later calls. | self._entries |
| 41 | self._seq = 0 | Assignment / annotation | Updates self._seq from 0. | Evaluated in SubtitleLog.__init__; state changes may affect later calls. | self._seq |
| 42 | self._messages = 0 | Assignment / annotation | Updates self._messages from 0. | Evaluated in SubtitleLog.__init__; state changes may affect later calls. | self._messages |
| 43 | self._last_mono: Optional[float] = None | Assignment / annotation | Updates self._last_mono from None. | Evaluated in SubtitleLog.__init__; state changes may affect later calls. | self._last_mono |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def add(self, data: dict[str, Any], wall_ms: Optional[float] = None) -&gt; None: | Function definition | Binds add with arguments self, data: dict[str, Any], wall_ms: Optional[float]=None . | Defines the callable during module or class initialization; body runs on invocation. | add |
| 46 | text = str(data.get("text") or "").strip() | Assignment / annotation | Updates text from str(data.get('text') or '').strip(). | Evaluated in SubtitleLog.add; state changes may affect later calls. | text |
| 47 | if not text: | Conditional | Checks not text. | Only the matching branch executes in SubtitleLog.add. | Branch body |
| 48 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 49 | wall = wall_ms if wall_ms is not None else time.time() * 1000.0 | Assignment / annotation | Updates wall from wall_ms if wall_ms is not None else time.time() * 1000.0. | Evaluated in SubtitleLog.add; state changes may affect later calls. | wall |
| 50 | user = str(data.get("user_id") or "") | Assignment / annotation | Updates user from str(data.get('user_id') or ''). | Evaluated in SubtitleLog.add; state changes may affect later calls. | user |
| 51 | round_id = int(data.get("round_id") or 0) | Assignment / annotation | Updates round_id from int(data.get('round_id') or 0). | Evaluated in SubtitleLog.add; state changes may affect later calls. | round_id |
| 52 | definite = bool(data.get("definite")) | Assignment / annotation | Updates definite from bool(data.get('definite')). | Evaluated in SubtitleLog.add; state changes may affect later calls. | definite |
| 53 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 54 | self._messages += 1 | Assignment / annotation | Updates self._messages from 1. | Evaluated in SubtitleLog.add; state changes may affect later calls. | self._messages |
| 55 | self._last_mono = time.monotonic() | Assignment / annotation | Updates self._last_mono from time.monotonic(). | Evaluated in SubtitleLog.add; state changes may affect later calls. | self._last_mono |
| 56 | open_entry = next( | Assignment / annotation | Updates open_entry from next((e for e in reversed(self._entries) if e.user_id == user and e.round_id == round_id and (not e.definite)), None). | Evaluated in SubtitleLog.add; state changes may affect later calls. | open_entry |
| 57 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | e | Statement / continuation | Contributes e to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 59 | for e in reversed(self._entries) | Function or method call | Applies reversed to self._entries. | Runs when SubtitleLog.add reaches the expression. | reversed |
| 60 | if e.user_id == user and e.round_id == round_id and not e.definite | Statement / continuation | Contributes if e.user_id == user and e.round_id == round_id and not e.definite to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 61 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | if open_entry is not None: | Conditional | Checks open_entry is not None. | Only the matching branch executes in SubtitleLog.add. | Branch body |
| 65 | idx = self._entries.index(open_entry) | Assignment / annotation | Updates idx from self._entries.index(open_entry). | Evaluated in SubtitleLog.add; state changes may affect later calls. | idx |
| 66 | self._entries[idx] = replace(open_entry, text=text, definite=definite, last_wall_ms=wall) | Assignment / annotation | Updates self._entries[idx] from replace(open_entry, text=text, definite=definite, last_wall_ms=wall). | Evaluated in SubtitleLog.add; state changes may affect later calls. | self._entries[idx] |
| 67 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 68 | self._seq += 1 | Assignment / annotation | Updates self._seq from 1. | Evaluated in SubtitleLog.add; state changes may affect later calls. | self._seq |
| 69 | self._entries.append( | Function or method call | Applies self._entries.append to SubtitleEntry(seq=self._seq, text=text, from_robot=user == ROBOT_USER_ID, user_id=user, language=str(data.get('language') or ''), round_id=round…. | Runs when SubtitleLog.add reaches the expression. | self._entries.append |
| 70 | SubtitleEntry( | Function or method call | Applies SubtitleEntry to the configured arguments. | Runs when SubtitleLog.add reaches the expression. | SubtitleEntry |
| 71 | seq=self._seq, | Statement / continuation | Contributes seq=self._seq, to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 72 | text=text, | Statement / continuation | Contributes text=text, to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 73 | from_robot=user == ROBOT_USER_ID, | Statement / continuation | Contributes from_robot=user == ROBOT_USER_ID, to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 74 | user_id=user, | Statement / continuation | Contributes user_id=user, to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 75 | language=str(data.get("language") or ""), | Function or method call | Applies str to data.get('language') or ''. | Runs when SubtitleLog.add reaches the expression. | str |
| 76 | round_id=round_id, | Statement / continuation | Contributes round_id=round_id, to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 77 | definite=definite, | Statement / continuation | Contributes definite=definite, to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 78 | first_wall_ms=wall, | Statement / continuation | Contributes first_wall_ms=wall, to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 79 | last_wall_ms=wall, | Statement / continuation | Contributes last_wall_ms=wall, to the surrounding expression, declaration or configuration. | Interpreted in SubtitleLog.add; effects depend on adjacent lines. | Enclosing construct |
| 80 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def entries(self, limit: int = 100) -&gt; list[SubtitleEntry]: | Function definition | Binds entries with arguments self, limit: int=100 . | Defines the callable during module or class initialization; body runs on invocation. | entries |
| 84 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 85 | return list(self._entries)[-limit:] | Return | Exits with list(self._entries)[-limit:]. | Control and any result return to the caller. | Caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def stats(self) -&gt; tuple[int, Optional[float]]: | Function definition | Binds stats with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | stats |
| 88 | """(messages received, seconds since the last one or None).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 89 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 90 | age = None if self._last_mono is None else time.monotonic() - self._last_mono | Assignment / annotation | Updates age from None if self._last_mono is None else time.monotonic() - self._last_mono. | Evaluated in SubtitleLog.stats; state changes may affect later calls. | age |
| 91 | return self._messages, age | Return | Exits with (self._messages, age). | Control and any result return to the caller. | Caller |

<a id="f-bc0c236ff9ecd0"></a>

#### 10.317 Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py

- Package and format — · python · dashboard Python service. 173 lines.
- Role Forwards operator teleop requests to the active feed..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py](part_038.md#f-c4b402bfd10788), [Booster_T2/dashboard/backend/app/robots/identity.py](#f-89fd41027f1ac1), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_command_target_guard.py](part_045.md#f-14d35e15cdc0cb), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21).
- Definitions CommandRejected L33, FeedUnavailable L40, TeleopService L47, __init__ L36, __init__ L43, __init__ L48, _log L62, _audit_forward L66, _result L78, _guard L90, _forward L100, cmd_vel L107, deadman L124, execute_request L132, stop L139, enforce_deadman_lease L157.

**Original source with line numbers**

```python
    1  """Forwards operator teleop requests to the active feed.
    2  
    3  Responsibilities are deliberately narrow:
    4  
    5  * reject malformed / out-of-limit requests early with a clear message
    6    (the ROS teleop core re-validates independently and remains authoritative);
    7  * forward requests to the existing ROS teleop topics;
    8  * release a held deadman if the UI stops refreshing it (lease), so a closed
    9    browser tab cannot leave the deadman latched.
   10  
   11  This is not a safety controller and does not decide whether motion is
   12  authorized; the teleop core's decision is reported back via status.
   13  """
   14  
   15  from __future__ import annotations
   16  
   17  import threading
   18  import time
   19  from typing import Optional
   20  
   21  from app.config.settings import Settings
   22  from app.models.api import CmdVelRequest, CommandResult
   23  from app.models.common import ErrorCode, execution_mode_for
   24  from app.models.status import Severity
   25  from app.robots.identity import source_robot_id
   26  from app.services.command_guard import ActiveRobotSource, ensure_command_target
   27  from app.services.command_policy import CommandKind
   28  from app.services.errors import ApiProblem
   29  from app.robots.booster_t2.feed import TelemetryFeed
   30  from app.services.log_service import LogService
   31  
   32  
   33  class CommandRejected(ApiProblem, ValueError):
   34      """HTTP 422 ``COMMAND_REJECTED``: the request breaks a backend limit."""
   35  
   36      def __init__(self, message: str, robot_id: str) -> None:
   37          super().__init__(ErrorCode.COMMAND_REJECTED, message, robot_id=robot_id)
   38  
   39  
   40  class FeedUnavailable(ApiProblem, RuntimeError):
   41      """HTTP 503 ``RUNTIME_UNAVAILABLE`` (retryable): the feed could not publish."""
   42  
   43      def __init__(self, message: str, robot_id: str) -> None:
   44          super().__init__(ErrorCode.RUNTIME_UNAVAILABLE, message, robot_id=robot_id)
   45  
   46  
   47  class TeleopService:
   48      def __init__(
   49          self, settings: Settings, feed: TelemetryFeed, logs: LogService, registry: ActiveRobotSource
   50      ) -> None:
   51          self._settings = settings
   52          self._feed = feed
   53          self._logs = logs
   54          self._registry = registry
   55          # The teleop topics belong to the feed's robot: that is the command target.
   56          self.robot_id = source_robot_id(feed, "teleop command path")
   57          self._lock = threading.Lock()
   58          self._deadman_refreshed: Optional[float] = None
   59          # Stage 30 audit: the last forwarded value per command, and identical repeats since (keep-alives).
   60          self._last_forwarded: dict[str, tuple[object, int]] = {}
   61  
   62      def _log(self, severity: Severity, message: str, code: str, request_id: Optional[str] = None, **details: object) -> None:
   63          self._logs.add(severity, "teleop", message, robot_id=self.robot_id, category="teleop", code=code, request_id=request_id,
   64                         execution_mode=execution_mode_for(self._feed.source).value, details=details or None)
   65  
   66      def _audit_forward(self, command: str, value: object, message: str, request_id: Optional[str]) -> None:
   67          """Log every forwarded command; an identical keep-alive repeat is counted into the next change."""
   68          with self._lock:
   69              last = self._last_forwarded.get(command)
   70              if last is not None and last[0] == value:
   71                  self._last_forwarded[command] = (value, last[1] + 1)
   72                  return
   73              repeats = last[1] if last is not None else 0
   74              self._last_forwarded[command] = (value, 0)
   75          self._log(Severity.INFO, message, "command_forwarded", request_id, command=command,
   76                    **({"previous_repeats": repeats} if repeats else {}))
   77  
   78      def _result(self, command: str, message: str, request_id: Optional[str]) -> CommandResult:
   79          return CommandResult(
   80              robot_id=self.robot_id,
   81              command=command,
   82              accepted=True,
   83              execution_mode=execution_mode_for(self._feed.source),
   84              request_id=request_id,
   85              message=message,
   86              forwarded=True,
   87              source=self._feed.source,
   88          )
   89  
   90      def _guard(self, command: str, request_id: Optional[str] = None) -> None:
   91          """Reject before any side effect unless this path's robot is active (G23)."""
   92          try:
   93              # STOP only restricts motion; everything else enables or commands it (Stage 21 policy).
   94              kind = CommandKind.STOP if command == "stop" else CommandKind.MOVEMENT
   95              ensure_command_target(self._registry, self.robot_id, command, kind)
   96          except Exception as exc:
   97              self._log(Severity.WARN, f"Command not forwarded: {exc}", "command_refused", request_id, command=command)
   98              raise
   99  
  100      def _forward(self, action, *args) -> None:  # type: ignore[no-untyped-def]
  101          try:
  102              action(*args)
  103          except RuntimeError as exc:
  104              self._log(Severity.ERROR, f"Command not forwarded: {exc}", "command_failed")
  105              raise FeedUnavailable(str(exc), self.robot_id) from exc
  106  
  107      def cmd_vel(self, request: CmdVelRequest) -> CommandResult:
  108          self._guard("cmd_vel", request.request_id)
  109          limits = self._settings.limits
  110          for axis, value, limit in (
  111              ("vx", request.vx, limits.vx_max),
  112              ("vy", request.vy, limits.vy_max),
  113              ("vyaw", request.vyaw, limits.vyaw_max),
  114          ):
  115              if abs(value) > limit:
  116                  message = f"{axis}={value} exceeds limit ±{limit}"
  117                  self._log(Severity.WARN, f"cmd_vel rejected: {message}", "command_rejected", request.request_id, command="cmd_vel")
  118                  raise CommandRejected(message, self.robot_id)
  119          self._forward(self._feed.publish_cmd_vel, request.vx, request.vy, request.vyaw)
  120          velocity = (request.vx, request.vy, request.vyaw)
  121          self._audit_forward("cmd_vel", velocity, f"cmd_vel forwarded: vx={request.vx} vy={request.vy} vyaw={request.vyaw}", request.request_id)
  122          return self._result("cmd_vel", "cmd_vel forwarded to teleop core", request.request_id)
  123  
  124      def deadman(self, held: bool, request_id: Optional[str] = None) -> CommandResult:
  125          self._guard("deadman", request_id)
  126          with self._lock:
  127              self._deadman_refreshed = time.monotonic() if held else None
  128          self._forward(self._feed.publish_deadman, held)
  129          self._audit_forward("deadman", held, f"deadman {'held' if held else 'released'} forwarded", request_id)
  130          return self._result("deadman", f"deadman={'held' if held else 'released'} forwarded", request_id)
  131  
  132      def execute_request(self, requested: bool, request_id: Optional[str] = None) -> CommandResult:
  133          self._guard("execute_request", request_id)
  134          self._forward(self._feed.publish_execute_request, requested)
  135          self._log(Severity.INFO, f"Execution {'requested' if requested else 'request withdrawn'} by operator "
  136                    "(core decides; execution remains dry-run)", "command_forwarded", request_id, command="execute_request")
  137          return self._result("execute_request", f"execute_request={requested} forwarded", request_id)
  138  
  139      def stop(self, request_id: Optional[str] = None) -> CommandResult:
  140          """High-level stop: zero velocity, release deadman and execute request.
  141  
  142          Uses the same teleop topics as every other request; it never issues
  143          actuator-level commands. Like every operator command it only goes to
  144          this path's robot; the deadman lease below still releases on its own.
  145          """
  146          self._guard("stop", request_id)
  147          with self._lock:
  148              self._deadman_refreshed = None
  149          self._forward(self._feed.publish_cmd_vel, 0.0, 0.0, 0.0)
  150          self._forward(self._feed.publish_deadman, False)
  151          self._forward(self._feed.publish_execute_request, False)
  152          with self._lock:  # after a STOP the next command is logged even if it repeats an earlier one
  153              self._last_forwarded.clear()
  154          self._log(Severity.WARN, "STOP requested from dashboard", "command_forwarded", request_id, command="stop")
  155          return self._result("stop", "stop forwarded: zero cmd_vel, deadman released", request_id)
  156  
  157      def enforce_deadman_lease(self) -> None:
  158          with self._lock:
  159              refreshed = self._deadman_refreshed
  160              expired = (
  161                  refreshed is not None
  162                  and (time.monotonic() - refreshed) * 1000 > self._settings.deadman_lease_ms
  163              )
  164              if expired:
  165                  self._deadman_refreshed = None
  166          if expired:
  167              try:
  168                  self._feed.publish_deadman(False)
  169              except RuntimeError:
  170                  pass
  171              with self._lock:
  172                  self._last_forwarded["deadman"] = (False, 0)
  173              self._log(Severity.WARN, "Deadman lease expired; released deadman", "deadman_lease_expired")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Forwards operator teleop requests to the active feed. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Responsibilities are deliberately narrow: | Statement / continuation | Contributes Responsibilities are deliberately narrow: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * reject malformed / out-of-limit requests early with a clear message | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | (the ROS teleop core re-validates independently and remains authoritative); | Statement / continuation | Contributes (the ROS teleop core re-validates independently and remains authoritative); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | * forward requests to the existing ROS teleop topics; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * release a held deadman if the UI stops refreshing it (lease), so a closed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | browser tab cannot leave the deadman latched. | Statement / continuation | Contributes browser tab cannot leave the deadman latched. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | This is not a safety controller and does not decide whether motion is | Statement / continuation | Contributes This is not a safety controller and does not decide whether motion is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | authorized; the teleop core's decision is reported back via status. | Statement / continuation | Contributes authorized; the teleop core's decision is reported back via status. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.api import CmdVelRequest, CommandResult | Python import | from app.models.api import CmdVelRequest, CommandResult | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.models.common import ErrorCode, execution_mode_for | Python import | from app.models.common import ErrorCode, execution_mode_for | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.identity import source_robot_id | Python import | from app.robots.identity import source_robot_id | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.services.command_guard import ActiveRobotSource, ensure_command_target | Python import | from app.services.command_guard import ActiveRobotSource, ensure_command_target | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.services.command_policy import CommandKind | Python import | from app.services.command_policy import CommandKind | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.robots.booster_t2.feed import TelemetryFeed | Python import | from app.robots.booster_t2.feed import TelemetryFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | class CommandRejected(ApiProblem, ValueError): | Class definition | Binds CommandRejected with bases ApiProblem, ValueError. | Class body is evaluated when the definition is reached. | CommandRejected |
| 34 | """HTTP 422 ``COMMAND_REJECTED``: the request breaks a backend limit.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def __init__(self, message: str, robot_id: str) -&gt; None: | Function definition | Binds __init__ with arguments self, message: str, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 37 | super().__init__(ErrorCode.COMMAND_REJECTED, message, robot_id=robot_id) | Function or method call | Applies super().__init__ to ErrorCode.COMMAND_REJECTED, message. | Runs when CommandRejected.__init__ reaches the expression. | super().__init__ |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class FeedUnavailable(ApiProblem, RuntimeError): | Class definition | Binds FeedUnavailable with bases ApiProblem, RuntimeError. | Class body is evaluated when the definition is reached. | FeedUnavailable |
| 41 | """HTTP 503 ``RUNTIME_UNAVAILABLE`` (retryable): the feed could not publish.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def __init__(self, message: str, robot_id: str) -&gt; None: | Function definition | Binds __init__ with arguments self, message: str, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 44 | super().__init__(ErrorCode.RUNTIME_UNAVAILABLE, message, robot_id=robot_id) | Function or method call | Applies super().__init__ to ErrorCode.RUNTIME_UNAVAILABLE, message. | Runs when FeedUnavailable.__init__ reaches the expression. | super().__init__ |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | class TeleopService: | Class definition | Binds TeleopService with bases object. | Class body is evaluated when the definition is reached. | TeleopService |
| 48 | def __init__( | Function definition | Binds __init__ with arguments self, settings: Settings, feed: TelemetryFeed, logs: LogService, registry: ActiveRobotSource . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 49 | self, settings: Settings, feed: TelemetryFeed, logs: LogService, registry: ActiveRobotSource | Statement / continuation | Contributes self, settings: Settings, feed: TelemetryFeed, logs: LogService, registry: ActiveRobotSource to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 50 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 51 | self._settings = settings | Assignment / annotation | Updates self._settings from settings. | Evaluated in TeleopService.__init__; state changes may affect later calls. | self._settings |
| 52 | self._feed = feed | Assignment / annotation | Updates self._feed from feed. | Evaluated in TeleopService.__init__; state changes may affect later calls. | self._feed |
| 53 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in TeleopService.__init__; state changes may affect later calls. | self._logs |
| 54 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in TeleopService.__init__; state changes may affect later calls. | self._registry |
| 55 | # The teleop topics belong to the feed's robot: that is the command target. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | self.robot_id = source_robot_id(feed, "teleop command path") | Assignment / annotation | Updates self.robot_id from source_robot_id(feed, 'teleop command path'). | Evaluated in TeleopService.__init__; state changes may affect later calls. | self.robot_id |
| 57 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in TeleopService.__init__; state changes may affect later calls. | self._lock |
| 58 | self._deadman_refreshed: Optional[float] = None | Assignment / annotation | Updates self._deadman_refreshed from None. | Evaluated in TeleopService.__init__; state changes may affect later calls. | self._deadman_refreshed |
| 59 | # Stage 30 audit: the last forwarded value per command, and identical repeats since (keep-alives). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | self._last_forwarded: dict[str, tuple[object, int]] = {} | Assignment / annotation | Updates self._last_forwarded from {}. | Evaluated in TeleopService.__init__; state changes may affect later calls. | self._last_forwarded |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def _log(self, severity: Severity, message: str, code: str, request_id: Optional[str] = None, **details: object) -&gt; None: | Function definition | Binds _log with arguments self, severity: Severity, message: str, code: str, request_id: Optional[str]=None, **details: object . | Defines the callable during module or class initialization; body runs on invocation. | _log |
| 63 | self._logs.add(severity, "teleop", message, robot_id=self.robot_id, category="teleop", code=code, request_id=request_id, | Function or method call | Applies self._logs.add to severity, 'teleop', message. | Runs when TeleopService._log reaches the expression. | self._logs.add |
| 64 | execution_mode=execution_mode_for(self._feed.source).value, details=details or None) | Function or method call | Applies execution_mode_for to self._feed.source. | Runs when TeleopService._log reaches the expression. | execution_mode_for |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def _audit_forward(self, command: str, value: object, message: str, request_id: Optional[str]) -&gt; None: | Function definition | Binds _audit_forward with arguments self, command: str, value: object, message: str, request_id: Optional[str] . | Defines the callable during module or class initialization; body runs on invocation. | _audit_forward |
| 67 | """Log every forwarded command; an identical keep-alive repeat is counted into the next change.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 68 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 69 | last = self._last_forwarded.get(command) | Assignment / annotation | Updates last from self._last_forwarded.get(command). | Evaluated in TeleopService._audit_forward; state changes may affect later calls. | last |
| 70 | if last is not None and last[0] == value: | Conditional | Checks last is not None and last[0] == value. | Only the matching branch executes in TeleopService._audit_forward. | Branch body |
| 71 | self._last_forwarded[command] = (value, last[1] + 1) | Assignment / annotation | Updates self._last_forwarded[command] from (value, last[1] + 1). | Evaluated in TeleopService._audit_forward; state changes may affect later calls. | self._last_forwarded[command] |
| 72 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 73 | repeats = last[1] if last is not None else 0 | Assignment / annotation | Updates repeats from last[1] if last is not None else 0. | Evaluated in TeleopService._audit_forward; state changes may affect later calls. | repeats |
| 74 | self._last_forwarded[command] = (value, 0) | Assignment / annotation | Updates self._last_forwarded[command] from (value, 0). | Evaluated in TeleopService._audit_forward; state changes may affect later calls. | self._last_forwarded[command] |
| 75 | self._log(Severity.INFO, message, "command_forwarded", request_id, command=command, | Function or method call | Applies self._log to Severity.INFO, message, 'command_forwarded', request_id. | Runs when TeleopService._audit_forward reaches the expression. | self._log |
| 76 | **({"previous_repeats": repeats} if repeats else {})) | Statement / continuation | Contributes **({"previous_repeats": repeats} if repeats else {})) to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._audit_forward; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def _result(self, command: str, message: str, request_id: Optional[str]) -&gt; CommandResult: | Function definition | Binds _result with arguments self, command: str, message: str, request_id: Optional[str] . | Defines the callable during module or class initialization; body runs on invocation. | _result |
| 79 | return CommandResult( | Return | Exits with CommandResult(robot_id=self.robot_id, command=command, accepted=True, execution_mode=execution_mode_for(self._feed.source), request_id=request_i…. | Control and any result return to the caller. | Caller |
| 80 | robot_id=self.robot_id, | Statement / continuation | Contributes robot_id=self.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._result; effects depend on adjacent lines. | Enclosing construct |
| 81 | command=command, | Statement / continuation | Contributes command=command, to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._result; effects depend on adjacent lines. | Enclosing construct |
| 82 | accepted=True, | Statement / continuation | Contributes accepted=True, to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._result; effects depend on adjacent lines. | Enclosing construct |
| 83 | execution_mode=execution_mode_for(self._feed.source), | Function or method call | Applies execution_mode_for to self._feed.source. | Runs when TeleopService._result reaches the expression. | execution_mode_for |
| 84 | request_id=request_id, | Statement / continuation | Contributes request_id=request_id, to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._result; effects depend on adjacent lines. | Enclosing construct |
| 85 | message=message, | Statement / continuation | Contributes message=message, to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._result; effects depend on adjacent lines. | Enclosing construct |
| 86 | forwarded=True, | Statement / continuation | Contributes forwarded=True, to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._result; effects depend on adjacent lines. | Enclosing construct |
| 87 | source=self._feed.source, | Statement / continuation | Contributes source=self._feed.source, to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._result; effects depend on adjacent lines. | Enclosing construct |
| 88 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def _guard(self, command: str, request_id: Optional[str] = None) -&gt; None: | Function definition | Binds _guard with arguments self, command: str, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | _guard |
| 91 | """Reject before any side effect unless this path's robot is active (G23).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 92 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._guard; effects depend on adjacent lines. | Enclosing construct |
| 93 | # STOP only restricts motion; everything else enables or commands it (Stage 21 policy). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | kind = CommandKind.STOP if command == "stop" else CommandKind.MOVEMENT | Assignment / annotation | Updates kind from CommandKind.STOP if command == 'stop' else CommandKind.MOVEMENT. | Evaluated in TeleopService._guard; state changes may affect later calls. | kind |
| 95 | ensure_command_target(self._registry, self.robot_id, command, kind) | Function or method call | Applies ensure_command_target to self._registry, self.robot_id, command, kind. | Runs when TeleopService._guard reaches the expression. | ensure_command_target |
| 96 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._guard; effects depend on adjacent lines. | Enclosing construct |
| 97 | self._log(Severity.WARN, f"Command not forwarded: {exc}", "command_refused", request_id, command=command) | Function or method call | Applies self._log to Severity.WARN, f'Command not forwarded: {exc}', 'command_refused', request_id. | Runs when TeleopService._guard reaches the expression. | self._log |
| 98 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | def _forward(self, action, *args) -&gt; None:  # type: ignore[no-untyped-def] | Function definition | Binds _forward with arguments self, action, *args . | Defines the callable during module or class initialization; body runs on invocation. | _forward |
| 101 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._forward; effects depend on adjacent lines. | Enclosing construct |
| 102 | action(*args) | Function or method call | Applies action to *args. | Runs when TeleopService._forward reaches the expression. | action |
| 103 | except RuntimeError as exc: | Statement / continuation | Contributes except RuntimeError as exc: to the surrounding expression, declaration or configuration. | Interpreted in TeleopService._forward; effects depend on adjacent lines. | Enclosing construct |
| 104 | self._log(Severity.ERROR, f"Command not forwarded: {exc}", "command_failed") | Function or method call | Applies self._log to Severity.ERROR, f'Command not forwarded: {exc}', 'command_failed'. | Runs when TeleopService._forward reaches the expression. | self._log |
| 105 | raise FeedUnavailable(str(exc), self.robot_id) from exc | Exception | Raises FeedUnavailable(str(exc), self.robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | def cmd_vel(self, request: CmdVelRequest) -&gt; CommandResult: | Function definition | Binds cmd_vel with arguments self, request: CmdVelRequest . | Defines the callable during module or class initialization; body runs on invocation. | cmd_vel |
| 108 | self._guard("cmd_vel", request.request_id) | Function or method call | Applies self._guard to 'cmd_vel', request.request_id. | Runs when TeleopService.cmd_vel reaches the expression. | self._guard |
| 109 | limits = self._settings.limits | Assignment / annotation | Updates limits from self._settings.limits. | Evaluated in TeleopService.cmd_vel; state changes may affect later calls. | limits |
| 110 | for axis, value, limit in ( | Iteration | Binds (axis, value, limit) for members of (('vx', request.vx, limits.vx_max), ('vy', request.vy, limits.vy_max), ('vyaw', request.vyaw, limits.vyaw_max)). | Repeats the enclosed operations in TeleopService.cmd_vel. | Loop body |
| 111 | ("vx", request.vx, limits.vx_max), | Statement / continuation | Contributes ("vx", request.vx, limits.vx_max), to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.cmd_vel; effects depend on adjacent lines. | Enclosing construct |
| 112 | ("vy", request.vy, limits.vy_max), | Statement / continuation | Contributes ("vy", request.vy, limits.vy_max), to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.cmd_vel; effects depend on adjacent lines. | Enclosing construct |
| 113 | ("vyaw", request.vyaw, limits.vyaw_max), | Statement / continuation | Contributes ("vyaw", request.vyaw, limits.vyaw_max), to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.cmd_vel; effects depend on adjacent lines. | Enclosing construct |
| 114 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.cmd_vel; effects depend on adjacent lines. | Enclosing construct |
| 115 | if abs(value) &gt; limit: | Conditional | Checks abs(value) &gt; limit. | Only the matching branch executes in TeleopService.cmd_vel. | Branch body |
| 116 | message = f"{axis}={value} exceeds limit ±{limit}" | Assignment / annotation | Updates message from f'{axis}={value} exceeds limit ±{limit}'. | Evaluated in TeleopService.cmd_vel; state changes may affect later calls. | message |
| 117 | self._log(Severity.WARN, f"cmd_vel rejected: {message}", "command_rejected", request.request_id, command="cmd_vel") | Function or method call | Applies self._log to Severity.WARN, f'cmd_vel rejected: {message}', 'command_rejected', request.request_id. | Runs when TeleopService.cmd_vel reaches the expression. | self._log |
| 118 | raise CommandRejected(message, self.robot_id) | Exception | Raises CommandRejected(message, self.robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 119 | self._forward(self._feed.publish_cmd_vel, request.vx, request.vy, request.vyaw) | Function or method call | Applies self._forward to self._feed.publish_cmd_vel, request.vx, request.vy, request.vyaw. | Runs when TeleopService.cmd_vel reaches the expression. | self._forward |
| 120 | velocity = (request.vx, request.vy, request.vyaw) | Assignment / annotation | Updates velocity from (request.vx, request.vy, request.vyaw). | Evaluated in TeleopService.cmd_vel; state changes may affect later calls. | velocity |
| 121 | self._audit_forward("cmd_vel", velocity, f"cmd_vel forwarded: vx={request.vx} vy={request.vy} vyaw={request.vyaw}", request.request_id) | Function or method call | Applies self._audit_forward to 'cmd_vel', velocity, f'cmd_vel forwarded: vx={request.vx} vy={request.vy} vyaw={request.vyaw}', request.request_id. | Runs when TeleopService.cmd_vel reaches the expression. | self._audit_forward |
| 122 | return self._result("cmd_vel", "cmd_vel forwarded to teleop core", request.request_id) | Return | Exits with self._result('cmd_vel', 'cmd_vel forwarded to teleop core', request.request_id). | Control and any result return to the caller. | Caller |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def deadman(self, held: bool, request_id: Optional[str] = None) -&gt; CommandResult: | Function definition | Binds deadman with arguments self, held: bool, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | deadman |
| 125 | self._guard("deadman", request_id) | Function or method call | Applies self._guard to 'deadman', request_id. | Runs when TeleopService.deadman reaches the expression. | self._guard |
| 126 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 127 | self._deadman_refreshed = time.monotonic() if held else None | Assignment / annotation | Updates self._deadman_refreshed from time.monotonic() if held else None. | Evaluated in TeleopService.deadman; state changes may affect later calls. | self._deadman_refreshed |
| 128 | self._forward(self._feed.publish_deadman, held) | Function or method call | Applies self._forward to self._feed.publish_deadman, held. | Runs when TeleopService.deadman reaches the expression. | self._forward |
| 129 | self._audit_forward("deadman", held, f"deadman {'held' if held else 'released'} forwarded", request_id) | Function or method call | Applies self._audit_forward to 'deadman', held, f'deadman {('held' if held else 'released')} forwarded', request_id. | Runs when TeleopService.deadman reaches the expression. | self._audit_forward |
| 130 | return self._result("deadman", f"deadman={'held' if held else 'released'} forwarded", request_id) | Return | Exits with self._result('deadman', f'deadman={('held' if held else 'released')} forwarded', request_id). | Control and any result return to the caller. | Caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | def execute_request(self, requested: bool, request_id: Optional[str] = None) -&gt; CommandResult: | Function definition | Binds execute_request with arguments self, requested: bool, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | execute_request |
| 133 | self._guard("execute_request", request_id) | Function or method call | Applies self._guard to 'execute_request', request_id. | Runs when TeleopService.execute_request reaches the expression. | self._guard |
| 134 | self._forward(self._feed.publish_execute_request, requested) | Function or method call | Applies self._forward to self._feed.publish_execute_request, requested. | Runs when TeleopService.execute_request reaches the expression. | self._forward |
| 135 | self._log(Severity.INFO, f"Execution {'requested' if requested else 'request withdrawn'} by operator " | Function or method call | Applies self._log to Severity.INFO, f'Execution {('requested' if requested else 'request withdrawn')} by operator (core decides; execution remains dry-run)', 'comman…. | Runs when TeleopService.execute_request reaches the expression. | self._log |
| 136 | "(core decides; execution remains dry-run)", "command_forwarded", request_id, command="execute_request") | Statement / continuation | Contributes "(core decides; execution remains dry-run)", "command_forwarded", request_id, command="execute_request") to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.execute_request; effects depend on adjacent lines. | Enclosing construct |
| 137 | return self._result("execute_request", f"execute_request={requested} forwarded", request_id) | Return | Exits with self._result('execute_request', f'execute_request={requested} forwarded', request_id). | Control and any result return to the caller. | Caller |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | def stop(self, request_id: Optional[str] = None) -&gt; CommandResult: | Function definition | Binds stop with arguments self, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 140 | """High-level stop: zero velocity, release deadman and execute request. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | Uses the same teleop topics as every other request; it never issues | Statement / continuation | Contributes Uses the same teleop topics as every other request; it never issues to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.stop; effects depend on adjacent lines. | Enclosing construct |
| 143 | actuator-level commands. Like every operator command it only goes to | Statement / continuation | Contributes actuator-level commands. Like every operator command it only goes to to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.stop; effects depend on adjacent lines. | Enclosing construct |
| 144 | this path's robot; the deadman lease below still releases on its own. | Statement / continuation | Contributes this path's robot; the deadman lease below still releases on its own. to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.stop; effects depend on adjacent lines. | Enclosing construct |
| 145 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.stop; effects depend on adjacent lines. | Enclosing construct |
| 146 | self._guard("stop", request_id) | Function or method call | Applies self._guard to 'stop', request_id. | Runs when TeleopService.stop reaches the expression. | self._guard |
| 147 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 148 | self._deadman_refreshed = None | Assignment / annotation | Updates self._deadman_refreshed from None. | Evaluated in TeleopService.stop; state changes may affect later calls. | self._deadman_refreshed |
| 149 | self._forward(self._feed.publish_cmd_vel, 0.0, 0.0, 0.0) | Function or method call | Applies self._forward to self._feed.publish_cmd_vel, 0.0, 0.0, 0.0. | Runs when TeleopService.stop reaches the expression. | self._forward |
| 150 | self._forward(self._feed.publish_deadman, False) | Function or method call | Applies self._forward to self._feed.publish_deadman, False. | Runs when TeleopService.stop reaches the expression. | self._forward |
| 151 | self._forward(self._feed.publish_execute_request, False) | Function or method call | Applies self._forward to self._feed.publish_execute_request, False. | Runs when TeleopService.stop reaches the expression. | self._forward |
| 152 | with self._lock:  # after a STOP the next command is logged even if it repeats an earlier one | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 153 | self._last_forwarded.clear() | Function or method call | Applies self._last_forwarded.clear to the configured arguments. | Runs when TeleopService.stop reaches the expression. | self._last_forwarded.clear |
| 154 | self._log(Severity.WARN, "STOP requested from dashboard", "command_forwarded", request_id, command="stop") | Function or method call | Applies self._log to Severity.WARN, 'STOP requested from dashboard', 'command_forwarded', request_id. | Runs when TeleopService.stop reaches the expression. | self._log |
| 155 | return self._result("stop", "stop forwarded: zero cmd_vel, deadman released", request_id) | Return | Exits with self._result('stop', 'stop forwarded: zero cmd_vel, deadman released', request_id). | Control and any result return to the caller. | Caller |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | def enforce_deadman_lease(self) -&gt; None: | Function definition | Binds enforce_deadman_lease with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | enforce_deadman_lease |
| 158 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 159 | refreshed = self._deadman_refreshed | Assignment / annotation | Updates refreshed from self._deadman_refreshed. | Evaluated in TeleopService.enforce_deadman_lease; state changes may affect later calls. | refreshed |
| 160 | expired = ( | Assignment / annotation | Updates expired from refreshed is not None and (time.monotonic() - refreshed) * 1000 &gt; self._settings.deadman_lease_ms. | Evaluated in TeleopService.enforce_deadman_lease; state changes may affect later calls. | expired |
| 161 | refreshed is not None | Statement / continuation | Contributes refreshed is not None to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.enforce_deadman_lease; effects depend on adjacent lines. | Enclosing construct |
| 162 | and (time.monotonic() - refreshed) * 1000 &gt; self._settings.deadman_lease_ms | Function or method call | Applies time.monotonic to the configured arguments. | Runs when TeleopService.enforce_deadman_lease reaches the expression. | time.monotonic |
| 163 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | if expired: | Conditional | Checks expired. | Only the matching branch executes in TeleopService.enforce_deadman_lease. | Branch body |
| 165 | self._deadman_refreshed = None | Assignment / annotation | Updates self._deadman_refreshed from None. | Evaluated in TeleopService.enforce_deadman_lease; state changes may affect later calls. | self._deadman_refreshed |
| 166 | if expired: | Conditional | Checks expired. | Only the matching branch executes in TeleopService.enforce_deadman_lease. | Branch body |
| 167 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.enforce_deadman_lease; effects depend on adjacent lines. | Enclosing construct |
| 168 | self._feed.publish_deadman(False) | Function or method call | Applies self._feed.publish_deadman to False. | Runs when TeleopService.enforce_deadman_lease reaches the expression. | self._feed.publish_deadman |
| 169 | except RuntimeError: | Statement / continuation | Contributes except RuntimeError: to the surrounding expression, declaration or configuration. | Interpreted in TeleopService.enforce_deadman_lease; effects depend on adjacent lines. | Enclosing construct |
| 170 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 172 | self._last_forwarded["deadman"] = (False, 0) | Assignment / annotation | Updates self._last_forwarded['deadman'] from (False, 0). | Evaluated in TeleopService.enforce_deadman_lease; state changes may affect later calls. | self._last_forwarded['deadman'] |
| 173 | self._log(Severity.WARN, "Deadman lease expired; released deadman", "deadman_lease_expired") | Function or method call | Applies self._log to Severity.WARN, 'Deadman lease expired; released deadman', 'deadman_lease_expired'. | Runs when TeleopService.enforce_deadman_lease reaches the expression. | self._log |

<a id="f-d55417454dfab9"></a>

#### 10.318 Booster_T2/dashboard/backend/app/robots/booster_t2/translator.py

- Package and format — · python · dashboard Python service. 239 lines.
- Role Translate raw bridge JSON into stable API models..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](#f-b98826b593a825).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](#f-6af06d793df7de), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_translator.py](part_049.md#f-668bb12cd965f8).
- Definitions TranslationError L30, freshness L34, _parse_object L49, _bool L59, _number L64, _str L71, translate_bridge_status L79, _teleop_state L116, translate_teleop_status L129, translate_capabilities L187.

**Original source with line numbers**

```python
    1  """Translate raw bridge JSON into stable API models.
    2  
    3  All functions are pure (time is passed in) so they are easy to unit test.
    4  Rules:
    5  
    6  * A field the bridge did not send stays ``None``; it is never guessed.
    7  * A malformed message produces an ``ERROR`` state with a reason instead of
    8    raising, so one bad topic cannot take down the status endpoint.
    9  * Freshness is always computed, and stale data is flagged as such.
   10  """
   11  
   12  from __future__ import annotations
   13  
   14  import json
   15  from typing import Any, Optional
   16  
   17  from app.models.status import (
   18      ApplicationState,
   19      BridgeStatus,
   20      CapabilityState,
   21      CapabilityStatus,
   22      Freshness,
   23      TeleopState,
   24      TeleopStatus,
   25      Velocity,
   26  )
   27  from app.robots.booster_t2.ros.topic_cache import CachedMessage
   28  
   29  
   30  class TranslationError(ValueError):
   31      pass
   32  
   33  
   34  def freshness(
   35      cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float
   36  ) -> Freshness:
   37      if cached is None:
   38          return Freshness(received=False, stale=True, stale_after_ms=stale_after_ms)
   39      age_ms = max(0, int((now_mono - cached.received_mono) * 1000))
   40      return Freshness(
   41          received=True,
   42          last_update=cached.received_wall_ms,
   43          age_ms=age_ms,
   44          stale=age_ms > stale_after_ms,
   45          stale_after_ms=stale_after_ms,
   46      )
   47  
   48  
   49  def _parse_object(raw: str) -> dict[str, Any]:
   50      try:
   51          data = json.loads(raw)
   52      except json.JSONDecodeError as exc:
   53          raise TranslationError(f"invalid JSON: {exc.msg}") from exc
   54      if not isinstance(data, dict):
   55          raise TranslationError("expected a JSON object")
   56      return data
   57  
   58  
   59  def _bool(data: dict[str, Any], key: str) -> Optional[bool]:
   60      value = data.get(key)
   61      return value if isinstance(value, bool) else None
   62  
   63  
   64  def _number(data: dict[str, Any], key: str) -> Optional[float]:
   65      value = data.get(key)
   66      if isinstance(value, bool) or not isinstance(value, (int, float)):
   67          return None
   68      return float(value)
   69  
   70  
   71  def _str(data: dict[str, Any], key: str) -> Optional[str]:
   72      value = data.get(key)
   73      return value if isinstance(value, str) else None
   74  
   75  
   76  # -- /booster_t2/bridge/status ----------------------------------------------
   77  
   78  
   79  def translate_bridge_status(
   80      cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float
   81  ) -> BridgeStatus:
   82      fresh = freshness(cached, stale_after_ms, now_mono)
   83      if cached is None:
   84          return BridgeStatus(freshness=fresh)
   85      try:
   86          data = _parse_object(cached.raw)
   87      except TranslationError as exc:
   88          return BridgeStatus(freshness=fresh, error=str(exc))
   89  
   90      state_name = _str(data, "application_state") or "UNKNOWN"
   91      try:
   92          app_state = ApplicationState(state_name)
   93      except ValueError:
   94          app_state = ApplicationState.UNKNOWN
   95  
   96      count = _number(data, "operation_count")
   97      missing = [
   98          key
   99          for key in ("initialized", "execution_enabled", "application_state")
  100          if key not in data
  101      ]
  102      return BridgeStatus(
  103          initialized=_bool(data, "initialized"),
  104          execution_enabled=_bool(data, "execution_enabled"),
  105          application_state=app_state,
  106          backend_name=_str(data, "backend_name"),
  107          operation_count=int(count) if count is not None else None,
  108          error=f"missing fields: {', '.join(missing)}" if missing else None,
  109          freshness=fresh,
  110      )
  111  
  112  
  113  # -- /booster_t2/teleop/status ----------------------------------------------
  114  
  115  
  116  def _teleop_state(data: dict[str, Any], stale: bool) -> TeleopState:
  117      if stale:
  118          return TeleopState.STALE
  119      reason = _str(data, "reason") or ""
  120      if _bool(data, "valid"):
  121          return TeleopState.DRY_RUN if _bool(data, "dry_run_only") is not False else TeleopState.ACTIVE
  122      if reason == "NO_COMMAND":
  123          return TeleopState.IDLE
  124      if _bool(data, "stop_required") is not False:
  125          return TeleopState.STOP_REQUIRED
  126      return TeleopState.ERROR
  127  
  128  
  129  def translate_teleop_status(
  130      cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float
  131  ) -> TeleopStatus:
  132      fresh = freshness(cached, stale_after_ms, now_mono)
  133      if cached is None:
  134          return TeleopStatus(state=TeleopState.UNAVAILABLE, freshness=fresh)
  135      try:
  136          data = _parse_object(cached.raw)
  137      except TranslationError as exc:
  138          return TeleopStatus(state=TeleopState.ERROR, error=str(exc), freshness=fresh)
  139  
  140      command: Optional[Velocity] = None
  141      raw_cmd = data.get("command")
  142      if isinstance(raw_cmd, dict):
  143          values = [_number(raw_cmd, k) for k in ("vx", "vy", "vyaw")]
  144          if all(v is not None for v in values):
  145              command = Velocity(vx=values[0], vy=values[1], vyaw=values[2])
  146  
  147      error = None
  148      if "reason" not in data or "stop_required" not in data:
  149          error = "missing fields: reason/stop_required"
  150  
  151      return TeleopStatus(
  152          state=TeleopState.ERROR if error else _teleop_state(data, fresh.stale),
  153          valid=_bool(data, "valid"),
  154          deadman=_bool(data, "deadman"),
  155          execute_requested=_bool(data, "execute_requested"),
  156          watchdog_ok=_bool(data, "watchdog_ok"),
  157          limits_ok=_bool(data, "limits_ok"),
  158          finite=_bool(data, "finite"),
  159          stop_required=_bool(data, "stop_required"),
  160          dry_run_only=_bool(data, "dry_run_only"),
  161          command=command,
  162          reason=_str(data, "reason"),
  163          error=error,
  164          freshness=fresh,
  165      )
  166  
  167  
  168  # -- /booster_t2/bridge/capabilities -------------------------------------------
  169  
  170  # (key, label, bridge field or None when the bridge does not expose it yet,
  171  #  detail used when not exposed)
  172  CAPABILITY_CATALOG: tuple[tuple[str, str, Optional[str], str], ...] = (
  173      ("locomotion", "Locomotion", "locomotion", ""),
  174      ("posture", "Posture", "posture", ""),
  175      ("builtin_action", "Built-in actions", "builtin_action", ""),
  176      ("head", "Head", "head", ""),
  177      ("arms", "Arms", None, "Arm state exists in core; not exposed over ROS 2"),
  178      ("gripper", "Gripper", "gripper", ""),
  179      ("dexterous_hand", "Dexterous hand", "dexterous_hand", ""),
  180      ("perception", "Perception", None, "Module not integrated yet"),
  181      ("navigation", "Navigation", None, "Module not integrated yet"),
  182      ("voice", "Voice", None, "Module not integrated yet"),
  183      ("ai", "AI", None, "Module not integrated yet"),
  184  )
  185  
  186  
  187  def translate_capabilities(
  188      cached: Optional[CachedMessage],
  189      teleop: TeleopStatus,
  190      stale_after_ms: int,
  191      now_mono: float,
  192  ) -> list[CapabilityStatus]:
  193      fresh = freshness(cached, stale_after_ms, now_mono)
  194      data: Optional[dict[str, Any]] = None
  195      parse_error: Optional[str] = None
  196      if cached is not None:
  197          try:
  198              data = _parse_object(cached.raw)
  199          except TranslationError as exc:
  200              parse_error = str(exc)
  201  
  202      teleop_live = teleop.freshness.received and not teleop.freshness.stale
  203      result: list[CapabilityStatus] = []
  204      for key, label, field, not_exposed in CAPABILITY_CATALOG:
  205          if field is None:
  206              result.append(
  207                  CapabilityStatus(
  208                      key=key, label=label,
  209                      state=CapabilityState.NOT_CONFIGURED, detail=not_exposed,
  210                  )
  211              )
  212              continue
  213  
  214          # Locomotion is reachable through the Section 35 teleop node even
  215          # though the read-only bridge reports no locomotion authority.
  216          if key == "locomotion" and teleop_live:
  217              if teleop.dry_run_only is False:
  218                  state, detail = CapabilityState.ACTIVE, "Teleop node reports live execution"
  219              else:
  220                  state, detail = CapabilityState.DRY_RUN, "Teleop node, dry-run only"
  221              result.append(CapabilityStatus(key=key, label=label, state=state, detail=detail))
  222              continue
  223  
  224          if parse_error:
  225              state, detail = CapabilityState.ERROR, parse_error
  226          elif data is None:
  227              state, detail = CapabilityState.UNAVAILABLE, "No capability data received"
  228          elif fresh.stale:
  229              state, detail = CapabilityState.STALE, "Capability data is stale"
  230          else:
  231              flag = _bool(data, field)
  232              if flag is None:
  233                  state, detail = CapabilityState.UNAVAILABLE, "Not reported by bridge"
  234              elif flag:
  235                  state, detail = CapabilityState.AVAILABLE, "Exposed by ROS bridge"
  236              else:
  237                  state, detail = CapabilityState.UNAVAILABLE, "Not exposed by ROS bridge"
  238          result.append(CapabilityStatus(key=key, label=label, state=state, detail=detail))
  239      return result
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Translate raw bridge JSON into stable API models. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | All functions are pure (time is passed in) so they are easy to unit test. | Statement / continuation | Contributes All functions are pure (time is passed in) so they are easy to unit test. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Rules: | Statement / continuation | Contributes Rules: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | * A field the bridge did not send stays ``None``; it is never guessed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * A malformed message produces an ``ERROR`` state with a reason instead of | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | raising, so one bad topic cannot take down the status endpoint. | Statement / continuation | Contributes raising, so one bad topic cannot take down the status endpoint. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | * Freshness is always computed, and stale data is flagged as such. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from app.models.status import ( | Python import | from app.models.status import ApplicationState, BridgeStatus, CapabilityState, CapabilityStatus, Freshness, TeleopState, TeleopStatus, Velocity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | ApplicationState, | Statement / continuation | Contributes ApplicationState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | BridgeStatus, | Statement / continuation | Contributes BridgeStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | CapabilityState, | Statement / continuation | Contributes CapabilityState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | CapabilityStatus, | Statement / continuation | Contributes CapabilityStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | Freshness, | Statement / continuation | Contributes Freshness, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | TeleopState, | Statement / continuation | Contributes TeleopState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | TeleopStatus, | Statement / continuation | Contributes TeleopStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | Velocity, | Statement / continuation | Contributes Velocity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | from app.robots.booster_t2.ros.topic_cache import CachedMessage | Python import | from app.robots.booster_t2.ros.topic_cache import CachedMessage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | class TranslationError(ValueError): | Class definition | Binds TranslationError with bases ValueError. | Class body is evaluated when the definition is reached. | TranslationError |
| 31 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def freshness( | Function definition | Binds freshness with arguments cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float . | Defines the callable during module or class initialization; body runs on invocation. | freshness |
| 35 | cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float | Statement / continuation | Contributes cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float to the surrounding expression, declaration or configuration. | Interpreted in freshness; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) -&gt; Freshness: | Statement / continuation | Contributes ) -&gt; Freshness: to the surrounding expression, declaration or configuration. | Interpreted in freshness; effects depend on adjacent lines. | Enclosing construct |
| 37 | if cached is None: | Conditional | Checks cached is None. | Only the matching branch executes in freshness. | Branch body |
| 38 | return Freshness(received=False, stale=True, stale_after_ms=stale_after_ms) | Return | Exits with Freshness(received=False, stale=True, stale_after_ms=stale_after_ms). | Control and any result return to the caller. | Caller |
| 39 | age_ms = max(0, int((now_mono - cached.received_mono) * 1000)) | Assignment / annotation | Updates age_ms from max(0, int((now_mono - cached.received_mono) * 1000)). | Evaluated in freshness; state changes may affect later calls. | age_ms |
| 40 | return Freshness( | Return | Exits with Freshness(received=True, last_update=cached.received_wall_ms, age_ms=age_ms, stale=age_ms &gt; stale_after_ms, stale_after_ms=stale_after_ms). | Control and any result return to the caller. | Caller |
| 41 | received=True, | Statement / continuation | Contributes received=True, to the surrounding expression, declaration or configuration. | Interpreted in freshness; effects depend on adjacent lines. | Enclosing construct |
| 42 | last_update=cached.received_wall_ms, | Statement / continuation | Contributes last_update=cached.received_wall_ms, to the surrounding expression, declaration or configuration. | Interpreted in freshness; effects depend on adjacent lines. | Enclosing construct |
| 43 | age_ms=age_ms, | Statement / continuation | Contributes age_ms=age_ms, to the surrounding expression, declaration or configuration. | Interpreted in freshness; effects depend on adjacent lines. | Enclosing construct |
| 44 | stale=age_ms &gt; stale_after_ms, | Statement / continuation | Contributes stale=age_ms &gt; stale_after_ms, to the surrounding expression, declaration or configuration. | Interpreted in freshness; effects depend on adjacent lines. | Enclosing construct |
| 45 | stale_after_ms=stale_after_ms, | Statement / continuation | Contributes stale_after_ms=stale_after_ms, to the surrounding expression, declaration or configuration. | Interpreted in freshness; effects depend on adjacent lines. | Enclosing construct |
| 46 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def _parse_object(raw: str) -&gt; dict[str, Any]: | Function definition | Binds _parse_object with arguments raw: str . | Defines the callable during module or class initialization; body runs on invocation. | _parse_object |
| 50 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _parse_object; effects depend on adjacent lines. | Enclosing construct |
| 51 | data = json.loads(raw) | Assignment / annotation | Updates data from json.loads(raw). | Evaluated in _parse_object; state changes may affect later calls. | data |
| 52 | except json.JSONDecodeError as exc: | Statement / continuation | Contributes except json.JSONDecodeError as exc: to the surrounding expression, declaration or configuration. | Interpreted in _parse_object; effects depend on adjacent lines. | Enclosing construct |
| 53 | raise TranslationError(f"invalid JSON: {exc.msg}") from exc | Exception | Raises TranslationError(f'invalid JSON: {exc.msg}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 54 | if not isinstance(data, dict): | Conditional | Checks not isinstance(data, dict). | Only the matching branch executes in _parse_object. | Branch body |
| 55 | raise TranslationError("expected a JSON object") | Exception | Raises TranslationError('expected a JSON object'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 56 | return data | Return | Exits with data. | Control and any result return to the caller. | Caller |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def _bool(data: dict[str, Any], key: str) -&gt; Optional[bool]: | Function definition | Binds _bool with arguments data: dict[str, Any], key: str . | Defines the callable during module or class initialization; body runs on invocation. | _bool |
| 60 | value = data.get(key) | Assignment / annotation | Updates value from data.get(key). | Evaluated in _bool; state changes may affect later calls. | value |
| 61 | return value if isinstance(value, bool) else None | Return | Exits with value if isinstance(value, bool) else None. | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def _number(data: dict[str, Any], key: str) -&gt; Optional[float]: | Function definition | Binds _number with arguments data: dict[str, Any], key: str . | Defines the callable during module or class initialization; body runs on invocation. | _number |
| 65 | value = data.get(key) | Assignment / annotation | Updates value from data.get(key). | Evaluated in _number; state changes may affect later calls. | value |
| 66 | if isinstance(value, bool) or not isinstance(value, (int, float)): | Conditional | Checks isinstance(value, bool) or not isinstance(value, (int, float)). | Only the matching branch executes in _number. | Branch body |
| 67 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 68 | return float(value) | Return | Exits with float(value). | Control and any result return to the caller. | Caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def _str(data: dict[str, Any], key: str) -&gt; Optional[str]: | Function definition | Binds _str with arguments data: dict[str, Any], key: str . | Defines the callable during module or class initialization; body runs on invocation. | _str |
| 72 | value = data.get(key) | Assignment / annotation | Updates value from data.get(key). | Evaluated in _str; state changes may affect later calls. | value |
| 73 | return value if isinstance(value, str) else None | Return | Exits with value if isinstance(value, str) else None. | Control and any result return to the caller. | Caller |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | # -- /booster_t2/bridge/status ---------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def translate_bridge_status( | Function definition | Binds translate_bridge_status with arguments cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float . | Defines the callable during module or class initialization; body runs on invocation. | translate_bridge_status |
| 80 | cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float | Statement / continuation | Contributes cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 81 | ) -&gt; BridgeStatus: | Statement / continuation | Contributes ) -&gt; BridgeStatus: to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 82 | fresh = freshness(cached, stale_after_ms, now_mono) | Assignment / annotation | Updates fresh from freshness(cached, stale_after_ms, now_mono). | Evaluated in translate_bridge_status; state changes may affect later calls. | fresh |
| 83 | if cached is None: | Conditional | Checks cached is None. | Only the matching branch executes in translate_bridge_status. | Branch body |
| 84 | return BridgeStatus(freshness=fresh) | Return | Exits with BridgeStatus(freshness=fresh). | Control and any result return to the caller. | Caller |
| 85 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 86 | data = _parse_object(cached.raw) | Assignment / annotation | Updates data from _parse_object(cached.raw). | Evaluated in translate_bridge_status; state changes may affect later calls. | data |
| 87 | except TranslationError as exc: | Statement / continuation | Contributes except TranslationError as exc: to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 88 | return BridgeStatus(freshness=fresh, error=str(exc)) | Return | Exits with BridgeStatus(freshness=fresh, error=str(exc)). | Control and any result return to the caller. | Caller |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | state_name = _str(data, "application_state") or "UNKNOWN" | Assignment / annotation | Updates state_name from _str(data, 'application_state') or 'UNKNOWN'. | Evaluated in translate_bridge_status; state changes may affect later calls. | state_name |
| 91 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 92 | app_state = ApplicationState(state_name) | Assignment / annotation | Updates app_state from ApplicationState(state_name). | Evaluated in translate_bridge_status; state changes may affect later calls. | app_state |
| 93 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 94 | app_state = ApplicationState.UNKNOWN | Assignment / annotation | Updates app_state from ApplicationState.UNKNOWN. | Evaluated in translate_bridge_status; state changes may affect later calls. | app_state |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | count = _number(data, "operation_count") | Assignment / annotation | Updates count from _number(data, 'operation_count'). | Evaluated in translate_bridge_status; state changes may affect later calls. | count |
| 97 | missing = [ | Assignment / annotation | Updates missing from [key for key in ('initialized', 'execution_enabled', 'application_state') if key not in data]. | Evaluated in translate_bridge_status; state changes may affect later calls. | missing |
| 98 | key | Statement / continuation | Contributes key to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 99 | for key in ("initialized", "execution_enabled", "application_state") | Statement / continuation | Contributes for key in ("initialized", "execution_enabled", "application_state") to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 100 | if key not in data | Statement / continuation | Contributes if key not in data to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 101 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | return BridgeStatus( | Return | Exits with BridgeStatus(initialized=_bool(data, 'initialized'), execution_enabled=_bool(data, 'execution_enabled'), application_state=app_state, backend_na…. | Control and any result return to the caller. | Caller |
| 103 | initialized=_bool(data, "initialized"), | Function or method call | Applies _bool to data, 'initialized'. | Runs when translate_bridge_status reaches the expression. | _bool |
| 104 | execution_enabled=_bool(data, "execution_enabled"), | Function or method call | Applies _bool to data, 'execution_enabled'. | Runs when translate_bridge_status reaches the expression. | _bool |
| 105 | application_state=app_state, | Statement / continuation | Contributes application_state=app_state, to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 106 | backend_name=_str(data, "backend_name"), | Function or method call | Applies _str to data, 'backend_name'. | Runs when translate_bridge_status reaches the expression. | _str |
| 107 | operation_count=int(count) if count is not None else None, | Function or method call | Applies int to count. | Runs when translate_bridge_status reaches the expression. | int |
| 108 | error=f"missing fields: {', '.join(missing)}" if missing else None, | Function or method call | Applies ', '.join to missing. | Runs when translate_bridge_status reaches the expression. | ', '.join |
| 109 | freshness=fresh, | Statement / continuation | Contributes freshness=fresh, to the surrounding expression, declaration or configuration. | Interpreted in translate_bridge_status; effects depend on adjacent lines. | Enclosing construct |
| 110 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | # -- /booster_t2/teleop/status ---------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | def _teleop_state(data: dict[str, Any], stale: bool) -&gt; TeleopState: | Function definition | Binds _teleop_state with arguments data: dict[str, Any], stale: bool . | Defines the callable during module or class initialization; body runs on invocation. | _teleop_state |
| 117 | if stale: | Conditional | Checks stale. | Only the matching branch executes in _teleop_state. | Branch body |
| 118 | return TeleopState.STALE | Return | Exits with TeleopState.STALE. | Control and any result return to the caller. | Caller |
| 119 | reason = _str(data, "reason") or "" | Assignment / annotation | Updates reason from _str(data, 'reason') or ''. | Evaluated in _teleop_state; state changes may affect later calls. | reason |
| 120 | if _bool(data, "valid"): | Conditional | Checks _bool(data, 'valid'). | Only the matching branch executes in _teleop_state. | Branch body |
| 121 | return TeleopState.DRY_RUN if _bool(data, "dry_run_only") is not False else TeleopState.ACTIVE | Return | Exits with TeleopState.DRY_RUN if _bool(data, 'dry_run_only') is not False else TeleopState.ACTIVE. | Control and any result return to the caller. | Caller |
| 122 | if reason == "NO_COMMAND": | Conditional | Checks reason == 'NO_COMMAND'. | Only the matching branch executes in _teleop_state. | Branch body |
| 123 | return TeleopState.IDLE | Return | Exits with TeleopState.IDLE. | Control and any result return to the caller. | Caller |
| 124 | if _bool(data, "stop_required") is not False: | Conditional | Checks _bool(data, 'stop_required') is not False. | Only the matching branch executes in _teleop_state. | Branch body |
| 125 | return TeleopState.STOP_REQUIRED | Return | Exits with TeleopState.STOP_REQUIRED. | Control and any result return to the caller. | Caller |
| 126 | return TeleopState.ERROR | Return | Exits with TeleopState.ERROR. | Control and any result return to the caller. | Caller |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def translate_teleop_status( | Function definition | Binds translate_teleop_status with arguments cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float . | Defines the callable during module or class initialization; body runs on invocation. | translate_teleop_status |
| 130 | cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float | Statement / continuation | Contributes cached: Optional[CachedMessage], stale_after_ms: int, now_mono: float to the surrounding expression, declaration or configuration. | Interpreted in translate_teleop_status; effects depend on adjacent lines. | Enclosing construct |
| 131 | ) -&gt; TeleopStatus: | Statement / continuation | Contributes ) -&gt; TeleopStatus: to the surrounding expression, declaration or configuration. | Interpreted in translate_teleop_status; effects depend on adjacent lines. | Enclosing construct |
| 132 | fresh = freshness(cached, stale_after_ms, now_mono) | Assignment / annotation | Updates fresh from freshness(cached, stale_after_ms, now_mono). | Evaluated in translate_teleop_status; state changes may affect later calls. | fresh |
| 133 | if cached is None: | Conditional | Checks cached is None. | Only the matching branch executes in translate_teleop_status. | Branch body |
| 134 | return TeleopStatus(state=TeleopState.UNAVAILABLE, freshness=fresh) | Return | Exits with TeleopStatus(state=TeleopState.UNAVAILABLE, freshness=fresh). | Control and any result return to the caller. | Caller |
| 135 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in translate_teleop_status; effects depend on adjacent lines. | Enclosing construct |
| 136 | data = _parse_object(cached.raw) | Assignment / annotation | Updates data from _parse_object(cached.raw). | Evaluated in translate_teleop_status; state changes may affect later calls. | data |
| 137 | except TranslationError as exc: | Statement / continuation | Contributes except TranslationError as exc: to the surrounding expression, declaration or configuration. | Interpreted in translate_teleop_status; effects depend on adjacent lines. | Enclosing construct |
| 138 | return TeleopStatus(state=TeleopState.ERROR, error=str(exc), freshness=fresh) | Return | Exits with TeleopStatus(state=TeleopState.ERROR, error=str(exc), freshness=fresh). | Control and any result return to the caller. | Caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | command: Optional[Velocity] = None | Assignment / annotation | Updates command from None. | Evaluated in translate_teleop_status; state changes may affect later calls. | command |
| 141 | raw_cmd = data.get("command") | Assignment / annotation | Updates raw_cmd from data.get('command'). | Evaluated in translate_teleop_status; state changes may affect later calls. | raw_cmd |
| 142 | if isinstance(raw_cmd, dict): | Conditional | Checks isinstance(raw_cmd, dict). | Only the matching branch executes in translate_teleop_status. | Branch body |
| 143 | values = [_number(raw_cmd, k) for k in ("vx", "vy", "vyaw")] | Assignment / annotation | Updates values from [_number(raw_cmd, k) for k in ('vx', 'vy', 'vyaw')]. | Evaluated in translate_teleop_status; state changes may affect later calls. | values |
| 144 | if all(v is not None for v in values): | Conditional | Checks all((v is not None for v in values)). | Only the matching branch executes in translate_teleop_status. | Branch body |
| 145 | command = Velocity(vx=values[0], vy=values[1], vyaw=values[2]) | Assignment / annotation | Updates command from Velocity(vx=values[0], vy=values[1], vyaw=values[2]). | Evaluated in translate_teleop_status; state changes may affect later calls. | command |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | error = None | Assignment / annotation | Updates error from None. | Evaluated in translate_teleop_status; state changes may affect later calls. | error |
| 148 | if "reason" not in data or "stop_required" not in data: | Conditional | Checks 'reason' not in data or 'stop_required' not in data. | Only the matching branch executes in translate_teleop_status. | Branch body |
| 149 | error = "missing fields: reason/stop_required" | Assignment / annotation | Updates error from 'missing fields: reason/stop_required'. | Evaluated in translate_teleop_status; state changes may affect later calls. | error |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | return TeleopStatus( | Return | Exits with TeleopStatus(state=TeleopState.ERROR if error else _teleop_state(data, fresh.stale), valid=_bool(data, 'valid'), deadman=_bool(data, 'deadman'),…. | Control and any result return to the caller. | Caller |
| 152 | state=TeleopState.ERROR if error else _teleop_state(data, fresh.stale), | Function or method call | Applies _teleop_state to data, fresh.stale. | Runs when translate_teleop_status reaches the expression. | _teleop_state |
| 153 | valid=_bool(data, "valid"), | Function or method call | Applies _bool to data, 'valid'. | Runs when translate_teleop_status reaches the expression. | _bool |
| 154 | deadman=_bool(data, "deadman"), | Function or method call | Applies _bool to data, 'deadman'. | Runs when translate_teleop_status reaches the expression. | _bool |
| 155 | execute_requested=_bool(data, "execute_requested"), | Function or method call | Applies _bool to data, 'execute_requested'. | Runs when translate_teleop_status reaches the expression. | _bool |
| 156 | watchdog_ok=_bool(data, "watchdog_ok"), | Function or method call | Applies _bool to data, 'watchdog_ok'. | Runs when translate_teleop_status reaches the expression. | _bool |
| 157 | limits_ok=_bool(data, "limits_ok"), | Function or method call | Applies _bool to data, 'limits_ok'. | Runs when translate_teleop_status reaches the expression. | _bool |
| 158 | finite=_bool(data, "finite"), | Function or method call | Applies _bool to data, 'finite'. | Runs when translate_teleop_status reaches the expression. | _bool |
| 159 | stop_required=_bool(data, "stop_required"), | Function or method call | Applies _bool to data, 'stop_required'. | Runs when translate_teleop_status reaches the expression. | _bool |
| 160 | dry_run_only=_bool(data, "dry_run_only"), | Function or method call | Applies _bool to data, 'dry_run_only'. | Runs when translate_teleop_status reaches the expression. | _bool |
| 161 | command=command, | Statement / continuation | Contributes command=command, to the surrounding expression, declaration or configuration. | Interpreted in translate_teleop_status; effects depend on adjacent lines. | Enclosing construct |
| 162 | reason=_str(data, "reason"), | Function or method call | Applies _str to data, 'reason'. | Runs when translate_teleop_status reaches the expression. | _str |
| 163 | error=error, | Statement / continuation | Contributes error=error, to the surrounding expression, declaration or configuration. | Interpreted in translate_teleop_status; effects depend on adjacent lines. | Enclosing construct |
| 164 | freshness=fresh, | Statement / continuation | Contributes freshness=fresh, to the surrounding expression, declaration or configuration. | Interpreted in translate_teleop_status; effects depend on adjacent lines. | Enclosing construct |
| 165 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | # -- /booster_t2/bridge/capabilities ------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | # (key, label, bridge field or None when the bridge does not expose it yet, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 171 | #  detail used when not exposed) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 172 | CAPABILITY_CATALOG: tuple[tuple[str, str, Optional[str], str], ...] = ( | Assignment / annotation | Updates CAPABILITY_CATALOG from (('locomotion', 'Locomotion', 'locomotion', ''), ('posture', 'Posture', 'posture', ''), ('builtin_action', 'Built-in actions', 'builtin_action', ''), ('head', …. | Evaluated in module / file scope; state changes may affect later calls. | CAPABILITY_CATALOG |
| 173 | ("locomotion", "Locomotion", "locomotion", ""), | Statement / continuation | Contributes ("locomotion", "Locomotion", "locomotion", ""), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | ("posture", "Posture", "posture", ""), | Statement / continuation | Contributes ("posture", "Posture", "posture", ""), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | ("builtin_action", "Built-in actions", "builtin_action", ""), | Statement / continuation | Contributes ("builtin_action", "Built-in actions", "builtin_action", ""), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | ("head", "Head", "head", ""), | Statement / continuation | Contributes ("head", "Head", "head", ""), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | ("arms", "Arms", None, "Arm state exists in core; not exposed over ROS 2"), | Statement / continuation | Contributes ("arms", "Arms", None, "Arm state exists in core; not exposed over ROS 2"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | ("gripper", "Gripper", "gripper", ""), | Statement / continuation | Contributes ("gripper", "Gripper", "gripper", ""), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | ("dexterous_hand", "Dexterous hand", "dexterous_hand", ""), | Statement / continuation | Contributes ("dexterous_hand", "Dexterous hand", "dexterous_hand", ""), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | ("perception", "Perception", None, "Module not integrated yet"), | Statement / continuation | Contributes ("perception", "Perception", None, "Module not integrated yet"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | ("navigation", "Navigation", None, "Module not integrated yet"), | Statement / continuation | Contributes ("navigation", "Navigation", None, "Module not integrated yet"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | ("voice", "Voice", None, "Module not integrated yet"), | Statement / continuation | Contributes ("voice", "Voice", None, "Module not integrated yet"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | ("ai", "AI", None, "Module not integrated yet"), | Statement / continuation | Contributes ("ai", "AI", None, "Module not integrated yet"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | def translate_capabilities( | Function definition | Binds translate_capabilities with arguments cached: Optional[CachedMessage], teleop: TeleopStatus, stale_after_ms: int, now_mono: float . | Defines the callable during module or class initialization; body runs on invocation. | translate_capabilities |
| 188 | cached: Optional[CachedMessage], | Statement / continuation | Contributes cached: Optional[CachedMessage], to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 189 | teleop: TeleopStatus, | Statement / continuation | Contributes teleop: TeleopStatus, to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 190 | stale_after_ms: int, | Statement / continuation | Contributes stale_after_ms: int, to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 191 | now_mono: float, | Statement / continuation | Contributes now_mono: float, to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 192 | ) -&gt; list[CapabilityStatus]: | Statement / continuation | Contributes ) -&gt; list[CapabilityStatus]: to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 193 | fresh = freshness(cached, stale_after_ms, now_mono) | Assignment / annotation | Updates fresh from freshness(cached, stale_after_ms, now_mono). | Evaluated in translate_capabilities; state changes may affect later calls. | fresh |
| 194 | data: Optional[dict[str, Any]] = None | Assignment / annotation | Updates data from None. | Evaluated in translate_capabilities; state changes may affect later calls. | data |
| 195 | parse_error: Optional[str] = None | Assignment / annotation | Updates parse_error from None. | Evaluated in translate_capabilities; state changes may affect later calls. | parse_error |
| 196 | if cached is not None: | Conditional | Checks cached is not None. | Only the matching branch executes in translate_capabilities. | Branch body |
| 197 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 198 | data = _parse_object(cached.raw) | Assignment / annotation | Updates data from _parse_object(cached.raw). | Evaluated in translate_capabilities; state changes may affect later calls. | data |
| 199 | except TranslationError as exc: | Statement / continuation | Contributes except TranslationError as exc: to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 200 | parse_error = str(exc) | Assignment / annotation | Updates parse_error from str(exc). | Evaluated in translate_capabilities; state changes may affect later calls. | parse_error |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | teleop_live = teleop.freshness.received and not teleop.freshness.stale | Assignment / annotation | Updates teleop_live from teleop.freshness.received and (not teleop.freshness.stale). | Evaluated in translate_capabilities; state changes may affect later calls. | teleop_live |
| 203 | result: list[CapabilityStatus] = [] | Assignment / annotation | Updates result from []. | Evaluated in translate_capabilities; state changes may affect later calls. | result |
| 204 | for key, label, field, not_exposed in CAPABILITY_CATALOG: | Iteration | Binds (key, label, field, not_exposed) for members of CAPABILITY_CATALOG. | Repeats the enclosed operations in translate_capabilities. | Loop body |
| 205 | if field is None: | Conditional | Checks field is None. | Only the matching branch executes in translate_capabilities. | Branch body |
| 206 | result.append( | Function or method call | Applies result.append to CapabilityStatus(key=key, label=label, state=CapabilityState.NOT_CONFIGURED, detail=not_exposed). | Runs when translate_capabilities reaches the expression. | result.append |
| 207 | CapabilityStatus( | Function or method call | Applies CapabilityStatus to the configured arguments. | Runs when translate_capabilities reaches the expression. | CapabilityStatus |
| 208 | key=key, label=label, | Statement / continuation | Contributes key=key, label=label, to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 209 | state=CapabilityState.NOT_CONFIGURED, detail=not_exposed, | Statement / continuation | Contributes state=CapabilityState.NOT_CONFIGURED, detail=not_exposed, to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 210 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | # Locomotion is reachable through the Section 35 teleop node even | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 215 | # though the read-only bridge reports no locomotion authority. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 216 | if key == "locomotion" and teleop_live: | Conditional | Checks key == 'locomotion' and teleop_live. | Only the matching branch executes in translate_capabilities. | Branch body |
| 217 | if teleop.dry_run_only is False: | Conditional | Checks teleop.dry_run_only is False. | Only the matching branch executes in translate_capabilities. | Branch body |
| 218 | state, detail = CapabilityState.ACTIVE, "Teleop node reports live execution" | Assignment / annotation | Updates (state, detail) from (CapabilityState.ACTIVE, 'Teleop node reports live execution'). | Evaluated in translate_capabilities; state changes may affect later calls. | (state, detail) |
| 219 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 220 | state, detail = CapabilityState.DRY_RUN, "Teleop node, dry-run only" | Assignment / annotation | Updates (state, detail) from (CapabilityState.DRY_RUN, 'Teleop node, dry-run only'). | Evaluated in translate_capabilities; state changes may affect later calls. | (state, detail) |
| 221 | result.append(CapabilityStatus(key=key, label=label, state=state, detail=detail)) | Function or method call | Applies result.append to CapabilityStatus(key=key, label=label, state=state, detail=detail). | Runs when translate_capabilities reaches the expression. | result.append |
| 222 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | if parse_error: | Conditional | Checks parse_error. | Only the matching branch executes in translate_capabilities. | Branch body |
| 225 | state, detail = CapabilityState.ERROR, parse_error | Assignment / annotation | Updates (state, detail) from (CapabilityState.ERROR, parse_error). | Evaluated in translate_capabilities; state changes may affect later calls. | (state, detail) |
| 226 | elif data is None: | Conditional | Checks data is None. | Only the matching branch executes in translate_capabilities. | Branch body |
| 227 | state, detail = CapabilityState.UNAVAILABLE, "No capability data received" | Assignment / annotation | Updates (state, detail) from (CapabilityState.UNAVAILABLE, 'No capability data received'). | Evaluated in translate_capabilities; state changes may affect later calls. | (state, detail) |
| 228 | elif fresh.stale: | Conditional | Checks fresh.stale. | Only the matching branch executes in translate_capabilities. | Branch body |
| 229 | state, detail = CapabilityState.STALE, "Capability data is stale" | Assignment / annotation | Updates (state, detail) from (CapabilityState.STALE, 'Capability data is stale'). | Evaluated in translate_capabilities; state changes may affect later calls. | (state, detail) |
| 230 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 231 | flag = _bool(data, field) | Assignment / annotation | Updates flag from _bool(data, field). | Evaluated in translate_capabilities; state changes may affect later calls. | flag |
| 232 | if flag is None: | Conditional | Checks flag is None. | Only the matching branch executes in translate_capabilities. | Branch body |
| 233 | state, detail = CapabilityState.UNAVAILABLE, "Not reported by bridge" | Assignment / annotation | Updates (state, detail) from (CapabilityState.UNAVAILABLE, 'Not reported by bridge'). | Evaluated in translate_capabilities; state changes may affect later calls. | (state, detail) |
| 234 | elif flag: | Conditional | Checks flag. | Only the matching branch executes in translate_capabilities. | Branch body |
| 235 | state, detail = CapabilityState.AVAILABLE, "Exposed by ROS bridge" | Assignment / annotation | Updates (state, detail) from (CapabilityState.AVAILABLE, 'Exposed by ROS bridge'). | Evaluated in translate_capabilities; state changes may affect later calls. | (state, detail) |
| 236 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in translate_capabilities; effects depend on adjacent lines. | Enclosing construct |
| 237 | state, detail = CapabilityState.UNAVAILABLE, "Not exposed by ROS bridge" | Assignment / annotation | Updates (state, detail) from (CapabilityState.UNAVAILABLE, 'Not exposed by ROS bridge'). | Evaluated in translate_capabilities; state changes may affect later calls. | (state, detail) |
| 238 | result.append(CapabilityStatus(key=key, label=label, state=state, detail=detail)) | Function or method call | Applies result.append to CapabilityStatus(key=key, label=label, state=state, detail=detail). | Runs when translate_capabilities reaches the expression. | result.append |
| 239 | return result | Return | Exits with result. | Control and any result return to the caller. | Caller |

<a id="f-70efee9bb7f3bd"></a>

#### 10.319 Booster_T2/dashboard/backend/app/robots/capabilities.py

- Package and format — · python · dashboard Python service. 56 lines.
- Role Capability support and integration rules (Stages 06–07)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850).
- Definitions check_key L19, capability_support L24, summary_from_support L34, integration_block L46.

**Original source with line numbers**

```python
    1  """Capability support and integration rules (Stages 06–07).
    2  
    3  The adapter is the source of capability truth (``RobotAdapter.capability_support``).
    4  A concrete adapter declares one support state per area; its descriptor's
    5  ``capabilities`` bools are derived from that map (``summary_from_support``), so
    6  the two cannot disagree. ``capability_support`` below derives a state from a
    7  descriptor alone; it is the fallback for adapters without a map.
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  from collections.abc import Mapping
   13  from typing import Optional
   14  
   15  from app.models.common import ErrorCode
   16  from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotCapabilitySummary, RobotDescriptor
   17  
   18  
   19  def check_key(key: str) -> None:
   20      if key not in CAPABILITY_KEYS:
   21          raise ValueError(f"unknown capability {key!r}; expected one of {CAPABILITY_KEYS}")
   22  
   23  
   24  def capability_support(descriptor: RobotDescriptor, key: str) -> CapabilitySupport:
   25      """Support state derived from a descriptor (bool + integration state)."""
   26      check_key(key)
   27      if not getattr(descriptor.capabilities, key):
   28          return "unsupported"
   29      if descriptor.integration_state == "integration_pending":
   30          return "integration_pending"
   31      return "supported"
   32  
   33  
   34  def summary_from_support(support: Mapping[str, CapabilitySupport]) -> RobotCapabilitySummary:
   35      """Descriptor bools from an adapter's support map: true unless ``unsupported``.
   36  
   37      Requires all nine areas, so a new area cannot be forgotten silently.
   38      """
   39      missing = set(CAPABILITY_KEYS) - set(support)
   40      extra = set(support) - set(CAPABILITY_KEYS)
   41      if missing or extra:
   42          raise ValueError(f"capability map must name exactly {CAPABILITY_KEYS} (missing {missing}, extra {extra})")
   43      return RobotCapabilitySummary(**{key: support[key] != "unsupported" for key in CAPABILITY_KEYS})
   44  
   45  
   46  def integration_block(descriptor: RobotDescriptor) -> Optional[tuple[ErrorCode, str]]:
   47      """Why the dashboard cannot use this robot at all (code, message), or None."""
   48      state = descriptor.integration_state
   49      if state == "integration_pending":
   50          return (
   51              ErrorCode.ROBOT_INTEGRATION_PENDING,
   52              f"{descriptor.name} is integration_pending: registered, but the dashboard cannot use this robot yet",
   53          )
   54      if state == "unavailable":
   55          return ErrorCode.ROBOT_UNAVAILABLE, f"{descriptor.name} is unavailable"
   56      return None
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Capability support and integration rules (Stages 06–07). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The adapter is the source of capability truth (``RobotAdapter.capability_support``). | Statement / continuation | Contributes The adapter is the source of capability truth (``RobotAdapter.capability_support``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | A concrete adapter declares one support state per area; its descriptor's | Statement / continuation | Contributes A concrete adapter declares one support state per area; its descriptor's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``capabilities`` bools are derived from that map (``summary_from_support``), so | Statement / continuation | Contributes ``capabilities`` bools are derived from that map (``summary_from_support``), so to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | the two cannot disagree. ``capability_support`` below derives a state from a | Statement / continuation | Contributes the two cannot disagree. ``capability_support`` below derives a state from a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | descriptor alone; it is the fallback for adapters without a map. | Statement / continuation | Contributes descriptor alone; it is the fallback for adapters without a map. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from collections.abc import Mapping | Python import | from collections.abc import Mapping | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotCapabilitySummary, RobotDescriptor | Python import | from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotCapabilitySummary, RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def check_key(key: str) -&gt; None: | Function definition | Binds check_key with arguments key: str . | Defines the callable during module or class initialization; body runs on invocation. | check_key |
| 20 | if key not in CAPABILITY_KEYS: | Conditional | Checks key not in CAPABILITY_KEYS. | Only the matching branch executes in check_key. | Branch body |
| 21 | raise ValueError(f"unknown capability {key!r}; expected one of {CAPABILITY_KEYS}") | Exception | Raises ValueError(f'unknown capability {key!r}; expected one of {CAPABILITY_KEYS}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | def capability_support(descriptor: RobotDescriptor, key: str) -&gt; CapabilitySupport: | Function definition | Binds capability_support with arguments descriptor: RobotDescriptor, key: str . | Defines the callable during module or class initialization; body runs on invocation. | capability_support |
| 25 | """Support state derived from a descriptor (bool + integration state).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 26 | check_key(key) | Function or method call | Applies check_key to key. | Runs when capability_support reaches the expression. | check_key |
| 27 | if not getattr(descriptor.capabilities, key): | Conditional | Checks not getattr(descriptor.capabilities, key). | Only the matching branch executes in capability_support. | Branch body |
| 28 | return "unsupported" | Return | Exits with 'unsupported'. | Control and any result return to the caller. | Caller |
| 29 | if descriptor.integration_state == "integration_pending": | Conditional | Checks descriptor.integration_state == 'integration_pending'. | Only the matching branch executes in capability_support. | Branch body |
| 30 | return "integration_pending" | Return | Exits with 'integration_pending'. | Control and any result return to the caller. | Caller |
| 31 | return "supported" | Return | Exits with 'supported'. | Control and any result return to the caller. | Caller |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def summary_from_support(support: Mapping[str, CapabilitySupport]) -&gt; RobotCapabilitySummary: | Function definition | Binds summary_from_support with arguments support: Mapping[str, CapabilitySupport] . | Defines the callable during module or class initialization; body runs on invocation. | summary_from_support |
| 35 | """Descriptor bools from an adapter's support map: true unless ``unsupported``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | Requires all nine areas, so a new area cannot be forgotten silently. | Statement / continuation | Contributes Requires all nine areas, so a new area cannot be forgotten silently. to the surrounding expression, declaration or configuration. | Interpreted in summary_from_support; effects depend on adjacent lines. | Enclosing construct |
| 38 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in summary_from_support; effects depend on adjacent lines. | Enclosing construct |
| 39 | missing = set(CAPABILITY_KEYS) - set(support) | Assignment / annotation | Updates missing from set(CAPABILITY_KEYS) - set(support). | Evaluated in summary_from_support; state changes may affect later calls. | missing |
| 40 | extra = set(support) - set(CAPABILITY_KEYS) | Assignment / annotation | Updates extra from set(support) - set(CAPABILITY_KEYS). | Evaluated in summary_from_support; state changes may affect later calls. | extra |
| 41 | if missing or extra: | Conditional | Checks missing or extra. | Only the matching branch executes in summary_from_support. | Branch body |
| 42 | raise ValueError(f"capability map must name exactly {CAPABILITY_KEYS} (missing {missing}, extra {extra})") | Exception | Raises ValueError(f'capability map must name exactly {CAPABILITY_KEYS} (missing {missing}, extra {extra})'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 43 | return RobotCapabilitySummary(**{key: support[key] != "unsupported" for key in CAPABILITY_KEYS}) | Return | Exits with RobotCapabilitySummary(**{key: support[key] != 'unsupported' for key in CAPABILITY_KEYS}). | Control and any result return to the caller. | Caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def integration_block(descriptor: RobotDescriptor) -&gt; Optional[tuple[ErrorCode, str]]: | Function definition | Binds integration_block with arguments descriptor: RobotDescriptor . | Defines the callable during module or class initialization; body runs on invocation. | integration_block |
| 47 | """Why the dashboard cannot use this robot at all (code, message), or None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 48 | state = descriptor.integration_state | Assignment / annotation | Updates state from descriptor.integration_state. | Evaluated in integration_block; state changes may affect later calls. | state |
| 49 | if state == "integration_pending": | Conditional | Checks state == 'integration_pending'. | Only the matching branch executes in integration_block. | Branch body |
| 50 | return ( | Return | Exits with (ErrorCode.ROBOT_INTEGRATION_PENDING, f'{descriptor.name} is integration_pending: registered, but the dashboard cannot use this robot yet'). | Control and any result return to the caller. | Caller |
| 51 | ErrorCode.ROBOT_INTEGRATION_PENDING, | Statement / continuation | Contributes ErrorCode.ROBOT_INTEGRATION_PENDING, to the surrounding expression, declaration or configuration. | Interpreted in integration_block; effects depend on adjacent lines. | Enclosing construct |
| 52 | f"{descriptor.name} is integration_pending: registered, but the dashboard cannot use this robot yet", | Statement / continuation | Contributes f"{descriptor.name} is integration_pending: registered, but the dashboard cannot use this robot yet", to the surrounding expression, declaration or configuration. | Interpreted in integration_block; effects depend on adjacent lines. | Enclosing construct |
| 53 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | if state == "unavailable": | Conditional | Checks state == 'unavailable'. | Only the matching branch executes in integration_block. | Branch body |
| 55 | return ErrorCode.ROBOT_UNAVAILABLE, f"{descriptor.name} is unavailable" | Return | Exits with (ErrorCode.ROBOT_UNAVAILABLE, f'{descriptor.name} is unavailable'). | Control and any result return to the caller. | Caller |
| 56 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |

<a id="f-89fd41027f1ac1"></a>

#### 10.320 Booster_T2/dashboard/backend/app/robots/identity.py

- Package and format — · python · dashboard Python service. 34 lines.
- Role Source identity of robot data (Stage 05)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_robot_identity.py](part_048.md#f-ec6fc19ba8f277).
- Definitions RobotIdentityError L18, source_robot_id L22.

**Original source with line numbers**

```python
    1  """Source identity of robot data (Stage 05).
    2  
    3  ``robot_id`` on a payload names the robot that PRODUCED the data: the feed,
    4  catalog or command path that owns it. It is never copied from the active
    5  robot (``registry.active()``), which is the user's selection. The two may
    6  differ, and that difference must stay visible.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  from typing import get_args
   12  
   13  from app.models.robots import RobotId
   14  
   15  KNOWN_ROBOT_IDS: frozenset[str] = frozenset(get_args(RobotId))
   16  
   17  
   18  class RobotIdentityError(RuntimeError):
   19      """A producer of robot data cannot state which robot it serves."""
   20  
   21  
   22  def source_robot_id(owner: object, what: str = "data source") -> RobotId:
   23      """The robot id an owner declares (``owner.robot_id``), validated.
   24  
   25      Raises instead of guessing: a payload without a trustworthy source
   26      identity must not be produced.
   27      """
   28      value = getattr(owner, "robot_id", None)
   29      if value not in KNOWN_ROBOT_IDS:
   30          raise RobotIdentityError(
   31              f"{what} {type(owner).__name__} declares no valid robot_id (got {value!r}); "
   32              f"expected one of {sorted(KNOWN_ROBOT_IDS)}"
   33          )
   34      return value  # type: ignore[return-value]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Source identity of robot data (Stage 05). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``robot_id`` on a payload names the robot that PRODUCED the data: the feed, | Statement / continuation | Contributes ``robot_id`` on a payload names the robot that PRODUCED the data: the feed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | catalog or command path that owns it. It is never copied from the active | Statement / continuation | Contributes catalog or command path that owns it. It is never copied from the active to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | robot (``registry.active()``), which is the user's selection. The two may | Statement / continuation | Contributes robot (``registry.active()``), which is the user's selection. The two may to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | differ, and that difference must stay visible. | Statement / continuation | Contributes differ, and that difference must stay visible. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from typing import get_args | Python import | from typing import get_args | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | KNOWN_ROBOT_IDS: frozenset[str] = frozenset(get_args(RobotId)) | Assignment / annotation | Updates KNOWN_ROBOT_IDS from frozenset(get_args(RobotId)). | Evaluated in module / file scope; state changes may affect later calls. | KNOWN_ROBOT_IDS |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | class RobotIdentityError(RuntimeError): | Class definition | Binds RobotIdentityError with bases RuntimeError. | Class body is evaluated when the definition is reached. | RobotIdentityError |
| 19 | """A producer of robot data cannot state which robot it serves.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def source_robot_id(owner: object, what: str = "data source") -&gt; RobotId: | Function definition | Binds source_robot_id with arguments owner: object, what: str='data source' . | Defines the callable during module or class initialization; body runs on invocation. | source_robot_id |
| 23 | """The robot id an owner declares (``owner.robot_id``), validated. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | Raises instead of guessing: a payload without a trustworthy source | Statement / continuation | Contributes Raises instead of guessing: a payload without a trustworthy source to the surrounding expression, declaration or configuration. | Interpreted in source_robot_id; effects depend on adjacent lines. | Enclosing construct |
| 26 | identity must not be produced. | Statement / continuation | Contributes identity must not be produced. to the surrounding expression, declaration or configuration. | Interpreted in source_robot_id; effects depend on adjacent lines. | Enclosing construct |
| 27 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in source_robot_id; effects depend on adjacent lines. | Enclosing construct |
| 28 | value = getattr(owner, "robot_id", None) | Assignment / annotation | Updates value from getattr(owner, 'robot_id', None). | Evaluated in source_robot_id; state changes may affect later calls. | value |
| 29 | if value not in KNOWN_ROBOT_IDS: | Conditional | Checks value not in KNOWN_ROBOT_IDS. | Only the matching branch executes in source_robot_id. | Branch body |
| 30 | raise RobotIdentityError( | Exception | Raises RobotIdentityError(f'{what} {type(owner).__name__} declares no valid robot_id (got {value!r}); expected one of {sorted(KNOWN_ROBOT_IDS)}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 31 | f"{what} {type(owner).__name__} declares no valid robot_id (got {value!r}); " | Function or method call | Applies type to owner. | Runs when source_robot_id reaches the expression. | type |
| 32 | f"expected one of {sorted(KNOWN_ROBOT_IDS)}" | Function or method call | Applies sorted to KNOWN_ROBOT_IDS. | Runs when source_robot_id reaches the expression. | sorted |
| 33 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | return value  # type: ignore[return-value] | Return | Exits with value. | Control and any result return to the caller. | Caller |

<a id="f-c29e30fc7763a8"></a>

#### 10.321 Booster_T2/dashboard/backend/app/robots/manipulation.py

- Package and format — · python · dashboard Python service. 119 lines.
- Role Robot-neutral manipulation helpers (Stage 27)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60).
- Definitions manipulation_capability L35, manip_section L44, targets_from_perception L59, no_manipulation_snapshot L83.

**Original source with line numbers**

```python
    1  """Robot-neutral manipulation helpers (Stage 27).
    2  
    3  Sections with the Stage 23 data-group rules, the capability state, object
    4  targets from the common perception model (Stage 25) and the snapshot of a
    5  robot whose manipulation the dashboard does not use. Nothing here knows a
    6  robot, an SDK or a perception implementation: targets come only from
    7  ``app.models.perception``.
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  import time
   13  from typing import Any, Optional
   14  
   15  from app.models.manipulation import (
   16      ActivitySection,
   17      ManipulationCapability,
   18      ManipulationCommand,
   19      ManipulationIssue,
   20      ManipulationSection,
   21      ManipulationSnapshot,
   22      ObjectTarget,
   23      PerceptionDependency,
   24      TargetSection,
   25      TargetValues,
   26  )
   27  from app.models.perception import PerceptionSnapshot
   28  from app.models.robots import CapabilitySupport, RobotId
   29  from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorState
   30  from app.models.status import Freshness
   31  
   32  PENDING_STATE = {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING}
   33  
   34  
   35  def manipulation_capability(support: CapabilitySupport, reachable: bool) -> ManipulationCapability:
   36      """The adapter's declared support, and whether its request path exists in this backend."""
   37      if support in ("unsupported", "integration_pending"):
   38          return support
   39      if not reachable:
   40          return "unavailable"
   41      return "test_later" if support == "test_later" else "available"
   42  
   43  
   44  def manip_section(model: type[ManipulationSection], key: str, label: str, state: SensorState, *, values: Any = None,
   45                    side: Optional[str] = None, freshness: Optional[Freshness] = None, source: Optional[str] = None,
   46                    origin: SensorOrigin = SensorOrigin.NONE, reason: str = "") -> Any:
   47      if state in AVAILABLE_STATES and values is None:
   48          state, reason = SensorState.NO_DATA, reason or f"No {label.lower()} reported"
   49      if state not in AVAILABLE_STATES:
   50          values = None
   51      return model(
   52          key=key, label=label, side=side, supported=state not in UNSUPPORTED_STATES, available=values is not None,
   53          state=state, freshness=freshness,
   54          timestamp=freshness.last_update if freshness is not None and freshness.received else None,
   55          source=source, origin=origin, reason=reason, values=values,
   56      )
   57  
   58  
   59  def targets_from_perception(perception: Optional[PerceptionSnapshot]) -> tuple[TargetSection, PerceptionDependency]:
   60      """Object targets from the robot's perception detections (common model only), or why there are none."""
   61      if perception is None:
   62          why = "No perception outputs were read for this robot"
   63          return (manip_section(TargetSection, "targets", "Object targets", SensorState.NOT_REPORTED, reason=why),
   64                  PerceptionDependency(state=SensorState.NOT_REPORTED, available=False, reason=why))
   65      det = perception.detections
   66      dependency = PerceptionDependency(state=det.state, available=det.available, source=det.source, reason=det.reason)
   67      if not det.available or det.values is None:
   68          return (manip_section(TargetSection, "targets", "Object targets", det.state,
   69                                reason=f"No object source: {det.reason or 'no perception detections'}"), dependency)
   70      source = det.source or "perception"
   71      targets = [
   72          ObjectTarget(
   73              id=d.track_id or f"det-{i}", label=d.label, source=source, confidence=d.confidence, bbox=d.bbox,
   74              timestamp=d.timestamp if d.timestamp is not None else det.timestamp,
   75          )
   76          for i, d in enumerate(det.values.detections)
   77      ]
   78      section = manip_section(TargetSection, "targets", "Object targets", det.state, values=TargetValues(targets=targets),
   79                              freshness=det.freshness, source=source, origin=det.origin, reason=det.reason)
   80      return section, dependency
   81  
   82  
   83  def no_manipulation_snapshot(
   84      robot_id: RobotId,
   85      support: CapabilitySupport,
   86      detail: str,
   87      perception: Optional[PerceptionSnapshot],
   88      *,
   89      activity_reason: Optional[str] = None,
   90      arms_reason: Optional[str] = None,
   91      actions_reason: Optional[str] = None,
   92      issues: Optional[list[ManipulationIssue]] = None,
   93      extensions: Optional[dict[str, Any]] = None,
   94  ) -> ManipulationSnapshot:
   95      """A robot whose manipulation the dashboard does not use: no actions, no controls, every section says why."""
   96      capability = manipulation_capability(support, reachable=False)
   97      state = PENDING_STATE.get(capability, SensorState.UNAVAILABLE)
   98      targets, dependency = targets_from_perception(perception)
   99      return ManipulationSnapshot(
  100          robot_id=robot_id,
  101          server_time=time.time() * 1000.0,
  102          capability=capability,
  103          supported=capability == "unavailable",
  104          available=False,
  105          origin=SensorOrigin.NONE,
  106          reason=detail,
  107          arms=[],
  108          arms_reason=arms_reason or detail,
  109          hands=[],
  110          hands_reason=detail,
  111          activity=manip_section(ActivitySection, "activity", "Manipulation activity", state, reason=activity_reason or detail),
  112          targets=targets,
  113          perception=dependency,
  114          actions=[],
  115          actions_reason=actions_reason or detail,
  116          commands=ManipulationCommand(supported=False, detail=detail),
  117          issues=issues or [],
  118          extensions=extensions or {},
  119      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral manipulation helpers (Stage 27). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Sections with the Stage 23 data-group rules, the capability state, object | Statement / continuation | Contributes Sections with the Stage 23 data-group rules, the capability state, object to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | targets from the common perception model (Stage 25) and the snapshot of a | Statement / continuation | Contributes targets from the common perception model (Stage 25) and the snapshot of a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | robot whose manipulation the dashboard does not use. Nothing here knows a | Statement / continuation | Contributes robot whose manipulation the dashboard does not use. Nothing here knows a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | robot, an SDK or a perception implementation: targets come only from | Statement / continuation | Contributes robot, an SDK or a perception implementation: targets come only from to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ``app.models.perception``. | Statement / continuation | Contributes ``app.models.perception``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.models.manipulation import ( | Python import | from app.models.manipulation import ActivitySection, ManipulationCapability, ManipulationCommand, ManipulationIssue, ManipulationSection, ManipulationSnapshot, ObjectTarget, … | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | ActivitySection, | Statement / continuation | Contributes ActivitySection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ManipulationCapability, | Statement / continuation | Contributes ManipulationCapability, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ManipulationCommand, | Statement / continuation | Contributes ManipulationCommand, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ManipulationIssue, | Statement / continuation | Contributes ManipulationIssue, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ManipulationSection, | Statement / continuation | Contributes ManipulationSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ManipulationSnapshot, | Statement / continuation | Contributes ManipulationSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ObjectTarget, | Statement / continuation | Contributes ObjectTarget, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | PerceptionDependency, | Statement / continuation | Contributes PerceptionDependency, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | TargetSection, | Statement / continuation | Contributes TargetSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | TargetValues, | Statement / continuation | Contributes TargetValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.models.robots import CapabilitySupport, RobotId | Python import | from app.models.robots import CapabilitySupport, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorState | Python import | from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.models.status import Freshness | Python import | from app.models.status import Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | PENDING_STATE = {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING} | Assignment / annotation | Updates PENDING_STATE from {'unsupported': SensorState.UNSUPPORTED, 'integration_pending': SensorState.INTEGRATION_PENDING}. | Evaluated in module / file scope; state changes may affect later calls. | PENDING_STATE |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def manipulation_capability(support: CapabilitySupport, reachable: bool) -&gt; ManipulationCapability: | Function definition | Binds manipulation_capability with arguments support: CapabilitySupport, reachable: bool . | Defines the callable during module or class initialization; body runs on invocation. | manipulation_capability |
| 36 | """The adapter's declared support, and whether its request path exists in this backend.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 37 | if support in ("unsupported", "integration_pending"): | Conditional | Checks support in ('unsupported', 'integration_pending'). | Only the matching branch executes in manipulation_capability. | Branch body |
| 38 | return support | Return | Exits with support. | Control and any result return to the caller. | Caller |
| 39 | if not reachable: | Conditional | Checks not reachable. | Only the matching branch executes in manipulation_capability. | Branch body |
| 40 | return "unavailable" | Return | Exits with 'unavailable'. | Control and any result return to the caller. | Caller |
| 41 | return "test_later" if support == "test_later" else "available" | Return | Exits with 'test_later' if support == 'test_later' else 'available'. | Control and any result return to the caller. | Caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def manip_section(model: type[ManipulationSection], key: str, label: str, state: SensorState, *, values: Any = None, | Function definition | Binds manip_section with arguments model: type[ManipulationSection], key: str, label: str, state: SensorState, *, values: Any=None, side: Optional[str]=None, freshn… . | Defines the callable during module or class initialization; body runs on invocation. | manip_section |
| 45 | side: Optional[str] = None, freshness: Optional[Freshness] = None, source: Optional[str] = None, | Statement / continuation | Contributes side: Optional[str] = None, freshness: Optional[Freshness] = None, source: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in manip_section; effects depend on adjacent lines. | Enclosing construct |
| 46 | origin: SensorOrigin = SensorOrigin.NONE, reason: str = "") -&gt; Any: | Statement / continuation | Contributes origin: SensorOrigin = SensorOrigin.NONE, reason: str = "") -&gt; Any: to the surrounding expression, declaration or configuration. | Interpreted in manip_section; effects depend on adjacent lines. | Enclosing construct |
| 47 | if state in AVAILABLE_STATES and values is None: | Conditional | Checks state in AVAILABLE_STATES and values is None. | Only the matching branch executes in manip_section. | Branch body |
| 48 | state, reason = SensorState.NO_DATA, reason or f"No {label.lower()} reported" | Assignment / annotation | Updates (state, reason) from (SensorState.NO_DATA, reason or f'No {label.lower()} reported'). | Evaluated in manip_section; state changes may affect later calls. | (state, reason) |
| 49 | if state not in AVAILABLE_STATES: | Conditional | Checks state not in AVAILABLE_STATES. | Only the matching branch executes in manip_section. | Branch body |
| 50 | values = None | Assignment / annotation | Updates values from None. | Evaluated in manip_section; state changes may affect later calls. | values |
| 51 | return model( | Return | Exits with model(key=key, label=label, side=side, supported=state not in UNSUPPORTED_STATES, available=values is not None, state=state, freshness=freshness…. | Control and any result return to the caller. | Caller |
| 52 | key=key, label=label, side=side, supported=state not in UNSUPPORTED_STATES, available=values is not None, | Statement / continuation | Contributes key=key, label=label, side=side, supported=state not in UNSUPPORTED_STATES, available=values is not None, to the surrounding expression, declaration or configuration. | Interpreted in manip_section; effects depend on adjacent lines. | Enclosing construct |
| 53 | state=state, freshness=freshness, | Statement / continuation | Contributes state=state, freshness=freshness, to the surrounding expression, declaration or configuration. | Interpreted in manip_section; effects depend on adjacent lines. | Enclosing construct |
| 54 | timestamp=freshness.last_update if freshness is not None and freshness.received else None, | Statement / continuation | Contributes timestamp=freshness.last_update if freshness is not None and freshness.received else None, to the surrounding expression, declaration or configuration. | Interpreted in manip_section; effects depend on adjacent lines. | Enclosing construct |
| 55 | source=source, origin=origin, reason=reason, values=values, | Statement / continuation | Contributes source=source, origin=origin, reason=reason, values=values, to the surrounding expression, declaration or configuration. | Interpreted in manip_section; effects depend on adjacent lines. | Enclosing construct |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def targets_from_perception(perception: Optional[PerceptionSnapshot]) -&gt; tuple[TargetSection, PerceptionDependency]: | Function definition | Binds targets_from_perception with arguments perception: Optional[PerceptionSnapshot] . | Defines the callable during module or class initialization; body runs on invocation. | targets_from_perception |
| 60 | """Object targets from the robot's perception detections (common model only), or why there are none.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 61 | if perception is None: | Conditional | Checks perception is None. | Only the matching branch executes in targets_from_perception. | Branch body |
| 62 | why = "No perception outputs were read for this robot" | Assignment / annotation | Updates why from 'No perception outputs were read for this robot'. | Evaluated in targets_from_perception; state changes may affect later calls. | why |
| 63 | return (manip_section(TargetSection, "targets", "Object targets", SensorState.NOT_REPORTED, reason=why), | Return | Exits with (manip_section(TargetSection, 'targets', 'Object targets', SensorState.NOT_REPORTED, reason=why), PerceptionDependency(state=SensorState.NOT_REP…. | Control and any result return to the caller. | Caller |
| 64 | PerceptionDependency(state=SensorState.NOT_REPORTED, available=False, reason=why)) | Function or method call | Applies PerceptionDependency to the configured arguments. | Runs when targets_from_perception reaches the expression. | PerceptionDependency |
| 65 | det = perception.detections | Assignment / annotation | Updates det from perception.detections. | Evaluated in targets_from_perception; state changes may affect later calls. | det |
| 66 | dependency = PerceptionDependency(state=det.state, available=det.available, source=det.source, reason=det.reason) | Assignment / annotation | Updates dependency from PerceptionDependency(state=det.state, available=det.available, source=det.source, reason=det.reason). | Evaluated in targets_from_perception; state changes may affect later calls. | dependency |
| 67 | if not det.available or det.values is None: | Conditional | Checks not det.available or det.values is None. | Only the matching branch executes in targets_from_perception. | Branch body |
| 68 | return (manip_section(TargetSection, "targets", "Object targets", det.state, | Return | Exits with (manip_section(TargetSection, 'targets', 'Object targets', det.state, reason=f'No object source: {det.reason or 'no perception detections'}'), d…. | Control and any result return to the caller. | Caller |
| 69 | reason=f"No object source: {det.reason or 'no perception detections'}"), dependency) | Statement / continuation | Contributes reason=f"No object source: {det.reason or 'no perception detections'}"), dependency) to the surrounding expression, declaration or configuration. | Interpreted in targets_from_perception; effects depend on adjacent lines. | Enclosing construct |
| 70 | source = det.source or "perception" | Assignment / annotation | Updates source from det.source or 'perception'. | Evaluated in targets_from_perception; state changes may affect later calls. | source |
| 71 | targets = [ | Assignment / annotation | Updates targets from [ObjectTarget(id=d.track_id or f'det-{i}', label=d.label, source=source, confidence=d.confidence, bbox=d.bbox, timestamp=d.timestamp if d.timestamp is not None…. | Evaluated in targets_from_perception; state changes may affect later calls. | targets |
| 72 | ObjectTarget( | Function or method call | Applies ObjectTarget to the configured arguments. | Runs when targets_from_perception reaches the expression. | ObjectTarget |
| 73 | id=d.track_id or f"det-{i}", label=d.label, source=source, confidence=d.confidence, bbox=d.bbox, | Statement / continuation | Contributes id=d.track_id or f"det-{i}", label=d.label, source=source, confidence=d.confidence, bbox=d.bbox, to the surrounding expression, declaration or configuration. | Interpreted in targets_from_perception; effects depend on adjacent lines. | Enclosing construct |
| 74 | timestamp=d.timestamp if d.timestamp is not None else det.timestamp, | Statement / continuation | Contributes timestamp=d.timestamp if d.timestamp is not None else det.timestamp, to the surrounding expression, declaration or configuration. | Interpreted in targets_from_perception; effects depend on adjacent lines. | Enclosing construct |
| 75 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | for i, d in enumerate(det.values.detections) | Function or method call | Applies enumerate to det.values.detections. | Runs when targets_from_perception reaches the expression. | enumerate |
| 77 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | section = manip_section(TargetSection, "targets", "Object targets", det.state, values=TargetValues(targets=targets), | Assignment / annotation | Updates section from manip_section(TargetSection, 'targets', 'Object targets', det.state, values=TargetValues(targets=targets), freshness=det.freshness, source=source, origin=det.o…. | Evaluated in targets_from_perception; state changes may affect later calls. | section |
| 79 | freshness=det.freshness, source=source, origin=det.origin, reason=det.reason) | Statement / continuation | Contributes freshness=det.freshness, source=source, origin=det.origin, reason=det.reason) to the surrounding expression, declaration or configuration. | Interpreted in targets_from_perception; effects depend on adjacent lines. | Enclosing construct |
| 80 | return section, dependency | Return | Exits with (section, dependency). | Control and any result return to the caller. | Caller |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def no_manipulation_snapshot( | Function definition | Binds no_manipulation_snapshot with arguments robot_id: RobotId, support: CapabilitySupport, detail: str, perception: Optional[PerceptionSnapshot], *, activity_reason: Optiona… . | Defines the callable during module or class initialization; body runs on invocation. | no_manipulation_snapshot |
| 84 | robot_id: RobotId, | Statement / continuation | Contributes robot_id: RobotId, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 85 | support: CapabilitySupport, | Statement / continuation | Contributes support: CapabilitySupport, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 86 | detail: str, | Statement / continuation | Contributes detail: str, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 87 | perception: Optional[PerceptionSnapshot], | Statement / continuation | Contributes perception: Optional[PerceptionSnapshot], to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 88 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 89 | activity_reason: Optional[str] = None, | Statement / continuation | Contributes activity_reason: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 90 | arms_reason: Optional[str] = None, | Statement / continuation | Contributes arms_reason: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 91 | actions_reason: Optional[str] = None, | Statement / continuation | Contributes actions_reason: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 92 | issues: Optional[list[ManipulationIssue]] = None, | Statement / continuation | Contributes issues: Optional[list[ManipulationIssue]] = None, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 93 | extensions: Optional[dict[str, Any]] = None, | Statement / continuation | Contributes extensions: Optional[dict[str, Any]] = None, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 94 | ) -&gt; ManipulationSnapshot: | Statement / continuation | Contributes ) -&gt; ManipulationSnapshot: to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 95 | """A robot whose manipulation the dashboard does not use: no actions, no controls, every section says why.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 96 | capability = manipulation_capability(support, reachable=False) | Assignment / annotation | Updates capability from manipulation_capability(support, reachable=False). | Evaluated in no_manipulation_snapshot; state changes may affect later calls. | capability |
| 97 | state = PENDING_STATE.get(capability, SensorState.UNAVAILABLE) | Assignment / annotation | Updates state from PENDING_STATE.get(capability, SensorState.UNAVAILABLE). | Evaluated in no_manipulation_snapshot; state changes may affect later calls. | state |
| 98 | targets, dependency = targets_from_perception(perception) | Assignment / annotation | Updates (targets, dependency) from targets_from_perception(perception). | Evaluated in no_manipulation_snapshot; state changes may affect later calls. | (targets, dependency) |
| 99 | return ManipulationSnapshot( | Return | Exits with ManipulationSnapshot(robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, supported=capability == 'unavailable', availabl…. | Control and any result return to the caller. | Caller |
| 100 | robot_id=robot_id, | Statement / continuation | Contributes robot_id=robot_id, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 101 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when no_manipulation_snapshot reaches the expression. | time.time |
| 102 | capability=capability, | Statement / continuation | Contributes capability=capability, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 103 | supported=capability == "unavailable", | Statement / continuation | Contributes supported=capability == "unavailable", to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 104 | available=False, | Statement / continuation | Contributes available=False, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 105 | origin=SensorOrigin.NONE, | Statement / continuation | Contributes origin=SensorOrigin.NONE, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 106 | reason=detail, | Statement / continuation | Contributes reason=detail, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 107 | arms=[], | Statement / continuation | Contributes arms=[], to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 108 | arms_reason=arms_reason or detail, | Statement / continuation | Contributes arms_reason=arms_reason or detail, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 109 | hands=[], | Statement / continuation | Contributes hands=[], to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 110 | hands_reason=detail, | Statement / continuation | Contributes hands_reason=detail, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 111 | activity=manip_section(ActivitySection, "activity", "Manipulation activity", state, reason=activity_reason or detail), | Function or method call | Applies manip_section to ActivitySection, 'activity', 'Manipulation activity', state. | Runs when no_manipulation_snapshot reaches the expression. | manip_section |
| 112 | targets=targets, | Statement / continuation | Contributes targets=targets, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 113 | perception=dependency, | Statement / continuation | Contributes perception=dependency, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 114 | actions=[], | Statement / continuation | Contributes actions=[], to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 115 | actions_reason=actions_reason or detail, | Statement / continuation | Contributes actions_reason=actions_reason or detail, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 116 | commands=ManipulationCommand(supported=False, detail=detail), | Function or method call | Applies ManipulationCommand to the configured arguments. | Runs when no_manipulation_snapshot reaches the expression. | ManipulationCommand |
| 117 | issues=issues or [], | Statement / continuation | Contributes issues=issues or [], to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 118 | extensions=extensions or {}, | Statement / continuation | Contributes extensions=extensions or {}, to the surrounding expression, declaration or configuration. | Interpreted in no_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 119 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1006bbc96b99a3"></a>

#### 10.322 Booster_T2/dashboard/backend/app/robots/navigation.py

- Package and format — · python · dashboard Python service. 76 lines.
- Role Robot-neutral navigation helpers (Stage 26)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/navigation.py](part_036.md#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/paths.py](#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c).
- Definitions nav_section L27, unsupported_commands L41, no_navigation_snapshot L49.

**Original source with line numbers**

```python
    1  """Robot-neutral navigation helpers (Stage 26).
    2  
    3  Builds ``NavigationSnapshot`` sections with the Stage 23 data-group rules and
    4  the snapshot of a robot without a navigation interface. Nothing here knows a
    5  robot, ROS, a planner or a map server.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import time
   11  from typing import Any, Optional
   12  
   13  from app.models.navigation import (
   14      SECTION_LABELS,
   15      SECTION_MODELS,
   16      NavigationCommand,
   17      NavigationCommands,
   18      NavigationSection,
   19      NavigationSnapshot,
   20      NavigationState,
   21  )
   22  from app.models.robots import CapabilitySupport, RobotId
   23  from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorSource, SensorState
   24  from app.models.status import Freshness
   25  
   26  
   27  def nav_section(key: str, state: SensorState, *, values: Any = None, freshness: Optional[Freshness] = None,
   28                  source: Optional[str] = None, origin: SensorOrigin = SensorOrigin.NONE, reason: str = "") -> NavigationSection:
   29      if state in AVAILABLE_STATES and values is None:
   30          state, reason = SensorState.NO_DATA, reason or f"No {SECTION_LABELS[key].lower()} reported"
   31      if state not in AVAILABLE_STATES:
   32          values = None
   33      return SECTION_MODELS[key](
   34          key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None,
   35          state=state, freshness=freshness,
   36          timestamp=freshness.last_update if freshness is not None and freshness.received else None,
   37          source=source, origin=origin, reason=reason, values=values,
   38      )
   39  
   40  
   41  def unsupported_commands(detail: str) -> NavigationCommands:
   42      """No navigation interface: no goal, and no navigation stop (never replaced by the teleop STOP)."""
   43      return NavigationCommands(
   44          goal=NavigationCommand(supported=False, detail=detail),
   45          cancel=NavigationCommand(supported=False, detail=f"{detail}; navigation stop / cancel is not supported (the teleop STOP is not a navigation stop)"),
   46      )
   47  
   48  
   49  def no_navigation_snapshot(
   50      robot_id: RobotId,
   51      capability: CapabilitySupport,
   52      detail: str,
   53      *,
   54      sections: Optional[dict[str, NavigationSection]] = None,
   55      origin: SensorOrigin = SensorOrigin.NONE,
   56      sources: Optional[list[SensorSource]] = None,
   57  ) -> NavigationSnapshot:
   58      """A robot without a navigation interface; ``sections`` may still carry real reads (e.g. an odometry pose)."""
   59      state = {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING}.get(
   60          capability, SensorState.NOT_REPORTED
   61      )
   62      given = sections or {}
   63      return NavigationSnapshot(
   64          robot_id=robot_id,
   65          server_time=time.time() * 1000.0,
   66          capability=capability,
   67          supported=False,
   68          available=False,
   69          state=NavigationState.UNSUPPORTED,
   70          origin=origin,
   71          reason=detail,
   72          goal=None,
   73          commands=unsupported_commands(detail),
   74          sources=sources or [],
   75          **{key: given.get(key) or nav_section(key, state, reason=detail) for key in SECTION_MODELS},
   76      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral navigation helpers (Stage 26). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Builds ``NavigationSnapshot`` sections with the Stage 23 data-group rules and | Statement / continuation | Contributes Builds ``NavigationSnapshot`` sections with the Stage 23 data-group rules and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | the snapshot of a robot without a navigation interface. Nothing here knows a | Statement / continuation | Contributes the snapshot of a robot without a navigation interface. Nothing here knows a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | robot, ROS, a planner or a map server. | Statement / continuation | Contributes robot, ROS, a planner or a map server. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.models.navigation import ( | Python import | from app.models.navigation import SECTION_LABELS, SECTION_MODELS, NavigationCommand, NavigationCommands, NavigationSection, NavigationSnapshot, NavigationState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | SECTION_LABELS, | Statement / continuation | Contributes SECTION_LABELS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | SECTION_MODELS, | Statement / continuation | Contributes SECTION_MODELS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | NavigationCommand, | Statement / continuation | Contributes NavigationCommand, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | NavigationCommands, | Statement / continuation | Contributes NavigationCommands, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | NavigationSection, | Statement / continuation | Contributes NavigationSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | NavigationSnapshot, | Statement / continuation | Contributes NavigationSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | NavigationState, | Statement / continuation | Contributes NavigationState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | from app.models.robots import CapabilitySupport, RobotId | Python import | from app.models.robots import CapabilitySupport, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorSource, SensorState | Python import | from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorSource, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.status import Freshness | Python import | from app.models.status import Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def nav_section(key: str, state: SensorState, *, values: Any = None, freshness: Optional[Freshness] = None, | Function definition | Binds nav_section with arguments key: str, state: SensorState, *, values: Any=None, freshness: Optional[Freshness]=None, source: Optional[str]=None, origin: Senso… . | Defines the callable during module or class initialization; body runs on invocation. | nav_section |
| 28 | source: Optional[str] = None, origin: SensorOrigin = SensorOrigin.NONE, reason: str = "") -&gt; NavigationSection: | Statement / continuation | Contributes source: Optional[str] = None, origin: SensorOrigin = SensorOrigin.NONE, reason: str = "") -&gt; NavigationSection: to the surrounding expression, declaration or configuration. | Interpreted in nav_section; effects depend on adjacent lines. | Enclosing construct |
| 29 | if state in AVAILABLE_STATES and values is None: | Conditional | Checks state in AVAILABLE_STATES and values is None. | Only the matching branch executes in nav_section. | Branch body |
| 30 | state, reason = SensorState.NO_DATA, reason or f"No {SECTION_LABELS[key].lower()} reported" | Assignment / annotation | Updates (state, reason) from (SensorState.NO_DATA, reason or f'No {SECTION_LABELS[key].lower()} reported'). | Evaluated in nav_section; state changes may affect later calls. | (state, reason) |
| 31 | if state not in AVAILABLE_STATES: | Conditional | Checks state not in AVAILABLE_STATES. | Only the matching branch executes in nav_section. | Branch body |
| 32 | values = None | Assignment / annotation | Updates values from None. | Evaluated in nav_section; state changes may affect later calls. | values |
| 33 | return SECTION_MODELS[key]( | Return | Exits with SECTION_MODELS[key](key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None, state=state, fr…. | Control and any result return to the caller. | Caller |
| 34 | key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None, | Statement / continuation | Contributes key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None, to the surrounding expression, declaration or configuration. | Interpreted in nav_section; effects depend on adjacent lines. | Enclosing construct |
| 35 | state=state, freshness=freshness, | Statement / continuation | Contributes state=state, freshness=freshness, to the surrounding expression, declaration or configuration. | Interpreted in nav_section; effects depend on adjacent lines. | Enclosing construct |
| 36 | timestamp=freshness.last_update if freshness is not None and freshness.received else None, | Statement / continuation | Contributes timestamp=freshness.last_update if freshness is not None and freshness.received else None, to the surrounding expression, declaration or configuration. | Interpreted in nav_section; effects depend on adjacent lines. | Enclosing construct |
| 37 | source=source, origin=origin, reason=reason, values=values, | Statement / continuation | Contributes source=source, origin=origin, reason=reason, values=values, to the surrounding expression, declaration or configuration. | Interpreted in nav_section; effects depend on adjacent lines. | Enclosing construct |
| 38 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def unsupported_commands(detail: str) -&gt; NavigationCommands: | Function definition | Binds unsupported_commands with arguments detail: str . | Defines the callable during module or class initialization; body runs on invocation. | unsupported_commands |
| 42 | """No navigation interface: no goal, and no navigation stop (never replaced by the teleop STOP).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 43 | return NavigationCommands( | Return | Exits with NavigationCommands(goal=NavigationCommand(supported=False, detail=detail), cancel=NavigationCommand(supported=False, detail=f'{detail}; navigati…. | Control and any result return to the caller. | Caller |
| 44 | goal=NavigationCommand(supported=False, detail=detail), | Function or method call | Applies NavigationCommand to the configured arguments. | Runs when unsupported_commands reaches the expression. | NavigationCommand |
| 45 | cancel=NavigationCommand(supported=False, detail=f"{detail}; navigation stop / cancel is not supported (the teleop STOP is not a navigation stop)"), | Function or method call | Applies NavigationCommand to the configured arguments. | Runs when unsupported_commands reaches the expression. | NavigationCommand |
| 46 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def no_navigation_snapshot( | Function definition | Binds no_navigation_snapshot with arguments robot_id: RobotId, capability: CapabilitySupport, detail: str, *, sections: Optional[dict[str, NavigationSection]]=None, origin: … . | Defines the callable during module or class initialization; body runs on invocation. | no_navigation_snapshot |
| 50 | robot_id: RobotId, | Statement / continuation | Contributes robot_id: RobotId, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 51 | capability: CapabilitySupport, | Statement / continuation | Contributes capability: CapabilitySupport, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 52 | detail: str, | Statement / continuation | Contributes detail: str, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 53 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 54 | sections: Optional[dict[str, NavigationSection]] = None, | Statement / continuation | Contributes sections: Optional[dict[str, NavigationSection]] = None, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 55 | origin: SensorOrigin = SensorOrigin.NONE, | Statement / continuation | Contributes origin: SensorOrigin = SensorOrigin.NONE, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 56 | sources: Optional[list[SensorSource]] = None, | Statement / continuation | Contributes sources: Optional[list[SensorSource]] = None, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 57 | ) -&gt; NavigationSnapshot: | Statement / continuation | Contributes ) -&gt; NavigationSnapshot: to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 58 | """A robot without a navigation interface; ``sections`` may still carry real reads (e.g. an odometry pose).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 59 | state = {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING}.get( | Assignment / annotation | Updates state from {'unsupported': SensorState.UNSUPPORTED, 'integration_pending': SensorState.INTEGRATION_PENDING}.get(capability, SensorState.NOT_REPORTED). | Evaluated in no_navigation_snapshot; state changes may affect later calls. | state |
| 60 | capability, SensorState.NOT_REPORTED | Statement / continuation | Contributes capability, SensorState.NOT_REPORTED to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 61 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | given = sections or {} | Assignment / annotation | Updates given from sections or {}. | Evaluated in no_navigation_snapshot; state changes may affect later calls. | given |
| 63 | return NavigationSnapshot( | Return | Exits with NavigationSnapshot(robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, supported=False, available=False, state=Navigatio…. | Control and any result return to the caller. | Caller |
| 64 | robot_id=robot_id, | Statement / continuation | Contributes robot_id=robot_id, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 65 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when no_navigation_snapshot reaches the expression. | time.time |
| 66 | capability=capability, | Statement / continuation | Contributes capability=capability, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 67 | supported=False, | Statement / continuation | Contributes supported=False, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 68 | available=False, | Statement / continuation | Contributes available=False, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 69 | state=NavigationState.UNSUPPORTED, | Statement / continuation | Contributes state=NavigationState.UNSUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 70 | origin=origin, | Statement / continuation | Contributes origin=origin, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 71 | reason=detail, | Statement / continuation | Contributes reason=detail, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 72 | goal=None, | Statement / continuation | Contributes goal=None, to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 73 | commands=unsupported_commands(detail), | Function or method call | Applies unsupported_commands to detail. | Runs when no_navigation_snapshot reaches the expression. | unsupported_commands |
| 74 | sources=sources or [], | Statement / continuation | Contributes sources=sources or [], to the surrounding expression, declaration or configuration. | Interpreted in no_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 75 | **{key: given.get(key) or nav_section(key, state, reason=detail) for key in SECTION_MODELS}, | Function or method call | Applies given.get to key. | Runs when no_navigation_snapshot reaches the expression. | given.get |
| 76 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6654ac10ffde0b"></a>

#### 10.323 Booster_T2/dashboard/backend/app/robots/paths.py

- Package and format — · python · dashboard Python service. 197 lines.
- Role Robot paths: what an adapter hands to the common backend (Stage 07)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/ai.py](part_035.md#f-d3f68ac7172edc), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/ai.py](part_036.md#f-4aee6b9d0e4589), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/navigation.py](#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198).
- Referenced by [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](part_040.md#f-1899c265c24887), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/telemetry_hub.py](part_043.md#f-6c8306be2be8bc), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/dashboard/backend/tests/test_unitree_r1_adapter.py](part_049.md#f-51439be2348cd7), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py](part_004.md#f-f105af5b363658), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py](part_004.md#f-e0fccce118753b), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py](part_004.md#f-f834af64f6229a).
- Definitions TelemetryPath L41, TeleopPath L55, MotionPath L69, NavigationPath L107, RuntimeHandle L130, RobotPaths L147, AdapterContext L167, AdapterAttachError L181, RuntimeUnavailable L188, RuntimeNotReleasable L194, robot_id L43, source L46, snapshot L48, ai_state L50, cmd_vel L58, deadman L60, execute_request L62, stop L64, enforce_deadman_lease L66, catalog L82, log L84, request L86, reported_actions L90, get L94, prerequisites L98, physical_facts L102, snapshot L119, goal L121, cancel L123, physical_facts L125, start L141, stop L143, get L157.

**Original source with line numbers**

```python
    1  """Robot paths: what an adapter hands to the common backend (Stage 07).
    2  
    3  A *path* is the robot-specific implementation of one common capability that
    4  the dashboard serves today:
    5  
    6      telemetry  live snapshot, robot AI conversation  (Booster: StatusService)
    7      teleop     teleop commands                       (Booster: TeleopService)
    8      motions    catalog, dry runs, log                (Booster: MotionService)
    9      navigation navigation state, goals, cancel       (Stage 26; no robot has one yet)
   10  
   11  plus the ``RuntimeHandle`` the runtime manager (``RobotRuntimeManager``, Stage
   12  10) starts and stops.
   13  
   14  The common backend sees only these protocols. Which object implements them,
   15  and how it reaches the robot (ROS topics, DDS, an SDK), is the adapter's
   16  business. Every path declares the robot it serves (``robot_id``); an adapter
   17  only ever exposes paths of its own robot.
   18  """
   19  
   20  from __future__ import annotations
   21  
   22  from dataclasses import dataclass
   23  from typing import TYPE_CHECKING, Any, Literal, Optional, Protocol, get_args
   24  
   25  from app.models.ai import AiState
   26  from app.models.api import CmdVelRequest, CommandResult
   27  from app.models.motions import MotionCatalogResponse, MotionMode, MotionPrerequisite, MotionRequestRecord, ReportedActions
   28  from app.models.navigation import NavigationGoalRecord, NavigationSnapshot, Pose
   29  from app.models.status import DashboardSnapshot, DataSource
   30  
   31  if TYPE_CHECKING:
   32      from app.config.settings import Settings
   33      from app.services.command_guard import ActiveRobotSource
   34      from app.services.log_service import LogService
   35  
   36  # Capabilities with a backend path (a subset of the nine capability areas).
   37  PathKey = Literal["telemetry", "teleop", "motions", "navigation"]
   38  PATH_KEYS: tuple[str, ...] = get_args(PathKey)
   39  
   40  
   41  class TelemetryPath(Protocol):
   42      @property
   43      def robot_id(self) -> str: ...
   44  
   45      @property
   46      def source(self) -> DataSource: ...
   47  
   48      def snapshot(self) -> DashboardSnapshot: ...
   49  
   50      def ai_state(self, limit: int = 100) -> AiState:
   51          """The robot's AI conversation as seen in its telemetry (read-only)."""
   52          ...
   53  
   54  
   55  class TeleopPath(Protocol):
   56      robot_id: str
   57  
   58      def cmd_vel(self, request: CmdVelRequest) -> CommandResult: ...
   59  
   60      def deadman(self, held: bool, request_id: Optional[str] = None) -> CommandResult: ...
   61  
   62      def execute_request(self, requested: bool, request_id: Optional[str] = None) -> CommandResult: ...
   63  
   64      def stop(self, request_id: Optional[str] = None) -> CommandResult: ...
   65  
   66      def enforce_deadman_lease(self) -> None: ...
   67  
   68  
   69  class MotionPath(Protocol):
   70      """A robot's motions (Stage 16 contract): its catalog (with what its path
   71      can do, ``MotionCatalogResponse.execution``), request handling (validation
   72      and, where the robot's own action authority exists, execution), its
   73      request records (newest first) and the robot's own activity report.
   74  
   75      ``request`` runs the command guard before anything else, handles the
   76      modes its ``execution`` facts allow and refuses the others with a common
   77      error. It never executes anything its robot's authority does not.
   78      """
   79  
   80      robot_id: str
   81  
   82      def catalog(self) -> MotionCatalogResponse: ...
   83  
   84      def log(self, limit: int = 50) -> list[MotionRequestRecord]: ...
   85  
   86      def request(
   87          self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None
   88      ) -> MotionRequestRecord: ...
   89  
   90      def reported_actions(self) -> Optional[ReportedActions]:
   91          """What the robot reports doing, from its telemetry; None = no such report."""
   92          ...
   93  
   94      def get(self, request_id: str) -> Optional[MotionRequestRecord]:
   95          """One request of this robot by its id (current state), None = unknown here."""
   96          ...
   97  
   98      def prerequisites(self) -> list[MotionPrerequisite]:
   99          """What the robot's action authority requires before it executes; [] = nothing."""
  100          ...
  101  
  102      def physical_facts(self) -> Any:
  103          """The robot's physical side (``PhysicalFacts``, Stage 22); never builds a runtime."""
  104          ...
  105  
  106  
  107  class NavigationPath(Protocol):
  108      """A robot's own navigation interface (Stage 26): its state, goals and cancel.
  109  
  110      The common ``NavigationService`` runs the command guard (and, for physical
  111      goals, the physical execution policy) before calling ``goal`` / ``cancel``;
  112      a path only offers what the robot's navigation really does
  113      (``snapshot().commands``) and never moves the robot by itself: no planner,
  114      path follower or velocity controller lives in the dashboard.
  115      """
  116  
  117      robot_id: str
  118  
  119      def snapshot(self) -> NavigationSnapshot: ...
  120  
  121      def goal(self, pose: Pose, mode: MotionMode, request_id: Optional[str] = None) -> NavigationGoalRecord: ...
  122  
  123      def cancel(self, goal_id: Optional[str] = None, request_id: Optional[str] = None) -> NavigationGoalRecord: ...
  124  
  125      def physical_facts(self) -> Any:
  126          """The navigation side of the physical policy (``PhysicalFacts``, Stage 22)."""
  127          ...
  128  
  129  
  130  class RuntimeHandle(Protocol):
  131      """A loaded runtime's lifecycle, driven by ``RobotRuntimeManager`` (Stage 10).
  132  
  133      ``start`` begins the transport / state reception; it never commands the
  134      robot. ``stop`` raises ``RuntimeNotReleasable`` when the runtime cannot be
  135      stopped inside this process.
  136  
  137      Nothing else about the runtime (transport, topics, feed class) is visible
  138      to the common backend.
  139      """
  140  
  141      async def start(self) -> None: ...
  142  
  143      async def stop(self) -> None: ...
  144  
  145  
  146  @dataclass(frozen=True)
  147  class RobotPaths:
  148      """The paths an attached adapter serves; None = no such path."""
  149  
  150      telemetry: Optional[TelemetryPath] = None
  151      teleop: Optional[TeleopPath] = None
  152      motions: Optional[MotionPath] = None
  153      navigation: Optional[NavigationPath] = None
  154      # Started and stopped by the runtime manager; None = nothing to run.
  155      runtime: Optional[RuntimeHandle] = None
  156  
  157      def get(self, key: str) -> object | None:
  158          if key not in PATH_KEYS:
  159              raise ValueError(f"no backend path for {key!r}; paths exist for {PATH_KEYS}")
  160          return getattr(self, key)
  161  
  162  
  163  NO_PATHS = RobotPaths()
  164  
  165  
  166  @dataclass(frozen=True)
  167  class AdapterContext:
  168      """What the common backend gives an adapter when it attaches it."""
  169  
  170      settings: "Settings"
  171      logs: "LogService"
  172      # Active-robot source for the Stage 05 command target guard (the registry).
  173      active: "ActiveRobotSource"
  174      # Injected data source (tests). Its type is the adapter's business; it must
  175      # declare the robot it serves (``robot_id``). None = the adapter creates its own.
  176      feed: Optional[Any] = None
  177      # The physical execution policy gate (Stage 22, app.services.physical_policy). None = deny all.
  178      physical: Optional[Any] = None
  179  
  180  
  181  class AdapterAttachError(RuntimeError):
  182      """An adapter cannot attach its runtime in this backend (yet)."""
  183  
  184  
  185  # ---- runtime lifecycle (Stage 10) ---------------------------------------------------------------
  186  
  187  
  188  class RuntimeUnavailable(RuntimeError):
  189      """The runtime cannot be loaded or started here: configuration or ownership is
  190      missing (e.g. no network interface, DDS not owned by this process). A refusal,
  191      not a fault: nothing was built or started."""
  192  
  193  
  194  class RuntimeNotReleasable(RuntimeError):
  195      """The runtime cannot be stopped or unloaded inside this process (e.g. a
  196      process-global DDS participant without a shutdown). It lives until the
  197      process exits."""
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot paths: what an adapter hands to the common backend (Stage 07). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | A *path* is the robot-specific implementation of one common capability that | Statement / continuation | Contributes A *path* is the robot-specific implementation of one common capability that to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | the dashboard serves today: | Statement / continuation | Contributes the dashboard serves today: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | telemetry  live snapshot, robot AI conversation  (Booster: StatusService) | Statement / continuation | Contributes telemetry live snapshot, robot AI conversation (Booster: StatusService) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | teleop     teleop commands                       (Booster: TeleopService) | Statement / continuation | Contributes teleop teleop commands (Booster: TeleopService) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | motions    catalog, dry runs, log                (Booster: MotionService) | Statement / continuation | Contributes motions catalog, dry runs, log (Booster: MotionService) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | navigation navigation state, goals, cancel       (Stage 26; no robot has one yet) | Statement / continuation | Contributes navigation navigation state, goals, cancel (Stage 26; no robot has one yet) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | plus the ``RuntimeHandle`` the runtime manager (``RobotRuntimeManager``, Stage | Statement / continuation | Contributes plus the ``RuntimeHandle`` the runtime manager (``RobotRuntimeManager``, Stage to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | 10) starts and stops. | Statement / continuation | Contributes 10) starts and stops. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | The common backend sees only these protocols. Which object implements them, | Statement / continuation | Contributes The common backend sees only these protocols. Which object implements them, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | and how it reaches the robot (ROS topics, DDS, an SDK), is the adapter's | Statement / continuation | Contributes and how it reaches the robot (ROS topics, DDS, an SDK), is the adapter's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | business. Every path declares the robot it serves (``robot_id``); an adapter | Statement / continuation | Contributes business. Every path declares the robot it serves (``robot_id``); an adapter to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | only ever exposes paths of its own robot. | Statement / continuation | Contributes only ever exposes paths of its own robot. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from typing import TYPE_CHECKING, Any, Literal, Optional, Protocol, get_args | Python import | from typing import TYPE_CHECKING, Any, Literal, Optional, Protocol, get_args | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.ai import AiState | Python import | from app.models.ai import AiState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.api import CmdVelRequest, CommandResult | Python import | from app.models.api import CmdVelRequest, CommandResult | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.motions import MotionCatalogResponse, MotionMode, MotionPrerequisite, MotionRequestRecord, ReportedActions | Python import | from app.models.motions import MotionCatalogResponse, MotionMode, MotionPrerequisite, MotionRequestRecord, ReportedActions | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.models.navigation import NavigationGoalRecord, NavigationSnapshot, Pose | Python import | from app.models.navigation import NavigationGoalRecord, NavigationSnapshot, Pose | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.status import DashboardSnapshot, DataSource | Python import | from app.models.status import DashboardSnapshot, DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | if TYPE_CHECKING: | Conditional | Checks TYPE_CHECKING. | Only the matching branch executes in module / file scope. | Branch body |
| 32 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.services.command_guard import ActiveRobotSource | Python import | from app.services.command_guard import ActiveRobotSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | # Capabilities with a backend path (a subset of the nine capability areas). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | PathKey = Literal["telemetry", "teleop", "motions", "navigation"] | Assignment / annotation | Updates PathKey from Literal['telemetry', 'teleop', 'motions', 'navigation']. | Evaluated in module / file scope; state changes may affect later calls. | PathKey |
| 38 | PATH_KEYS: tuple[str, ...] = get_args(PathKey) | Assignment / annotation | Updates PATH_KEYS from get_args(PathKey). | Evaluated in module / file scope; state changes may affect later calls. | PATH_KEYS |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | class TelemetryPath(Protocol): | Class definition | Binds TelemetryPath with bases Protocol. | Class body is evaluated when the definition is reached. | TelemetryPath |
| 42 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in TelemetryPath; effects depend on adjacent lines. | Enclosing construct |
| 43 | def robot_id(self) -&gt; str: ... | Function definition | Binds robot_id with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | robot_id |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in TelemetryPath; effects depend on adjacent lines. | Enclosing construct |
| 46 | def source(self) -&gt; DataSource: ... | Function definition | Binds source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | source |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def snapshot(self) -&gt; DashboardSnapshot: ... | Function definition | Binds snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | def ai_state(self, limit: int = 100) -&gt; AiState: | Function definition | Binds ai_state with arguments self, limit: int=100 . | Defines the callable during module or class initialization; body runs on invocation. | ai_state |
| 51 | """The robot's AI conversation as seen in its telemetry (read-only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 52 | ... | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | class TeleopPath(Protocol): | Class definition | Binds TeleopPath with bases Protocol. | Class body is evaluated when the definition is reached. | TeleopPath |
| 56 | robot_id: str | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in TeleopPath; state changes may affect later calls. | robot_id |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def cmd_vel(self, request: CmdVelRequest) -&gt; CommandResult: ... | Function definition | Binds cmd_vel with arguments self, request: CmdVelRequest . | Defines the callable during module or class initialization; body runs on invocation. | cmd_vel |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def deadman(self, held: bool, request_id: Optional[str] = None) -&gt; CommandResult: ... | Function definition | Binds deadman with arguments self, held: bool, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | deadman |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def execute_request(self, requested: bool, request_id: Optional[str] = None) -&gt; CommandResult: ... | Function definition | Binds execute_request with arguments self, requested: bool, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | execute_request |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def stop(self, request_id: Optional[str] = None) -&gt; CommandResult: ... | Function definition | Binds stop with arguments self, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def enforce_deadman_lease(self) -&gt; None: ... | Function definition | Binds enforce_deadman_lease with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | enforce_deadman_lease |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | class MotionPath(Protocol): | Class definition | Binds MotionPath with bases Protocol. | Class body is evaluated when the definition is reached. | MotionPath |
| 70 | """A robot's motions (Stage 16 contract): its catalog (with what its path | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 71 | can do, ``MotionCatalogResponse.execution``), request handling (validation | Statement / continuation | Contributes can do, ``MotionCatalogResponse.execution``), request handling (validation to the surrounding expression, declaration or configuration. | Interpreted in MotionPath; effects depend on adjacent lines. | Enclosing construct |
| 72 | and, where the robot's own action authority exists, execution), its | Statement / continuation | Contributes and, where the robot's own action authority exists, execution), its to the surrounding expression, declaration or configuration. | Interpreted in MotionPath; effects depend on adjacent lines. | Enclosing construct |
| 73 | request records (newest first) and the robot's own activity report. | Statement / continuation | Contributes request records (newest first) and the robot's own activity report. to the surrounding expression, declaration or configuration. | Interpreted in MotionPath; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | ``request`` runs the command guard before anything else, handles the | Statement / continuation | Contributes ``request`` runs the command guard before anything else, handles the to the surrounding expression, declaration or configuration. | Interpreted in MotionPath; effects depend on adjacent lines. | Enclosing construct |
| 76 | modes its ``execution`` facts allow and refuses the others with a common | Statement / continuation | Contributes modes its ``execution`` facts allow and refuses the others with a common to the surrounding expression, declaration or configuration. | Interpreted in MotionPath; effects depend on adjacent lines. | Enclosing construct |
| 77 | error. It never executes anything its robot's authority does not. | Statement / continuation | Contributes error. It never executes anything its robot's authority does not. to the surrounding expression, declaration or configuration. | Interpreted in MotionPath; effects depend on adjacent lines. | Enclosing construct |
| 78 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MotionPath; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | robot_id: str | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in MotionPath; state changes may affect later calls. | robot_id |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | def catalog(self) -&gt; MotionCatalogResponse: ... | Function definition | Binds catalog with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | catalog |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def log(self, limit: int = 50) -&gt; list[MotionRequestRecord]: ... | Function definition | Binds log with arguments self, limit: int=50 . | Defines the callable during module or class initialization; body runs on invocation. | log |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def request( | Function definition | Binds request with arguments self, action_id: str, mode: MotionMode, closure: Optional[float]=None, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 87 | self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None | Statement / continuation | Contributes self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None to the surrounding expression, declaration or configuration. | Interpreted in MotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 88 | ) -&gt; MotionRequestRecord: ... | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def reported_actions(self) -&gt; Optional[ReportedActions]: | Function definition | Binds reported_actions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | reported_actions |
| 91 | """What the robot reports doing, from its telemetry; None = no such report.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 92 | ... | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | def get(self, request_id: str) -&gt; Optional[MotionRequestRecord]: | Function definition | Binds get with arguments self, request_id: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 95 | """One request of this robot by its id (current state), None = unknown here.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 96 | ... | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def prerequisites(self) -&gt; list[MotionPrerequisite]: | Function definition | Binds prerequisites with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | prerequisites |
| 99 | """What the robot's action authority requires before it executes; [] = nothing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 100 | ... | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def physical_facts(self) -&gt; Any: | Function definition | Binds physical_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | physical_facts |
| 103 | """The robot's physical side (``PhysicalFacts``, Stage 22); never builds a runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 104 | ... | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | class NavigationPath(Protocol): | Class definition | Binds NavigationPath with bases Protocol. | Class body is evaluated when the definition is reached. | NavigationPath |
| 108 | """A robot's own navigation interface (Stage 26): its state, goals and cancel. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | The common ``NavigationService`` runs the command guard (and, for physical | Statement / continuation | Contributes The common ``NavigationService`` runs the command guard (and, for physical to the surrounding expression, declaration or configuration. | Interpreted in NavigationPath; effects depend on adjacent lines. | Enclosing construct |
| 111 | goals, the physical execution policy) before calling ``goal`` / ``cancel``; | Statement / continuation | Contributes goals, the physical execution policy) before calling ``goal`` / ``cancel``; to the surrounding expression, declaration or configuration. | Interpreted in NavigationPath; effects depend on adjacent lines. | Enclosing construct |
| 112 | a path only offers what the robot's navigation really does | Statement / continuation | Contributes a path only offers what the robot's navigation really does to the surrounding expression, declaration or configuration. | Interpreted in NavigationPath; effects depend on adjacent lines. | Enclosing construct |
| 113 | (``snapshot().commands``) and never moves the robot by itself: no planner, | Statement / continuation | Contributes (``snapshot().commands``) and never moves the robot by itself: no planner, to the surrounding expression, declaration or configuration. | Interpreted in NavigationPath; effects depend on adjacent lines. | Enclosing construct |
| 114 | path follower or velocity controller lives in the dashboard. | Statement / continuation | Contributes path follower or velocity controller lives in the dashboard. to the surrounding expression, declaration or configuration. | Interpreted in NavigationPath; effects depend on adjacent lines. | Enclosing construct |
| 115 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in NavigationPath; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | robot_id: str | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in NavigationPath; state changes may affect later calls. | robot_id |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | def snapshot(self) -&gt; NavigationSnapshot: ... | Function definition | Binds snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def goal(self, pose: Pose, mode: MotionMode, request_id: Optional[str] = None) -&gt; NavigationGoalRecord: ... | Function definition | Binds goal with arguments self, pose: Pose, mode: MotionMode, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | goal |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | def cancel(self, goal_id: Optional[str] = None, request_id: Optional[str] = None) -&gt; NavigationGoalRecord: ... | Function definition | Binds cancel with arguments self, goal_id: Optional[str]=None, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | def physical_facts(self) -&gt; Any: | Function definition | Binds physical_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | physical_facts |
| 126 | """The navigation side of the physical policy (``PhysicalFacts``, Stage 22).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 127 | ... | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | class RuntimeHandle(Protocol): | Class definition | Binds RuntimeHandle with bases Protocol. | Class body is evaluated when the definition is reached. | RuntimeHandle |
| 131 | """A loaded runtime's lifecycle, driven by ``RobotRuntimeManager`` (Stage 10). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | ``start`` begins the transport / state reception; it never commands the | Statement / continuation | Contributes ``start`` begins the transport / state reception; it never commands the to the surrounding expression, declaration or configuration. | Interpreted in RuntimeHandle; effects depend on adjacent lines. | Enclosing construct |
| 134 | robot. ``stop`` raises ``RuntimeNotReleasable`` when the runtime cannot be | Statement / continuation | Contributes robot. ``stop`` raises ``RuntimeNotReleasable`` when the runtime cannot be to the surrounding expression, declaration or configuration. | Interpreted in RuntimeHandle; effects depend on adjacent lines. | Enclosing construct |
| 135 | stopped inside this process. | Statement / continuation | Contributes stopped inside this process. to the surrounding expression, declaration or configuration. | Interpreted in RuntimeHandle; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | Nothing else about the runtime (transport, topics, feed class) is visible | Statement / continuation | Contributes Nothing else about the runtime (transport, topics, feed class) is visible to the surrounding expression, declaration or configuration. | Interpreted in RuntimeHandle; effects depend on adjacent lines. | Enclosing construct |
| 138 | to the common backend. | Statement / continuation | Contributes to the common backend. to the surrounding expression, declaration or configuration. | Interpreted in RuntimeHandle; effects depend on adjacent lines. | Enclosing construct |
| 139 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RuntimeHandle; effects depend on adjacent lines. | Enclosing construct |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | async def start(self) -&gt; None: ... | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | async def stop(self) -&gt; None: ... | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 147 | class RobotPaths: | Class definition | Binds RobotPaths with bases object. | Class body is evaluated when the definition is reached. | RobotPaths |
| 148 | """The paths an attached adapter serves; None = no such path.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | telemetry: Optional[TelemetryPath] = None | Assignment / annotation | Updates telemetry from None. | Evaluated in RobotPaths; state changes may affect later calls. | telemetry |
| 151 | teleop: Optional[TeleopPath] = None | Assignment / annotation | Updates teleop from None. | Evaluated in RobotPaths; state changes may affect later calls. | teleop |
| 152 | motions: Optional[MotionPath] = None | Assignment / annotation | Updates motions from None. | Evaluated in RobotPaths; state changes may affect later calls. | motions |
| 153 | navigation: Optional[NavigationPath] = None | Assignment / annotation | Updates navigation from None. | Evaluated in RobotPaths; state changes may affect later calls. | navigation |
| 154 | # Started and stopped by the runtime manager; None = nothing to run. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | runtime: Optional[RuntimeHandle] = None | Assignment / annotation | Updates runtime from None. | Evaluated in RobotPaths; state changes may affect later calls. | runtime |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | def get(self, key: str) -&gt; object \| None: | Function definition | Binds get with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 158 | if key not in PATH_KEYS: | Conditional | Checks key not in PATH_KEYS. | Only the matching branch executes in RobotPaths.get. | Branch body |
| 159 | raise ValueError(f"no backend path for {key!r}; paths exist for {PATH_KEYS}") | Exception | Raises ValueError(f'no backend path for {key!r}; paths exist for {PATH_KEYS}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 160 | return getattr(self, key) | Return | Exits with getattr(self, key). | Control and any result return to the caller. | Caller |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | NO_PATHS = RobotPaths() | Assignment / annotation | Updates NO_PATHS from RobotPaths(). | Evaluated in module / file scope; state changes may affect later calls. | NO_PATHS |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 167 | class AdapterContext: | Class definition | Binds AdapterContext with bases object. | Class body is evaluated when the definition is reached. | AdapterContext |
| 168 | """What the common backend gives an adapter when it attaches it.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | settings: "Settings" | Assignment / annotation | Updates settings from (annotation only). | Evaluated in AdapterContext; state changes may affect later calls. | settings |
| 171 | logs: "LogService" | Assignment / annotation | Updates logs from (annotation only). | Evaluated in AdapterContext; state changes may affect later calls. | logs |
| 172 | # Active-robot source for the Stage 05 command target guard (the registry). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | active: "ActiveRobotSource" | Assignment / annotation | Updates active from (annotation only). | Evaluated in AdapterContext; state changes may affect later calls. | active |
| 174 | # Injected data source (tests). Its type is the adapter's business; it must | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | # declare the robot it serves (``robot_id``). None = the adapter creates its own. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | feed: Optional[Any] = None | Assignment / annotation | Updates feed from None. | Evaluated in AdapterContext; state changes may affect later calls. | feed |
| 177 | # The physical execution policy gate (Stage 22, app.services.physical_policy). None = deny all. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | physical: Optional[Any] = None | Assignment / annotation | Updates physical from None. | Evaluated in AdapterContext; state changes may affect later calls. | physical |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | class AdapterAttachError(RuntimeError): | Class definition | Binds AdapterAttachError with bases RuntimeError. | Class body is evaluated when the definition is reached. | AdapterAttachError |
| 182 | """An adapter cannot attach its runtime in this backend (yet).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | # ---- runtime lifecycle (Stage 10) --------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | class RuntimeUnavailable(RuntimeError): | Class definition | Binds RuntimeUnavailable with bases RuntimeError. | Class body is evaluated when the definition is reached. | RuntimeUnavailable |
| 189 | """The runtime cannot be loaded or started here: configuration or ownership is | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 190 | missing (e.g. no network interface, DDS not owned by this process). A refusal, | Statement / continuation | Contributes missing (e.g. no network interface, DDS not owned by this process). A refusal, to the surrounding expression, declaration or configuration. | Interpreted in RuntimeUnavailable; effects depend on adjacent lines. | Enclosing construct |
| 191 | not a fault: nothing was built or started.""" | Statement / continuation | Contributes not a fault: nothing was built or started.""" to the surrounding expression, declaration or configuration. | Interpreted in RuntimeUnavailable; effects depend on adjacent lines. | Enclosing construct |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | class RuntimeNotReleasable(RuntimeError): | Class definition | Binds RuntimeNotReleasable with bases RuntimeError. | Class body is evaluated when the definition is reached. | RuntimeNotReleasable |
| 195 | """The runtime cannot be stopped or unloaded inside this process (e.g. a | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 196 | process-global DDS participant without a shutdown). It lives until the | Statement / continuation | Contributes process-global DDS participant without a shutdown). It lives until the to the surrounding expression, declaration or configuration. | Interpreted in RuntimeNotReleasable; effects depend on adjacent lines. | Enclosing construct |
| 197 | process exits.""" | Statement / continuation | Contributes process exits.""" to the surrounding expression, declaration or configuration. | Interpreted in RuntimeNotReleasable; effects depend on adjacent lines. | Enclosing construct |

